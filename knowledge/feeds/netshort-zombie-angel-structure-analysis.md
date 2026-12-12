# Feeds — Phân tích cấu trúc phim ngắn dọc: "Zombie Angel" (NetShort, 9 tập FREE)

> **Bản chất:** dữ liệu học cá nhân, đo bằng công cụ từ nguồn tại
> `../inbox/netshort/` (gitignored). Nội dung nguồn thuộc bên thứ ba (NetShort) —
> chỉ học cấu trúc, KHÔNG dùng frame/thoại gốc vào sản phẩm (Nhánh A của Chương 7).
> Người phân tích: học viên + AI đo số liệu (ffmpeg 9.1, phân tích SRT), 2026-12-12.

## 1. Dữ liệu nguồn

- 9 tập MP4 720×1280 (9:16 dọc), tổng ~14 phút audio
- Nguồn: NetShort web player (URL + ngày tải trong `../inbox/netshort/sources.md`)
- Phụ đề: Whisper `small/int8/cpu` (159 segments tổng)

## 2. Nhịp cắt — số đo thực (đối chiếu sách)

Chương 8 nêu dải "2–5 giây một shot" cho thể loại 1–2 phút. **Số đo thực của
series này nhanh hơn:**

| Tập | Shots | TB/shot | Min | Max | Dài tập |
|---|---|---|---|---|---|
| Ep01 | 80 | 1.94s | 0.33 | 7.34 | 2:35 |
| Ep02 | 46 | 2.35s | 0.54 | 10.33 | 1:48 |
| Ep03 | 25 | 2.18s | 0.04 | 7.29 | 0:54 |
| Ep04 | 46 | 2.31s | 0.75 | 7.92 | 1:46 |
| Ep05 | 28 | 2.84s | 1.21 | 7.46 | 1:19 |
| Ep06 | 39 | 2.51s | 0.25 | 8.08 | 1:38 |
| Ep07 | 34 | 2.19s | 0.25 | 4.58 | 1:14 |
| Ep08 | 31 | 2.67s | 0.96 | 9.08 | 1:23 |
| Ep09 | 58 | **1.86s** | 0.58 | 5.05 | 1:48 |

**Quan sát:**
- Shot trung bình **1.9–2.8s** — nhanh hơn dải 2–5s trong sách → thể loại thriller
  dọc cắt dồn dập hơn tiêu chuẩn chung
- **Ep09 (climax) cắt nhanh nhất** (1.86s, 58 shots) — dồn nhịp ở tập đỉnh
- **Ep05 chậm nhất** (2.84s) — tập thoại/drama, ít hành động
- Shot dài nhất 10.33s (Ep02), ngắn nhất 0.04s (Ep03 — flash cut gây giật)

## 3. Thoại — hook, mật độ, cliffhanger

| Tập | Thoại đầu | Phủ thoại | Segments | Gap dài nhất |
|---|---|---|---|---|
| Ep01 | **20.8s** | 87% | 40 | 0s |
| Ep02 | 2.6s | 86% | 17 | 4.2s @68.8s |
| Ep03 | 0.9s | 80% | 9 | 3.5s @15.4s |
| Ep04 | 9.2s | 80% | 15 | 3.6s @55.6s |
| Ep05 | 0s | **100%** | 8 | 0s |
| Ep06 | 3.0s | 97% | 34 | 0s |
| Ep07 | 2.2s | **60%** | 5 | **26.5s** @33s |
| Ep08 | 14.2s | 83% | 18 | 0s |
| Ep09 | 0s | **100%** | 13 | 0s |

**Quan sát:**
- **2 kiểu hook:** (a) hook hình — Ep01 mở bằng 20s hành động không lời (zombie
  tấn công); (b) hook thoại — thoại từ giây 0 (Ep05, Ep09)
- **Mật độ thoại 80–97%** là chuẩn; Ep07 là tập hành động ngoại lệ (60%, gap 26.5s
  không lời giữa tập)
