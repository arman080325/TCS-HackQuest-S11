$tshark = "D:\Wireshark\tshark.exe"
$lines = & $tshark -r Murphys_Echoes_84d4805E39.pcap -Y "ip.flags.mf==1" -T fields -e ip.id -e ip.frag_offset
$rows = $lines | ?{$_} | %{ $p=$_ -split "`t"; [pscustomobject]@{id=[int]$p[0]; off=[int]$p[1]} } | Sort-Object id
"div8: " + (-join ($rows | %{ $c=[int]($_.off/8); if($c -ge 32 -and $c -lt 127){[char]$c}else{'.'} }))
"raw : " + (-join ($rows | %{ $c=$_.off; if($c -ge 32 -and $c -lt 127){[char]$c}else{'.'} }))