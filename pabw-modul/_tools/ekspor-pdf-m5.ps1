$ErrorActionPreference = "Stop"

$docx = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 05 - Laravel Login & Authentication dan Dashboard (PRAKTIKAN).docx"
$pdf  = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\Modul 05 - Laravel Login & Authentication dan Dashboard.pdf"
$sisa = "C:\Salman\KULIAH\ASPRAK\modul pabw\praktikan\_m5_sementara.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docx, $false, $true)   # ReadOnly
    # 17 = wdExportFormatPDF
    $doc.ExportAsFixedFormat($sisa, 17, $false, 0, 0, 0, 0, 0, $true, $true, 0, $true, $true, $false)
    $doc.Close($false)
    Write-Output "PDF sementara dibuat: $sisa"

    try {
        Move-Item -Force $sisa $pdf
        Write-Output "PDF akhir: $pdf"
    } catch {
        Write-Output "PDF tujuan masih terkunci; hasil ada di: $sisa"
    }
} finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