- **Cliffhanger:** thoại cuối kết thúc 0.2–7.4s trước khi hết tập — câu nói dở dang
  được cắt giữa chừng, đúng công thức "cắt trước khi câu hỏi được trả lời"

## 4. Màu sắc & ánh sáng — số đo từ palette + keyframes

| Tập | Luma (0–255) | Bão hòa (0–1) | Bảng màu chủ đạo |
|---|---|---|---|
| Ep01 | 77.2 | 0.328 | #DBD2CD #8D7466 #2C2522 |
| Ep02 | 75.6 | 0.265 | #E7D4C8 #B3978E #181515 |
| Ep03 | 74.5 | 0.219 | #F9F0E6 #B59A8D #261F1E |
| Ep04 | 69.5 | 0.241 | #E2E0DF #B1A198 #030304 |
| Ep05 | 66.7 | 0.240 | #DFD6D2 #AD9A92 #120E0E |
| Ep06 | **57.0** | 0.218 | #CFCBC9 #574E49 #211A18 |
| Ep07 | 80.2 | 0.222 | #E4E2E0 #070506 #5A4C45 |
| Ep08 | 78.3 | 0.215 | #E0DBD4 #847269 #4B3F3B |
| Ep09 | 75.3 | 0.304 | #E2DCD9 #150F0F #342824 |

**Công thức màu rút ra:**
- **Tối + nhạt màu:** luma chỉ 57–80/255, bão hòa 0.21–0.33 — chuẩn thriller
  kinh dị (tránh màu tươi)
- **Cặp đối chọi:** da người ấm (#DBD2CD–#E7D4C8 — nâu be) vs bóng tối nâu-đen
  (#120F10–#2C2522) — nhân vật luôn nổi trên nền tối
- **#00FF00 xuất hiện trong mọi palette** = chroma key green screen → series dùng
  VFX composite (hiệu ứng máu/zombie) — kỹ thuật đáng học: thực tế quay green
  screen rồi ghép hiệu ứng, không quay thật
- Ep06 tối nhất (luma 57) = tập "tunnel/đêm" cảm giác; Ep07 sáng nhất (80) = tập
  ban ngày

## 5. Công thức cấu trúc học được (dùng cho series bất kỳ, không chỉ zombie)

Tập ~90s dọc 9:16:
1. **Hook 0–5s:** hành động táo bạo KHÔNG lời HOẶC câu thoại gây sốc từ giây 0
2. **Thân:** thoại phủ 80–97%, cắt 2–3s/shot, một khoảng lặng kéo dài (nghỉ thở)
   nếu tập hành động
3. **Cú ngoặt ~60% thời lượng**
4. **Cliffhanger:** câu thoại dở dang, cắt 0–7s trước khi hết tập
5. **Màu:** tối, nhạt màu, da ấm nổi trên nền tối; VFX quay green screen
6. **Kỹ thuật VFX:** hành động khó quay thật → green screen + composite

## 6. Ranh giới (nhắc lại)

- ✅ Học: cấu trúc, nhịp, màu, kỹ thuật — là kiến thức phổ quát, không có bản quyền
- ❌ Không: dùng frame NetShort làm ảnh mốc/tham chiếu I2V; copy thoại; tái hiện
  nội dung; thương mại hóa
- Làm phim của mình = viết kịch bản mới hoàn toàn (Nhánh C, phòng sạch Chương 7),
  ảnh mốc tự sinh từ prompt tự viết

## 7. Cách tái tạo số liệu

Scripts trong `../inbox/netshort/zombie-angel/`:
- `analyze_structure.ps1` — scene detect (ngưỡng 0.3) + keyframes + palette
- `analyze_dialogue.ps1` — timing thoại từ SRT
- `analyze_color.ps1` — hex palette + luma/saturation từ keyframes
- Output: `_analysis/` (scenes.csv, stats.csv, palette_hex.csv, luma_sat.csv, keyframes/)
