import asyncio
import re
import subprocess
from pathlib import Path
import edge_tts

SRT_PATH = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel\ZombieAngel_Ep01.srt")
OUT_DIR = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd4-scratch")
FFMPEG = r"E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
FFPROBE = r"E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffprobe.exe"
TOTAL_DUR_S = 155.14

SPEAKER_MAP = {
    1: "main", 2: "main", 8: "main", 9: "main", 10: "main", 17: "main",
    21: "main", 22: "main", 23: "main", 24: "main", 25: "main", 26: "main",
    27: "main", 28: "main", 31: "main", 32: "main", 33: "main",
    38: "main", 39: "main", 40: "main",
    5: "lisa", 6: "lisa", 7: "lisa", 11: "lisa", 12: "lisa", 13: "lisa",
    14: "lisa", 15: "lisa", 16: "lisa", 20: "lisa",
    3: "gordon", 4: "gordon", 18: "gordon", 19: "gordon",
    29: "system", 30: "system", 34: "system", 35: "system", 36: "system", 37: "system",
}

VOICES = {
    "main":   ("en-US-AndrewNeural", "+0%"),
    "lisa":   ("en-US-AvaNeural",    "+5%"),
    "gordon": ("en-GB-RyanNeural",   "+0%"),
    "system": ("en-US-AriaNeural",   "+10%"),
}

def ts_to_ms(ts: str) -> int:
    m = re.match(r"(\d+):(\d+):(\d+),(\d+)", ts.strip())
    h, mi, s, ms = map(int, m.groups())
    return ((h * 3600 + mi * 60 + s) * 1000) + ms

def parse_srt(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\r?\n\s*\r?\n", text.strip())
    items = []
    for b in blocks:
        lines = [l.strip() for l in b.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        idx = int(re.sub(r"\D", "", lines[0]))
        m = re.match(r"([\d:,]+)\s*-->\s*([\d:,]+)", lines[1])
        if not m:
            continue
        items.append((idx, ts_to_ms(m.group(1)), ts_to_ms(m.group(2)), " ".join(lines[2:])))
    return items

def get_dur_s(path: Path) -> float:
    out = subprocess.check_output([
        FFPROBE, "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip()
    return float(out)

async def gen_one(spk, dialogue, out_mp3):
    voice, rate = VOICES[spk]
    comm = edge_tts.Communicate(dialogue, voice=voice, rate=rate)
    await comm.save(str(out_mp3))

async def main():
    lines_dir = OUT_DIR / "lines"
    trim_dir = OUT_DIR / "lines_trimmed"
    lines_dir.mkdir(parents=True, exist_ok=True)
    trim_dir.mkdir(parents=True, exist_ok=True)

    items = parse_srt(SRT_PATH)
    # 1) Ensure raw mp3 exists
    sem = asyncio.Semaphore(6)
    async def worker(spk, dlg, path):
        async with sem:
            await gen_one(spk, dlg, path)

    tasks = []
    entries = []
    for i, (idx, start_ms, end_ms, dlg) in enumerate(items):
        spk = SPEAKER_MAP.get(idx, "main")
        raw_mp3 = lines_dir / f"line_{idx:02d}_{spk}.mp3"
        next_start_ms = items[i + 1][1] if i + 1 < len(items) else int(TOTAL_DUR_S * 1000)
        entries.append((idx, start_ms, next_start_ms, spk, raw_mp3))
        if not raw_mp3.exists():
            tasks.append(worker(spk, dlg, raw_mp3))
    if tasks:
        await asyncio.gather(*tasks)

    # 2) Trim leading/trailing silence & auto-fit tempo so NO line ever overlaps the next line
    adjusted = 0
    trimmed_entries = []
    for idx, start_ms, next_start_ms, spk, raw_mp3 in entries:
        trim_wav = trim_dir / f"line_{idx:02d}_{spk}.wav"
        # Trim silence first
        subprocess.run([
            FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(raw_mp3),
            "-af", "silenceremove=start_periods=1:start_threshold=-40dB:detection=peak,areverse,silenceremove=start_periods=1:start_threshold=-40dB:detection=peak,areverse",
            "-ar", "44100", "-ac", "2", str(trim_wav)
        ], check=True)

        dur = get_dur_s(trim_wav)
        avail = max(0.35, (next_start_ms - start_ms) / 1000.0 - 0.05)
        tempo = 1.0
        if dur > avail:
            tempo = min(1.55, dur / avail)
            adjusted += 1
            print(f"  Auto-fit line {idx:02d} ({spk}): {dur:.2f}s -> {avail:.2f}s (atempo={tempo:.2f}x)")

        trimmed_entries.append((idx, start_ms, spk, trim_wav, tempo))

    # 3) Mix into master 155.14s WAV with zero overlap
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo:d={TOTAL_DUR_S}"]
    for _, _, _, wav, _ in trimmed_entries:
        cmd += ["-i", str(wav)]

    filters = []
    mix_inputs = ["[0:a]"]
    for i, (idx, start_ms, spk, _, tempo) in enumerate(trimmed_entries, start=1):
        chain = ["aformat=sample_rates=44100:channel_layouts=stereo"]
        if tempo > 1.001:
            chain.append(f"atempo={tempo:.3f}")
        if spk == "system":
            chain.append("highpass=f=300,lowpass=f=3400")
        chain.append(f"adelay={start_ms}|{start_ms}")
        filters.append(f"[{i}:a]{','.join(chain)}[a{i}]")
        mix_inputs.append(f"[a{i}]")

    filters.append(f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0,alimiter=limit=0.95[out]")
    out_wav = OUT_DIR / "ep01_scratch_dialogue_155s_v2.wav"
    cmd += ["-filter_complex", ";".join(filters), "-map", "[out]", "-c:a", "pcm_s16le", str(out_wav)]
    subprocess.run(cmd, check=True)
    print(f"FIXED OVERLAPS ({adjusted} lines auto-fitted) -> {out_wav}")

if __name__ == "__main__":
    asyncio.run(main())
