# Phan tich cau truc hinh anh 9 tap Zombie Angel (muc dich hoc ca nhan)
# Output: scenes.csv, keyframes/<ep>/sceneNN.png, palette/<ep>.png, stats.csv
$ErrorActionPreference = "Continue"
$ff  = "E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
$dir = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel"
$out = Join-Path $dir "_analysis"
New-Item -ItemType Directory -Force "$out\keyframes", "$out\palette" | Out-Null

$stats = "ep,shots,avg_shot_s,min_shot_s,max_shot_s,palette`n"
$sceneCsv = "ep,scene_no,start_s,end_s,dur_s`n"

$eps = Get-ChildItem $dir -Filter "ZombieAngel_Ep*.mp4" | Sort-Object Name
foreach ($ep in $eps) {
    $name = $ep.BaseName
    Write-Host "=== $name ==="
    # 1) Scene detection (nguong 0.3)
    $log = & $ff -hide_banner -i $ep.FullName -vf "select='gt(scene,0.3)',showinfo" -f null NUL 2>&1 |
        Select-String "pts_time:([\d.]+)"
    $times = @($log | ForEach-Object { [double]$_.Matches[0].Groups[1].Value })
    # lay thoi luong that
    $durLine = (& $ff -hide_banner -i $ep.FullName 2>&1 | Select-String "Duration: (\d+):(\d+):([\d.]+)").Matches
    $dur = [double]$durLine[0].Groups[1].Value*3600 + [double]$durLine[0].Groups[2].Value*60 + [double]$durLine[0].Groups[3].Value
    if (-not $times -or $times[0] -gt 0.5) { $times = @(0.0) + $times }
    $times += $dur
    $durs = @()
    $kfDir = "$out\keyframes\$name"; New-Item -ItemType Directory -Force $kfDir | Out-Null
    for ($i = 0; $i -lt $times.Count - 1; $i++) {
        $s = [math]::Round($times[$i], 2); $e = [math]::Round($times[$i+1], 2)
        $d = [math]::Round($e - $s, 2)
        if ($d -le 0) { continue }
        $durs += $d
        $sceneCsv += "$name,$($i+1),$s,$e,$d`n"
        # keyframe dau scene (bo qua scene < 0.8s de khong qua nhieu anh)
        if ($d -ge 0.8 -and $i -lt 60) {
            & $ff -hide_banner -loglevel error -ss $s -i $ep.FullName -frames:v 1 -q:v 3 "$kfDir\scene$('{0:d2}' -f ($i+1))_t{s}s.jpg" -y
        }
    }
    # 2) Palette
    & $ff -hide_banner -loglevel error -i $ep.FullName -vf "palettegen=max_colors=8" -y "$out\palette\$name.png"
    $avg = if ($durs) { [math]::Round(($durs | Measure-Object -Average).Average, 2) } else { 0 }
    $mn  = if ($durs) { ($durs | Measure-Object -Minimum).Minimum } else { 0 }
    $mx  = if ($durs) { ($durs | Measure-Object -Maximum).Maximum } else { 0 }
    $stats += "$name,$($durs.Count),$avg,$mn,$mx,$name.png`n"
    Write-Host "scenes=$($durs.Count) avg=${avg}s range=${mn}-${mx}s dur=${dur}s"
}

$stats  | Set-Content "$out\stats.csv" -Encoding UTF8
$sceneCsv | Set-Content "$out\scenes.csv" -Encoding UTF8
Write-Host "DONE -> $out"
