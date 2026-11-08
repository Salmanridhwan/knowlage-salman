$ErrorActionPreference = "Stop"
$docx = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 04 - Pengelolaan Data di Laravel (PRAKTIKAN).docx"
$pdf  = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\_m4_sementara.pdf"
$tujuan = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 04 - Pengelolaan Data di Laravel.pdf"

# Berkas PDF lama bisa terkunci (mis. masih terbuka di pembaca PDF).
if (Test-Path $pdf) {
    try { Remove-Item $pdf -Force }
    catch { Write-Output "PDF lama tidak bisa dihapus (masih terbuka?): $($_.Exception.Message)"; exit 1 }
}

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docx, $false, $true)   # ReadOnly
    # 17 = wdExportFormatPDF
    $doc.ExportAsFixedFormat($pdf, 17, $false, 0, 0, 0, 0, 0, $true, $true, 0, $true, $true, $false)
    $doc.Close($false)
    Write-Output "PDF sementara dibuat: $pdf"

    # Pindahkan ke nama akhir. Kalau berkas tujuan masih dibuka pembaca PDF,
    # hasil tetap tersimpan dengan nama sementara dan pengguna diberi tahu.
    try {
        Move-Item -Force $pdf $tujuan
        Write-Output "PDF akhir: $tujuan"
    } catch {
        Write-Output "PDF tujuan masih terkunci; hasil ada di: $pdf"
    }
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
