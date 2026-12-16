$ErrorActionPreference = "Continue"
$dir  = "D:\Projects\one2oneTutorial\cityU\CS5285\final\tasks"
$docx = (Get-ChildItem -Path $dir -Filter "CS5285_*.docx" | Select-Object -First 1).FullName
$pdf  = $docx -replace '\.docx$', '.pdf'
$tmp  = "D:\Projects\one2oneTutorial\.qwen\tmp\final_answers_export.pdf"
Write-Output ("DOCX=" + $docx)

$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
$doc = $w.Documents.Open($docx, $false, $true)
$doc.Repaginate()
$pages = $doc.ComputeStatistics(2)
$words = $doc.ComputeStatistics(0)
Write-Output ("PAGES=" + $pages + " WORDS=" + $words)

try {
    $doc.ExportAsFixedFormat($pdf, 17)
    Write-Output "PDF_OK"
} catch {
    Write-Output ("PDF_FINAL_FAIL " + $_.Exception.Message)
    try {
        $doc.ExportAsFixedFormat($tmp, 17)
        Copy-Item $tmp $pdf -Force
        Write-Output "PDF_FALLBACK_TMP"
    } catch {
        Write-Output ("PDF_FAIL " + $_.Exception.Message)
    }
}
try { $doc.Close(0) } catch {}
try { $w.Quit() } catch {}
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($doc) | Out-Null
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($w) | Out-Null
