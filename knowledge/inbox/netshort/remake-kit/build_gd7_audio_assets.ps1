# Tao san 3 track Ambience co so + 3 SFX sci-fi/drop bang ffmpeg (0 credit)
$ErrorActionPreference = "Stop"
$ff = "E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
$outDir = "E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd7-assets"
New-Item -ItemType Directory -Force $outDir | Out-Null

# 1) AMB-01: Ruined street dark wind rumble (22s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "anoisesrc=color=brown:duration=22:sample_rate=44100" `
  -af "lowpass=f=320,highpass=f=45,tremolo=f=0.25:d=0.35,volume=-18dB,afade=t=in:d=1,afade=t=out:st=20:d=2" `
  -ac 2 "$outDir\amb_01_ruined_street.wav"

# 2) AMB-02: Open abandoned lot breezy wind (90s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "anoisesrc=color=pink:duration=90:sample_rate=44100" `
  -af "bandpass=f=420:width_type=h:w=300,tremolo=f=0.18:d=0.4,volume=-22dB,afade=t=in:d=1.5,afade=t=out:st=88:d=2" `
  -ac 2 "$outDir\amb_02_open_lot_wind.wav"

# 3) AMB-03: Abandoned police station eerie room tone (50s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "anoisesrc=color=brown:duration=50:sample_rate=44100" `
  -af "lowpass=f=180,highpass=f=35,volume=-20dB,afade=t=in:d=1,afade=t=out:st=48:d=2" `
  -ac 2 "$outDir\amb_03_police_station.wav"

# 4) SFX: Beat 4 scene-cut bass drop (2.5s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "aevalsrc='0.7*sin(2*PI*(110*exp(-1.2*t))*t)*exp(-1.5*t)':d=2.5:s=44100" `
  -af "lowpass=f=180,volume=-4dB" -ac 2 "$outDir\sfx_bass_drop_beat4.wav"

# 5) SFX: System HUD activate sci-fi chime (1.5s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "aevalsrc='(0.4*sin(2*PI*880*t)+0.3*sin(2*PI*1320*t)+0.2*sin(2*PI*1760*t))*exp(-3.2*t)':d=1.5:s=44100" `
  -af "highpass=f=500,volume=-6dB" -ac 2 "$outDir\sfx_hud_activate.wav"

# 6) SFX: Healing Engine mission ping (1.0s)
& $ff -y -hide_banner -loglevel error -f lavfi -i "aevalsrc='(0.5*sin(2*PI*1046.5*t)+0.35*sin(2*PI*1568*t))*exp(-4.5*t)':d=1.0:s=44100" `
  -af "highpass=f=600,volume=-6dB" -ac 2 "$outDir\sfx_hud_ping.wav"

Write-Output "GENERATED 3 AMBIENCE + 3 SFX FILES (0 CREDITS) -> $outDir"
