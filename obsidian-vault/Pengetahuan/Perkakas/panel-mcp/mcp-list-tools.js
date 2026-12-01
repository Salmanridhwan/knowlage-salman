#!/usr/bin/env node
/**
 * Kroombox MCP tools/list helper — varian mcp-client.js (stdlib only).
 * Usage: KB_KEY=<key> node mcp-list-tools.js
 */
'use strict';
const https = require('https');

const BASE = 'https://panel.kroombox.com';
const KEY = process.env.KB_KEY;

if (!KEY) { console.error('ERROR: set env KB_KEY'); process.exit(2); }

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
            } catch (_) {}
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

function rpc(method, params, timeoutMs = 30000) {
  const id = nextId++;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      pending.delete(id);
      reject(new Error('timeout menunggu ' + method));
    }, timeoutMs);
    pending.set(id, (msg) => { clearTimeout(timer); resolve(msg); });
    post({ jsonrpc: '2.0', id, method, params: params || {} }).catch(reject);
  });
}

(async () => {
  await sseConnect();
  await rpc('initialize', {
    protocolVersion: '2024-11-05',
    capabilities: {},
    clientInfo: { name: 'buffy-cli', version: '1.0.0' },
  });
  await rpc('notifications/initialized');
  const resp = await rpc('tools/list', {});
  const tools = (resp.result && resp.result.tools) || [];
  for (const t of tools) {
    console.log('=== ' + t.name + ' ===');
    if (t.description) console.log(t.description);
    const props = (t.inputSchema && t.inputSchema.properties) || {};
    const req = (t.inputSchema && t.inputSchema.required) || [];
    for (const [k, v] of Object.entries(props)) {
      console.log('  - ' + k + (req.includes(k) ? ' (wajib)' : '') + ': ' + (v.type || '?') + (v.description ? ' — ' + v.description : ''));
    }
    console.log('');
  }
  process.exit(0);
})().catch((e) => { console.error('FATAL:', e.message); process.exit(1); });
