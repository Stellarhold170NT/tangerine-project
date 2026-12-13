# Script dung Animatic GD4 cho Zombie Angel Ep01 (155.14s, 80 shots, ASL 1.94s)
# Chay: .\build_animatic_ep01.ps1
param(
    [string]$FramesDir = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\frames\ep01",
    [string]$AudioWav  = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd4-scratch\ep01_scratch_dialogue_155s_v2.wav",
    [string]$ScenesCsv = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel\_analysis\scenes.csv",
    [string]$OutVideo  = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\animatic\Ep01_Animatic_GD4.mp4"
)

$ErrorActionPreference = "Stop"
$ff = "E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
$outDir = Split-Path $OutVideo -Parent
New-Item -ItemType Directory -Force $outDir, $FramesDir | Out-Null

$scenes = Import-Csv $ScenesCsv | Where-Object { $_.ep -eq "ZombieAngel_Ep01" } | Sort-Object { [int]$_.scene_no }
if ($scenes.Count -ne 80) { throw "Expected 80 scenes for Ep01, got $($scenes.Count)" }

# Placeholder image for any shot not generated yet (so you can preview partial animatic anytime)
$placeholder = Join-Path $outDir "_placeholder_shot.png"
if (-not (Test-Path $placeholder)) {
    & $ff -y -hide_banner -loglevel error -f lavfi -i "color=c=#120F10:s=1080x1920:d=1" -frames:v 1 $placeholder
}

$concatFile = Join-Path $outDir "_ep01_concat.txt"
$lines = @()
$found = 0
foreach ($s in $scenes) {
    $n = [int]$s.scene_no
    $dur = [double]$s.dur_s
    $cand1 = Join-Path $FramesDir ("SHOT-{0:d2}.png" -f $n)
    $cand2 = Join-Path $FramesDir ("shot-{0:d2}.png" -f $n)
    $img = if (Test-Path $cand1) { $found++; $cand1 } elseif (Test-Path $cand2) { $found++; $cand2 } else { $placeholder }
    $esc = $img.Replace("\", "/").Replace("'", "'\\''")
    $lines += "file '$esc'"
    $lines += "duration $dur"
}
# Repeat last frame per ffmpeg concat demuxer spec
$lines += $lines[-2]
[System.IO.File]::WriteAllLines($concatFile, $lines, (New-Object System.Text.UTF8Encoding $false))

Write-Host "Building Animatic: $found/80 real frames found, $(80 - $found) placeholders..."
$argsList = @(
    "-y", "-hide_banner", "-loglevel", "warning",
    "-f", "concat", "-safe", "0", "-i", $concatFile
)
if (Test-Path $AudioWav) {
    $argsList += @("-i", $AudioWav, "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "192k")
}
$argsList += @(
    "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black,fps=24",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "20",
    "-shortest", $OutVideo
)
& $ff @argsList
Write-Host "DONE -> $OutVideo"
