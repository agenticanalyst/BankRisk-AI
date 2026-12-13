$docxPath = "C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.docx"
$pdfPath = "C:\Users\Saurabh Sen\Desktop\Banking_credit_risk\AI_Powered_Banking_Credit_Risk_Intelligence_Synopsis.pdf"

Write-Host "Opening Microsoft Word..."
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = [Microsoft.Office.Interop.Word.WdAlertLevel]::wdAlertsNone

try {
    Write-Host "Loading document: $docxPath"
    $doc = $word.Documents.Open($docxPath, $false, $true) # Open ReadOnly
    
    # Update all fields / TOC if needed
    Write-Host "Updating document fields..."
    $doc.Fields.Update() | Out-Null
    
    Write-Host "Exporting to PDF: $pdfPath"
    # wdFormatPDF = 17
    $doc.SaveAs([ref]$pdfPath, [ref]17)
    $doc.Close([ref]$false)
    Write-Host "PDF export successful!"
}
catch {
    Write-Host "Error during conversion: $_"
}
finally {
    $word.Quit([ref]$false)
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
}

if (Test-Path $pdfPath) {
    $size = (Get-Item $pdfPath).Length
    Write-Host "Verified PDF file generated: $size bytes"
} else {
    Write-Host "PDF file not found!"
}
