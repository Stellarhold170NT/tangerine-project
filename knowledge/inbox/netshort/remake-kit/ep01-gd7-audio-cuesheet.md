# Audio Cue Sheet GĐ7 — Zombie Angel Ep01 (`155.14s`)

> **Mục tiêu mix (Chương 12 §12.6):** Xuất chuẩn **`-16` đến `-14 LUFS`** (mục tiêu `-15 LUFS`), true peak **`≤ -1 dBTP`**, nhạc nền thấp hơn thoại **`10–15 dB`** (bật *auto-ducking*), không có khoảng im lặng chết giữa 2 câu thoại.
> **Kho lưu tài sản âm thanh:** `E:\nt170\VSKILL\vAiPlatform\tangerine-project\.media-root\zombie-learning\audio\gd7-assets\`

---

## 1. Lớp Ambience (Âm nền không gian chạy liên tục — `0 credit`)

| Track | File đã tạo sẵn / Nguồn | Khoảng thời gian | Shot | Ghi chú |
|---|---|---|---|---|
| **AMB-01** | `amb_01_ruined_street.wav` *(đã tạo sẵn)* | `0.00 → 20.00s` | `01–05` | Gió bụi trầm rít qua tòa nhà đổ nát (làm nền cho Beat 1) |
| **AMB-02** | `amb_02_open_lot_wind.wav` *(đã tạo sẵn)* | `19.67 → 107.79s` | `06–58` | Gió ngoài trời bãi đất trống ven sân vận động bỏ hoang |
| **AMB-03** | `amb_03_police_station.wav` *(đã tạo sẵn)* | `107.79 → 155.14s` | `59–80` | Room tone phòng bê tông kín ẩm u ám (đồn cảnh sát bỏ hoang) |

---

## 2. Lớp SFX điểm nhấn (12 mốc gắn đúng Shot & giây)

| # | Giây | Shot | Hiệu ứng cần đặt | Trạng thái / Từ khóa tìm miễn phí trên CapCut |
|---:|---:|---:|---|---|
| 1 | `0.40s` | `01` | Tòa nhà đổ sập + gạch đá lăn | CapCut SFX: `building collapse rumble debris` |
| 2 | `2.00s` | `02` | Tiếng gầm gừ zombie + bước chân chạy | CapCut SFX: `zombie growl horde running` |
| 3 | `6.75s` | `03` | Tiếng thở gấp nhẹ / chuyển cảnh êm | CapCut SFX: `cinematic whoosh soft transition` |
| 4 | `24.92s` | `09` | Tiếng bao tải bố rơi bịch xuống đất | CapCut SFX: `heavy bag thud drop dirt` |
| 5 | `29.71s` | `12` | Tiếng cửa xe SUV kim loại mở kẹt + bốt đạp sỏi | CapCut SFX: `car door open gravel footsteps` |
| 6 | `74.30s` | `37` | Tiếng lên đạn súng ngắn (*cocking pistol*) | CapCut SFX: `pistol cocking metallic click` |
| 7 | `81.62s` | `42` | **Tiếng súng nổ đanh + ù tai nhẹ** | CapCut SFX: `gunshot pistol loud echo` |
| 8 | `85.38s` | `44` | **Bầy zombie gào rú rầm rập kéo tới** | CapCut SFX: `zombie horde roar footsteps` |
| 9 | `95.25s` | `52` | Động cơ xe SUV rồ ga + lốp trượt sỏi phóng đi | CapCut SFX: `suv engine rev tires gravel peel out` |
| 10 | `107.79s` | `59` | **Bass drop ngắt cảnh** sang Đồn cảnh sát | `sfx_bass_drop_beat4.wav` *(đã tạo sẵn)* |
| 11 | `132.02s` | `71` | **Tiếng "ting / bíp" sci-fi kích hoạt Hệ thống** | `sfx_hud_activate.wav` *(đã tạo sẵn)* |
| 12 | `139.38s` | `74` | **Tiếng thông báo nhiệm vụ Healing Engine** | `sfx_hud_ping.wav` *(đã tạo sẵn)* |

---

## 3. Lớp Nhạc nền BGM (3 chặng — đặt thấp hơn thoại `10–15 dB`)

| Chặng | Thời gian | Beat | Mood & Từ khóa tìm miễn phí trên CapCut / Pixabay |
|---|---|---|---|
| **BGM-01** | `0.00 → 19.67s` | Beat 1 | Tận thế căng thẳng, bass trầm dồn dập (`post apocalyptic dark tension trailer`) |
| **BGM-02** | `29.71 → 107.79s` | Beat 2–3 | Kịch tính tăng dần → cao trào hành động lúc bắn súng & zombie (`dark thriller suspense rising action`) |
| **BGM-03** | `110.50 → 155.14s` | Beat 4–7 | Ngưng nhạc `107.79–110.50s` (*silence drop*), vào tông u ám bí ẩn pha điện tử sci-fi (`dark mystery sci-fi synth drone`) |

---

## 4. Cách chạy trộn âm tự động chuẩn LUFS

1. Thả các file nhạc/SFX bạn chọn thêm (tùy chọn) vào `.media-root\zombie-learning\audio\gd7-assets\`.
2. Chạy script [mix_audio_gd7.ps1](file:///e:/nt170/VSKILL/vAiPlatform/tangerine-project/knowledge/inbox/netshort/remake-kit/mix_audio_gd7.ps1) để tự động trộn **Thoại + Ambience + SFX sẵn có** và chuẩn hóa về **`-15 LUFS / -1 dBTP`** (`ffmpeg loudnorm`).
