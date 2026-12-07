
$Scripts = [regex]::Matches(
    $Html,
    '(?i)<script\b[^>]*\bsrc\s*=\s*["'']([^"'']+)["'']'
)

$ScriptNumber = 0

foreach ($Ref in $Scripts) {
    $ScriptNumber++

    $Src = $Ref.Groups[1].Value
    $ScriptUrl = ([uri]::new([uri]"$Base/", $Src)).AbsoluteUri

    Write-Host "`n=== SCRIPT $ScriptNumber : $Src ===" -ForegroundColor Cyan

    $Js = (Invoke-WebRequest -UseBasicParsing -Uri $ScriptUrl).Content

    $File = ".\script-$ScriptNumber.js"
    $Js | Set-Content -Encoding UTF8 $File

    Get-Content $File

    Write-Host "`n=== SECURITY-RELEVANT REFERENCES ===" -ForegroundColor Yellow

    Select-String -Path $File `
        -Pattern "password|admin|role|login|auth|token|secret|key|crypto|SHA|HMAC|JWT|fetch|verify|sign|cookie|localStorage|sessionStorage" `
        -Context 3,5
}
