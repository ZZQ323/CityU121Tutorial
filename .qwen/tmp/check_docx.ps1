$ErrorActionPreference = "Continue"
$docx = "D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet\CS5285_期末考场速查_v3.docx"
$pdf  = "D:\Projects\one2oneTutorial\.qwen\tmp\v3_check.pdf"

$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0

$doc = $w.Documents.Open($docx, $false, $true)   # readonly
$doc.Repaginate()
$pages = $doc.ComputeStatistics(2)   # wdStatisticPages
$chars = $doc.ComputeStatistics(3)   # wdStatisticCharacters
$lines = $doc.ComputeStatistics(1)   # wdStatisticLines
Write-Output ("PAGES=" + $pages + " CHARS=" + $chars + " LINES=" + $lines)

if (Test-Path $pdf) { Remove-Item $pdf -Force }
try {
    $doc.ExportAsFixedFormat($pdf, 17)
    Write-Output "PDF_OK"
} catch {
    Write-Output ("PDF_FAIL " + $_.Exception.Message)
}

try { $doc.Close(0) } catch {}
try { $w.Quit() } catch {}
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
