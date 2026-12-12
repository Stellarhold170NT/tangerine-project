import os, time
from faster_whisper import WhisperModel

SERIES_DIR = r"E:\nt170\VSKILL\vAiPlatform\tangerine-project\knowledge\inbox\netshort\zombie-angel"
MODEL = WhisperModel("small", device="cpu", compute_type="int8")

def ts(sec):
    h = int(sec // 3600); m = int(sec % 3600 // 60); s = int(sec % 60)
    ms = int((sec - int(sec)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

mp4s = sorted(f for f in os.listdir(SERIES_DIR) if f.endswith(".mp4"))
total0 = time.time()
for name in mp4s:
    video = os.path.join(SERIES_DIR, name)
    if os.path.exists(video.replace(".mp4", ".srt")):
        print(f"SKIP {name} (da co srt)"); continue
    t0 = time.time()
    segments, info = MODEL.transcribe(video, language="en", vad_filter=True,
                                      vad_parameters={"min_silence_duration_ms": 300})
    srt, txt = [], []
    for i, seg in enumerate(segments, 1):
        text = seg.text.strip()
        srt.append(f"{i}\n{ts(seg.start)} --> {ts(seg.end)}\n{text}\n")
        txt.append(text)
    open(video.replace(".mp4", ".srt"), "w", encoding="utf-8").write("\n".join(srt))
    open(video.replace(".mp4", "_transcript.txt"), "w", encoding="utf-8").write(" ".join(txt))
    print(f"DONE {name}: {info.duration:.0f}s audio, {len(srt)} segments, {time.time()-t0:.0f}s")

print(f"ALL DONE in {time.time()-total0:.0f}s")
