import difflib
import re
import subprocess
from pathlib import Path
from faster_whisper import WhisperModel

SRT_PATH = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel\ZombieAngel_Ep01.srt")
BLOCKS_DIR = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd5-final\blocks")
LINES_DIR = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd5-final\lines_v2")
ASSETS_DIR = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd7-assets")
OUT_DLG = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd5-final\ep01_gd5_dialogue_155s_v2.wav")
OUT_MIX = Path(r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\ep01_gd5_master_mix_15lufs_v2.wav")
FFMPEG = r"E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
FFPROBE = r"E:\nt170\VSKILL\vAiPlatform\tools\ffmpeg-9.1-essentials_build\bin\ffprobe.exe"
TOTAL_DUR_S = 155.14

BLOCK_LINES = {
    "01A_main_human.mp3":  ("main",   [1, 2, 8, 9, 10, 17]),
    "01B_main_zombie.mp3": ("main",   [21, 22, 23, 24, 25, 26, 27, 28, 31, 32, 33, 38, 39, 40]),
    "02_lisa.mp3":         ("lisa",   [5, 6, 7, 11, 12, 13, 14, 15, 16, 20]),
    "03_gordon.mp3":       ("gordon", [3, 4, 18, 19]),
    "04_system.mp3":       ("system", [29, 30, 34, 35, 36, 37]),
}

def norm_words(s: str):
    return re.findall(r"[a-z0-9']+", s.lower())

def ts_to_ms(ts: str) -> int:
    h, mi, s, ms = map(int, re.match(r"(\d+):(\d+):(\d+),(\d+)", ts.strip()).groups())
    return ((h * 3600 + mi * 60 + s) * 1000) + ms

def parse_srt(path: Path):
    text = path.read_text(encoding="utf-8-sig")
    res = {}
    order = []
    for b in re.split(r"\r?\n\s*\r?\n", text.strip()):
        lines = [l.strip() for l in b.splitlines() if l.strip()]
        if len(lines) < 3:
            continue
        idx = int(re.sub(r"\D", "", lines[0]))
        m = re.match(r"([\d:,]+)\s*-->\s*([\d:,]+)", lines[1])
        if not m:
            continue
        res[idx] = (ts_to_ms(m.group(1)), ts_to_ms(m.group(2)), " ".join(lines[2:]))
        order.append(idx)
    return res, order

def get_dur_s(path: Path) -> float:
    out = subprocess.check_output([
        FFPROBE, "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip()
    return float(out)

def align_global_midpoint(words, expected_lines, block_dur):
    # Global sequence alignment between expected words and whisper words
    exp_flat = []
    line_word_ranges = []
    for line_idx, text in expected_lines:
        tw = norm_words(text)
        st_i = len(exp_flat)
        exp_flat.extend(tw)
        line_word_ranges.append((line_idx, st_i, len(exp_flat) - 1))

    w_tokens = [w[0] for w in words]
    sm = difflib.SequenceMatcher(None, exp_flat, w_tokens, autojunk=False)
    # Map each exp_flat index -> whisper word index
    exp_to_w = [None] * len(exp_flat)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                exp_to_w[i1 + k] = j1 + k
        elif tag == "replace" and (i2 - i1) > 0 and (j2 - j1) > 0:
            for k in range(i2 - i1):
                mapped = j1 + min(j2 - j1 - 1, int(k * (j2 - j1) / (i2 - i1)))
                exp_to_w[i1 + k] = mapped

    # Interpolate any unmapped indices
    for i in range(len(exp_to_w)):
        if exp_to_w[i] is None:
            left = next((exp_to_w[k] for k in range(i - 1, -1, -1) if exp_to_w[k] is not None), 0)
            right = next((exp_to_w[k] for k in range(i + 1, len(exp_to_w)) if exp_to_w[k] is not None), len(words) - 1)
            exp_to_w[i] = min(len(words) - 1, max(0, (left + right) // 2))

    # Extract raw word start/end per line
    raw_spans = []
    for line_idx, s_i, e_i in line_word_ranges:
        ws = exp_to_w[s_i]
        we = max(ws, exp_to_w[e_i])
        raw_spans.append((line_idx, words[ws][1], words[we][2], " ".join(w_tokens[ws:we + 1])))

    # Expand cuts cleanly to silence midpoints (up to 0.15s pre-roll and 0.30s post-roll) so tail consonants NEVER clip
    final_spans = []
    for k, (line_idx, wst, wen, matched_txt) in enumerate(raw_spans):
        if k == 0:
            cut_st = max(0.0, wst - 0.12)
        else:
            prev_en = raw_spans[k - 1][2]
            mid = (prev_en + wst) / 2.0
            cut_st = max(mid, wst - 0.12) if wst > prev_en else max(0.0, wst - 0.03)

        if k == len(raw_spans) - 1:
            cut_en = min(block_dur, wen + 0.35)
        else:
            next_st = raw_spans[k + 1][1]
            if next_st > wen:
                # Give 65% of the inter-line silence to the tail of the current line (max +0.30s)
                cut_en = min(wen + 0.30, wen + (next_st - wen) * 0.65)
            else:
                cut_en = min(block_dur, wen + 0.08)

        final_spans.append((line_idx, cut_st, cut_en, matched_txt))
    return final_spans

def main():
    LINES_DIR.mkdir(parents=True, exist_ok=True)
    srt_map, order = parse_srt(SRT_PATH)
    model = WhisperModel("small", device="cpu", compute_type="int8")

    line_files = {}
    for fname, (spk, idxs) in BLOCK_LINES.items():
        mp3 = BLOCKS_DIR / fname
        block_dur = get_dur_s(mp3)
        segments, _ = model.transcribe(str(mp3), language="en", word_timestamps=True)
        words = []
        for seg in segments:
            if seg.words:
                for w in seg.words:
                    nw = norm_words(w.word)
                    for tok in nw:
                        words.append((tok, float(w.start), float(w.end)))
        expected = [(i, srt_map[i][2]) for i in idxs]
        spans = align_global_midpoint(words, expected, block_dur)
        print(f"=== {fname} ({block_dur:.2f}s) ===")
        for line_idx, st, en, matched_txt in spans:
            out_wav = LINES_DIR / f"line_{line_idx:02d}_{spk}.wav"
            dur = max(0.25, en - st)
            fade_out_st = max(0.0, dur - 0.02)
            subprocess.run([
                FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
                "-ss", f"{st:.3f}", "-t", f"{dur:.3f}", "-i", str(mp3),
                "-af", f"afade=t=in:st=0:d=0.015,afade=t=out:st={fade_out_st:.3f}:d=0.02",
                "-ar", "44100", "-ac", "2", "-c:a", "pcm_s16le", str(out_wav)
            ], check=True)
            line_files[line_idx] = (spk, out_wav)
            print(f"  L{line_idx:02d} [{st:5.2f}->{en:5.2f}s] ({dur:.2f}s) | {matched_txt}")

    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo:d={TOTAL_DUR_S}"]
    filters = []
    mix_inputs = ["[0:a]"]
    adjusted = 0
    for pos_i, idx in enumerate(order):
        spk, wav = line_files[idx]
        start_ms = srt_map[idx][0]
        next_start_ms = srt_map[order[pos_i + 1]][0] if pos_i + 1 < len(order) else int(TOTAL_DUR_S * 1000)
        cmd += ["-i", str(wav)]
        dur = get_dur_s(wav)
        avail = max(0.40, (next_start_ms - start_ms) / 1000.0 - 0.03)
        chain = ["aformat=sample_rates=44100:channel_layouts=stereo"]
        if dur > avail:
            tempo = min(1.45, dur / avail)
            chain.append(f"atempo={tempo:.3f}")
            adjusted += 1
        if spk == "system":
            chain.append("highpass=f=280,lowpass=f=3600")
        chain.append(f"adelay={start_ms}|{start_ms}")
        in_i = pos_i + 1
        filters.append(f"[{in_i}:a]{','.join(chain)}[a{in_i}]")
        mix_inputs.append(f"[a{in_i}]")

    filters.append(f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0,alimiter=limit=0.95[out]")
    cmd += ["-filter_complex", ";".join(filters), "-map", "[out]", "-c:a", "pcm_s16le", str(OUT_DLG)]
    subprocess.run(cmd, check=True)
    print(f"BUILT GD5 DIALOGUE v2 ({adjusted} lines auto-fitted) -> {OUT_DLG}")

    mix_cmd = [
        FFMPEG, "-y", "-hide_banner", "-loglevel", "warning",
        "-i", str(OUT_DLG),
        "-i", str(ASSETS_DIR / "amb_01_ruined_street.wav"),
        "-i", str(ASSETS_DIR / "amb_02_open_lot_wind.wav"),
        "-i", str(ASSETS_DIR / "amb_03_police_station.wav"),
        "-i", str(ASSETS_DIR / "sfx_bass_drop_beat4.wav"),
        "-i", str(ASSETS_DIR / "sfx_hud_activate.wav"),
        "-i", str(ASSETS_DIR / "sfx_hud_ping.wav"),
        "-filter_complex",
        "[0:a]aformat=sample_rates=44100:channel_layouts=stereo[dlg];"
        "[1:a]adelay=0|0[a1];[2:a]adelay=19670|19670[a2];[3:a]adelay=107790|107790[a3];"
        "[4:a]adelay=107790|107790[s1];[5:a]adelay=132020|132020[s2];[6:a]adelay=139380|139380[s3];"
        "[dlg][a1][a2][a3][s1][s2][s3]amix=inputs=7:duration=first:normalize=0,loudnorm=I=-15:TP=-1.0:LRA=11[out]",
        "-map", "[out]", "-c:a", "pcm_s16le", str(OUT_MIX)
    ]
    subprocess.run(mix_cmd, check=True)
    print(f"BUILT GD5 MASTER MIX v2 (-15 LUFS / -1 dBTP) -> {OUT_MIX}")

if __name__ == "__main__":
    main()
