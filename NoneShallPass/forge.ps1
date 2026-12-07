# Save the public key exactly as returned by /key
$key = @"
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAwhvqCC+37A+UXgcvDl+7
nbVjDI3QErdZBkI1VypVBMkKKWHMNLMdHk0bIKL+1aDYTRRsCKBy9ZmSSX1pwQlO
/3+gRs/MWG27gdRNtf57uLk1+lQI6hBDozuyBR0YayQDIx6VsmpBn3Y8LS13p4pT
BvirlsdX+jXrbOEaQphn0OdQo0WDoOwwsPCNCKoIMbUOtUCowvjesFXlWkwG1zeM
zlD1aDDS478PDZdckPjT96ICzqe4O1Ok6fRGnor2UTmuPy0f1tI0F7Ol5DHAD6pZ
bkhB70aTBuWDGLDR0iLenzyQecmD4aU19r1XC9AHsVbQzxHrP8FveZGlV/nJOBJw
FwIDAQAB
-----END PUBLIC KEY-----
"@

# Get the EXACT bytes the server returns (important)
$exact = (Invoke-WebRequest -Uri "http://challenge.tcshackquest.com:22299/key" -WebSession $sess -UseBasicParsing).Content
[System.IO.File]::WriteAllBytes("exact_key.bin", [System.Text.Encoding]::UTF8.GetBytes($exact))
Write-Host "Exact key length: $((Get-Item exact_key.bin).Length)"