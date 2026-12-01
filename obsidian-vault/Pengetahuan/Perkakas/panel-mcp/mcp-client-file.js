#!/usr/bin/env node
/**
 * Kroombox MCP-over-SSE client — stdlib only (Node >= 18).
 *
 * Usage:
 *   KB_KEY=<api_key> node mcp-client.js <toolName> ['{"arg":"val"}'] [--timeout 150]
 *
 * Membuat sesi SSE baru per invocation, initialize, tools/call, cetak hasil, keluar.
 * Result datang asinkron lewat stream SSE (POST hanya "Accepted").
 */
'use strict';
const https = require('https');

const BASE = 'https://panel.kroombox.com';
const KEY = process.env.KB_KEY;
const argv = process.argv.slice(2);
const tool = argv[0];
const argsJson = process.env.ARGS_FILE ? require('fs').readFileSync(process.env.ARGS_FILE, 'utf8') : (argv[1] || '{}');
const tIdx = argv.indexOf('--timeout');
const TIMEOUT_MS = (tIdx !== -1 ? parseInt(argv[tIdx + 1], 10) : 150) * 1000;

if (!KEY) { console.error('ERROR: set env KB_KEY'); process.exit(2); }
if (!tool) { console.error('Usage: KB_KEY=<key> node mcp-client.js <tool> [argsJSON] [--timeout sec]'); process.exit(2); }

let sessionPath = null;
const pending = new Map();
let nextId = 1;

function sseConnect() {
  return new Promise((resolve, reject) => {
    const req = https.request(BASE + '/api/mcp/sse', {
      method: 'GET',
      headers: { Authorization: 'Bearer ' + KEY, Accept: 'text/event-stream' },
    }, (res) => {
      if (res.statusCode !== 200) {
        const err = new Error('SSE HTTP ' + res.statusCode);
        reject(err); res.resume(); return;
      }
      res.setEncoding('utf8');
      let buf = '';
      res.on('data', (chunk) => {
        buf += chunk;
        let idx;
        while ((idx = buf.indexOf('\n\n')) !== -1) {
          const raw = buf.slice(0, idx);
          buf = buf.slice(idx + 2);
          let ev = '', data = '';
          for (const line of raw.split(/\r?\n/)) {
            if (line.startsWith('event: ')) ev = line.slice(7).trim();
            else if (line.startsWith('data: ')) data += line.slice(6);
          }
          if (ev === 'endpoint' && data) { sessionPath = data.trim(); resolve(); continue; }
          if (ev === 'message' && data) {
            try {
              const msg = JSON.parse(data);
              if (msg.id && pending.has(msg.id)) {
                const cb = pending.get(msg.id);
                pending.delete(msg.id);
                cb(msg);
              }
            } catch (_) { /* abaikan chunk non-JSON */ }
          }
        }
      });
      res.on('error', reject);
    });
    req.on('error', reject);
    req.end();
  });
}

function post(json) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify(json);
    const req = https.request(BASE + sessionPath, {
      method: 'POST',
      headers: {
        Authorization: 'Bearer ' + KEY,
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(body),
      },
    }, (res) => {
      let d = '';
      res.setEncoding('utf8');
      res.on('data', (c) => { d += c; });
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) resolve(d);
        else reject(new Error('POST HTTP ' + res.statusCode + ': ' + d.slice(0, 200)));
      });
    });
    req.on('error', reject);
    req.end(body);
  });
}

async function rpc(method, params) {
  const id = nextId++;
  const p = new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      pending.delete(id);
      reject(new Error('timeout ' + TIMEOUT_MS / 1000 + 's menunggu respons ' + method));
    }, TIMEOUT_MS);
    pending.set(id, (msg) => { clearTimeout(timer); resolve(msg); });
  });
  await post({ jsonrpc: '2.0', id, method, params: params || {} });
  return p;
}

async function notify(method, params) {
  await post({ jsonrpc: '2.0', method, params: params || {} });
}

(async () => {
  await sseConnect();
  await rpc('initialize', {
    protocolVersion: '2024-11-05',
    capabilities: {},
    clientInfo: { name: 'buffy-cli', version: '1.0.0' },
  });
  await notify('notifications/initialized');

  let args = {};
  try { args = JSON.parse(argsJson); }
  catch (e) { console.error('ERROR: argsJSON tidak valid:', e.message); process.exit(2); }

  const resp = await rpc('tools/call', { name: tool, arguments: args });
  if (resp.error) {
    console.error('MCP ERROR:', JSON.stringify(resp.error));
    process.exit(1);
  }
  const result = resp.result || {};
  if (result.isError) {
    const txt = (result.content || []).map((c) => c.text || JSON.stringify(c)).join('\n');
    console.error('TOOL ERROR:', txt || JSON.stringify(result));
    process.exit(1);
  }
  if (Array.isArray(result.content)) {
    for (const item of result.content) {
      if (item.type === 'text') console.log(item.text);
      else console.log(JSON.stringify(item));
    }
  } else {
    console.log(JSON.stringify(result, null, 1));
  }
  process.exit(0);
})().catch((e) => {
  console.error('FATAL:', e.message);
  process.exit(1);
});
