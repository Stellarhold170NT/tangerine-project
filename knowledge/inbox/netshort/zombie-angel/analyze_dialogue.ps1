# Phan tich thoai tu 9 file SRT: hook, mat do, khoang lang, cliffhanger
$dir = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel"
function TsSec($s) {
    if ($s -match "(\d+):(\d+):(\d+),(\d+)") {
        return [double]$Matches[1]*3600 + [double]$Matches[2]*60 + [double]$Matches[3] + [double]$Matches[4]/1000
    }
    return $null
}
$csv = "ep,vid_dur_s,first_dialogue_s,last_dialogue_end_s,dialogue_coverage_pct,segments,longest_gap_s,gap_at_s`n"
foreach ($f in (Get-ChildItem $dir -Filter "ZombieAngel_Ep*.srt" | Sort-Object Name)) {
    $ep = $f.BaseName
    $vid = (Get-Item ($f.FullName -replace "\.srt$", ".mp4")).Length # placeholder
    # video duration from scenes.csv
    $content = Get-Content $f.FullName -Raw -Encoding UTF8
    $blocks = $content -split "(`r?`n){2,}" | Where-Object { $_ -match "-->" }
    $segs = @()
    foreach ($b in $blocks) {
        $lines = $b -split "`r?`n" | Where-Object { $_.Trim() }
        $tl = $lines | Where-Object { $_ -match "-->" } | Select-Object -First 1
        if ($tl -match "([\d:,.]+)\s*-->\s*([\d:,.]+)") {
            $start = TsSec $Matches[1]; $end = TsSec $Matches[2]
            $text = ($lines | Where-Object { $_ -notmatch "-->" -and $_ -notmatch "^\d+$" }) -join " "
            $segs += [pscustomobject]@{ s = $start; e = $end; t = $text }
        }
    }
    if ($segs.Count -eq 0) { $csv += "$ep,NA,NA,NA,NA,0,NA,NA`n"; continue }
    $first = [math]::Round($segs[0].s, 1)
    $lastEnd = [math]::Round($segs[-1].e, 1)
    $speech = ($segs | ForEach-Object { $_.e - $_.s } | Measure-Object -Sum).Sum
    $gaps = @()
    for ($i = 1; $i -lt $segs.Count; $i++) { $gaps += [pscustomobject]@{ g = $segs[$i].s - $segs[$i-1].e; at = $segs[$i-1].e } }
    $maxGap = ($gaps | Measure-Object g -Maximum).Maximum
    $gapAt = [math]::Round(($gaps | Where-Object g -eq $maxGap | Select-Object -First 1).at, 1)
    $cover = [math]::Round(100 * $speech / $lastEnd, 0)
    $csv += "$ep,first=${first}s,last=${lastEnd}s,cover=${cover}%,$($segs.Count),maxgap=$([math]::Round($maxGap,1))s,at=${gapAt}s`n"
}
$csv
