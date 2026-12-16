$ErrorActionPreference = "Continue"
$dir  = "D:\Projects\one2oneTutorial\cityU\CS5285\cheatSheet"
$docx = (Get-ChildItem -Path $dir -Filter "CS5285_*_v3.3.docx" | Select-Object -First 1).FullName
$pdf  = $docx -replace '\.docx$', '.pdf'
$tmp  = "D:\Projects\one2oneTutorial\.qwen\tmp\v33_export_fallback.pdf"
Write-Output ("DOCX=" + $docx)

$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
$doc = $w.Documents.Open($docx, $false, $true)   # readonly
$doc.Repaginate()
$pages = $doc.ComputeStatistics(2)
$chars = $doc.ComputeStatistics(3)
$lines = $doc.ComputeStatistics(1)
$ps = $doc.PageSetup
Write-Output ("PAGES=" + $pages + " CHARS=" + $chars + " LINES=" + $lines + " ORIENT=" + $ps.Orientation + " PAGEW=" + [math]::Round($ps.PageWidth,1) + " PAGEH=" + [math]::Round($ps.PageHeight,1))

try {
    $doc.ExportAsFixedFormat($pdf, 17)
    Write-Output "PDF_OK"
} catch {
    Write-Output ("PDF_FINAL_FAIL " + $_.Exception.Message)
    try {
        $doc.ExportAsFixedFormat($tmp, 17)
        Write-Output "PDF_FALLBACK_TMP"
    } catch {
        Write-Output ("PDF_FAIL " + $_.Exception.Message)
    }
}
try { $doc.Close(0) } catch {}
try { $w.Quit() } catch {}
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
