# Trích xuất phụ đề NetShort bằng Whisper (local)

> Dùng khi đã tải video theo SKILL.md (bước 1–5) và cần phụ đề/text thoại.
> NetShort web KHÔNG có file VTT/SRT riêng — Whisper nghe → chép là đường chính.

## Cài đặt

```powershell
pip install faster-whisper "av==14.2.0"
```

**Khóa `av==14.2.0` bắt buộc.** Lỗi đã gặp: PyAV 19.0.2 bỏ tham số
`metadata_errors` mà faster-whisper gọi trong `decode_audio` → `TypeError:
open() got an unexpected keyword argument 'metadata_errors'`. Nếu đã cài av
mới hơn, hạ xuống: `pip install "av==14.2.0"`. Test trước khi chạy:

```python
import av
c = av.open(video_path, metadata_errors="ignore")  # lỗi này = av sai version
```

## Script đã chạy đúng (Windows, CPU)

Lưu thành `transcribe.py` cạnh video:

```python
import time
from faster_whisper import WhisperModel

video = r"C:\Users\Admin\Downloads\netshort-learning\<TenPhim>_Ep<N>.mp4"
model = WhisperModel("small", device="cpu", compute_type="int8")

segments, info = model.transcribe(video, language="en", vad_filter=True,
                                  vad_parameters={"min_silence_duration_ms": 300})

def ts(sec):
    h = int(sec // 3600); m = int(sec % 3600 // 60); s = int(sec % 60)
    ms = int((sec - int(sec)) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

srt, txt = [], []
for i, seg in enumerate(segments, 1):
    text = seg.text.strip()
    srt.append(f"{i}\n{ts(seg.start)} --> {ts(seg.end)}\n{text}\n")
    txt.append(text)

open(video.replace(".mp4", ".srt"), "w", encoding="utf-8").write("\n".join(srt))
open(video.replace(".mp4", "_transcript.txt"), "w", encoding="utf-8").write(" ".join(txt))
```

## Tham số và lý do

| Tham số | Giá trị | Lý do |
|---|---|---|
| model | `small` | Đủ cho thoại drama rõ; tải lần đầu ~460MB |
| device | `cpu` | GPU rời yếu (MX350 2GB) chậm hơn CPU; chỉ lên GPU nếu VRAM ≥ 6GB |
| compute_type | `int8` | Giảm RAM/VRAM ~4x, chênh chất lượng không đáng kể |
| language | `"en"` | Khoá ngôn ngữ, tránh Whisper đoán sai |
| vad_filter | `True` | Cắt im lặng/nhạc nền, giảm segment rác |

## Hiệu năng đã đo

- 2:48 audio (720×1280, 35 đoạn thoại) → **74.6s** trên CPU với `small`/`int8`.
- Cứ ~2 phút audio tính ~1 phút xử lý; tăng `base` nếu cần nhanh, `medium`
  nếu cần chính xác hơn nhưng chậm gấp ~3.

## Chất lượng và lỗi đã gặp

- Kết quả tốt: thoại chính, kể cả thoại đè nhạc nền.
- Whisper đôi khi GHÉP NHẦM từ nghe liền nhau (thí dụ thực tế: "30 panels,
  analytics" → `"30 panellytics"`). Rà những từ vô nghĩa trong SRT trước khi
  dùng; sửa tay từng chỗ ngắn.
- Đoạn mở đầu inner-monologue không có nhạc dẫn → timestamp chính xác từ 0:00.

## Xuất bản dịch (tuỳ chọn)

Transcript tiếng Anh xong có thể dịch sang tiếng Việt bằng model chat, giữ
timestamp của SRT gốc để song song hai cột. Không dùng Whisper dịch trực tiếp
— nhiệm vụ dịch thuộc model chat, chất lượng hơn nhiều.
