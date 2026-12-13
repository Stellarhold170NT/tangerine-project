# Tron 4 lop am thanh (Thoai + 3 Ambience + 3 SFX + tuy chon BGM) va chuan hoa -15 LUFS / -1 dBTP (Chuong 12 §12.6)
param(
    [string]$DialogueWav = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd4-scratch\ep01_scratch_dialogue_155s_v2.wav",
    [string]$AssetsDir   = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd7-assets",
    [string]$BgmFile     = "",
    [string]$OutWav      = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\ep01_master_mix_15lufs.wav"
)

$ErrorActionPreference = "Stop"
$ff = "E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"

$amb1 = Join-Path $AssetsDir "amb_01_ruined_street.wav"
$amb2 = Join-Path $AssetsDir "amb_02_open_lot_wind.wav"
$amb3 = Join-Path $AssetsDir "amb_03_police_station.wav"
$drop = Join-Path $AssetsDir "sfx_bass_drop_beat4.wav"
$hud1 = Join-Path $AssetsDir "sfx_hud_activate.wav"
$hud2 = Join-Path $AssetsDir "sfx_hud_ping.wav"

$inputs = @(
    "-i", $DialogueWav,
    "-i", $amb1,
    "-i", $amb2,
    "-i", $amb3,
    "-i", $drop,
    "-i", $hud1,
    "-i", $hud2
)

$fc = @(
    "[0:a]aformat=sample_rates=44100:channel_layouts=stereo[dlg]",
    "[1:a]adelay=0|0[a1]",
    "[2:a]adelay=19670|19670[a2]",
    "[3:a]adelay=107790|107790[a3]",
    "[4:a]adelay=107790|107790[s1]",
    "[5:a]adelay=132020|132020[s2]",
    "[6:a]adelay=139380|139380[s3]"
)

$mixList = "[dlg][a1][a2][a3][s1][s2][s3]"
$mixCount = 7

if ($BgmFile -ne "" -and (Test-Path $BgmFile)) {
    $inputs += @("-stream_loop", "-1", "-i", $BgmFile)
    $fc += "[7:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:155.14,volume=-14dB[bgm]"
    $mixList += "[bgm]"
    $mixCount = 8
}

$fc += "${mixList}amix=inputs=${mixCount}:duration=first:normalize=0,loudnorm=I=-15:TP=-1.0:LRA=11[out]"

& $ff -y -hide_banner -loglevel warning @inputs -filter_complex ($fc -join ";") -map "[out]" -c:a pcm_s16le $OutWav
Write-Output "DONE MASTER MIX (-15 LUFS / -1 dBTP) -> $OutWav"
