# Kế hoạch sản xuất Video GĐ6 v2 — 33 giây đầu Zombie Angel Ep01 (Multi-shot Timestamp)

> **Canvas:** https://dreamina.capcut.com/ai-tool/ai-canvas/bd40f03e-74af-4b35-865a-66013aae2cb2
> **Model & Chuẩn xuất:** `seedance_2.0_fast` · `m2v` · `720p` · `9:16` · `strictly no music`
> **Tổng thời lượng:** `35 giây` (**6 node video**) · **Chi phí dự kiến:** `~630 credit` (đã qua `tangerine cost guard: allow`)
> **Trạng thái:** Đã nạp sẵn prompt & reference chips (`{{node:...}}`, `{{res:...}}`) trên Canvas (**0 credit đã chi** — chờ người dùng bấm Run trên Web UI).

---

## 1. Quy ước nhất quán & Kỹ thuật sử dụng (v2)

1. **Master Shot → Shot Chaining (`MASTER-LOT-3P` — `node_qx16vd3tqp`):**
   - Khóa cứng toàn bộ bối cảnh bãi đất cho `VID-02 / 05 / 06 / 07`: **SUV rêu đậu hướng TRÁI (`facing LEFT`)**, **Lisa đứng bên TRÁI Gordon**, ánh sáng chiều muộn hắt từ bên trái, túi đồ ăn gọn `25cm`.
   - Không gắn ảnh `LOC` góc rộng vào các shot cận cảnh/cowboy shot.
2. **Multi-shot Timestamp Prompt (`0-2s / 2-4s / 4-6s` + `Hard cut to`):**
   - Thay vì mỗi clip 4–5s đứng im 1 góc máy, mỗi clip 5–6s chia **2–3 cú cắt góc máy liên hoàn** bám sát nhịp `ASL ~1.94s` của bản gốc NetShort.
3. **Né kiểm duyệt kiểm duyệt `20105` cho cảnh ân ái (`VID-02`):**
   - Không dùng `SHOT-04` (cận hôn cổ dễ dính `20105`) để sinh video; dùng tổ hợp PG-13 mặc đủ trang phục: `SHOT-02B` (giày cao gót qua cửa kính) → `SHOT-03` (tay áp kính ngược sáng) → `SHOT-05B` (2 người áp sát trong khoang xe).
   - Loại bỏ `SHOT-05C` (vượt trần 5 take lỗi giải phẫu 2 bàn tay chồng lên nhau).
4. **Audio & Lip-sync sạch (`strictly no music` + pad `≥ 2.30s`):**
   - Mọi file audio thoại đính kèm đã được pad khoảng lặng cuối câu lên `≥ 2.30s` (né lỗi `Audio duration must be at least 2s` của Seedance/Dreamina).
   - Toàn bộ 6 prompt đều khóa **`strictly no background music`** để tránh model tự chèn nhạc ngẫu nhiên, giữ nền sạch cho bản mix **R&B Slow Jam (`rnb_sensual_30s.wav`)** + SFX ở GĐ7.

---

## 2. Bảng tổng hợp 6 Node Video & Mapping Lời Thoại

| Node | Node ID | Thời lượng | Ảnh tham chiếu (`{{node:...}}`) | Audio tham chiếu (`{{res:...}}`) | Mapping Lời Thoại (nguyên văn) | Âm thanh GĐ7 |
|---|---|---:|---|---|---|---|
| **VID-01** | `node_v84zkmk0cs` | `6s` | `SHOT-01` (`node_bpjfydnkfa`), `SHOT-02` (`node_m40naa4das`) | *(Không thoại)* | *(Hook hình tận thế `0.00–6.00s`)* | `AMB-01` + SFX sập nhà & zombie |
| **VID-02** | `node_g4fc10qdqg` | `8s` | `SHOT-02B` (`node_gg1xh74bdn`), `SHOT-03` (`node_ev4w206a7p`), `SHOT-05B` (`node_xzpz1sgnjb`) | *(Không thoại)* | *(Cảnh ân ái trong SUV `6.00–14.00s`)* | Nhạc R&B Slow Jam (`rnb_sensual_30s.wav`) |
| **VID-04** | `node_hm5mctfmge` | `5s` | `SHOT-06` (`node_adc59zjn6n`), `SHOT-07` (`node_9669q9t1fb`) | `5332e655-3c6e-4bef-93f0-340e74eb0a09` | **Câu 1–2a (Nam chính):** *"I found a lot of food this time. Enough for us."* | `AMB-02` + tiếng bước chân chạy (đan xen 1–2s R&B ở GĐ7) |
| **VID-05** | `node_65kn8t4yzk` | `5s` | `SHOT-08` (`node_0x2yhwf1x4`), `SHOT-10` (`node_sd2e33a9gj`) | `15e5a408-cd98-446c-8eb5-8e3261e713a6` | **Câu 2b (Nam chính):** *"Lisa! What are you doing?!"* | `AMB-02` + ngắt nhạc R&B đột ngột |
| **VID-06** | `node_s7y61622xx` | `5s` | `SHOT-10B` (`node_xg5mgvtv3t`), `SHOT-11` (`node_g1375zwypx`) | *(Không thoại)* | *(Túi đồ ăn rơi xuống đất → cửa SUV mở & bốt Gordon bước xuống)* | SFX túi rơi bịch + cửa SUV kẹt + bốt đạp sỏi |
| **VID-07** | `node_xn48r8d70c` | `6s` | `SHOT-12` (`node_c35t4v887p`) | `28f989c3-868f-464e-82b8-f2a9d9801228` | **Câu 3–4 (Gordon):** *"Couldn't you just listen quietly? What are you yelling for?"* | `AMB-02` + vào `BGM-02` kịch tính |

> **Lưu ý tiết kiệm credit:** **KHÔNG cần bấm chạy** `VID-01B` (`node_dnqpxsdcma`) và `VID-03` (`node_qk6egae016`) — cả hai đã được gộp thẳng vào `VID-01` và `VID-02`. Nên bấm thử **`VID-01` và `VID-02` trước** để kiểm duyệt rồi mới bấm nốt `VID-04..07`.

---

## 3. Chi tiết từng Node Video (Ảnh ref, Kỹ thuật, Prompt nguyên văn)

### 3.1 `VID-01` — Mở đầu tận thế & Zombie tấn công (`0–6s`)
- **Node ID:** `node_v84zkmk0cs` · **Thời lượng:** `6s` · **Thoại:** Không thoại
- **Ảnh tham chiếu:**
  - `SHOT-01` (`node_bpjfydnkfa`): Toàn cảnh đại lộ đổ nát, tòa nhà sập, đám đông bỏ chạy (đã duyệt 10/10).
  - `SHOT-02` (`node_m40naa4das`): Cận góc thấp sát mặt đường, 3 zombie lao vào nạn nhân (đã bỏ ref `LOC-01`).
- **Kỹ thuật:** Multi-shot Timestamp 2 nhịp (`0–3s` toàn cảnh → `3–6s` cận mặt đất), khóa PG-13 (bụi mù, không máu me lộ liễu) để qua kiểm duyệt.
- **Prompt trên Canvas:**
  ```text
  Multi-shot cinematic apocalyptic sequence, vertical 9:16, 35mm film grain, no background music. 0-3s: Starting from {{node:node_bpjfydnkfa}}, extreme wide ruined avenue shot as damaged concrete buildings collapse in billowing dust, panicked survivors flee down the street while a horde of hunched zombies surges forward. 3-6s: Hard cut to low ground-level close-up {{node:node_m40naa4das}}, three ragged zombies rush and swarm over a fallen survivor in swirling street dust (chaotic PG-13 action, dusty haze, no explicit gore). Realistic city rumble, collapsing debris, chaotic footsteps and guttural zombie snarls, strictly no music.
  ```

---

### 3.2 `VID-02` — Cảnh ân ái PG-13 trong xe SUV (`6–14s`, `8s`)
- **Node ID:** `node_g4fc10qdqg` · **Thời lượng:** `8s` · **Thoại:** Không thoại
- **Ảnh tham chiếu:**
  - `SHOT-02B` (`node_gg1xh74bdn`): Góc ngoài cửa kính SUV hướng TRÁI, chân giày cao gót hồng duỗi thẳng qua bệ cửa, 2 người ôm nhau bên trong.
  - `SHOT-03` (`node_ev4w206a7p`): Bàn tay nữ ngược sáng áp lên mặt kính xe mờ bụi.
  - `SHOT-05B` (`node_xzpz1sgnjb`): Cận mặt trong khoang xe tối, Gordon úp sát má/cạnh cổ Lisa, cả hai mặc đủ đồ.
- **Kỹ thuật:** Multi-shot Timestamp 3 nhịp (`0–2.5s` / `2.5–5s` / `5–8s`), PG-13 gợi cảm bằng chi tiết cận & ngược sáng (né hoàn toàn `20105` và lỗi *"tay lau kính"*). Ở GĐ7 có thể chèn thêm `1.2s` ảnh tĩnh 2K `SHOT-04` + slow-zoom nếu muốn kéo dài nhịp R&B.
- **Prompt trên Canvas:**
  ```text
  Multi-shot cinematic PG-13 romantic drama sequence inside and beside a parked SUV, vertical 9:16, warm late-afternoon light, 35mm film grain, no background music. 0-2.5s: Starting from {{node:node_gg1xh74bdn}}, tight exterior shot on the open window of the dusty moss-green SUV facing LEFT, Lisa's bare leg in a pink high-heel sways gently over the sill as the SUV rocks subtly while the couple embraces dimly inside. 2.5-5s: Hard cut to backlit silhouette {{node:node_ev4w206a7p}}, Lisa's open hand presses gently against the dusty sunlit glass window and slides slowly downward. 5-8s: Hard cut to intimate close-up {{node:node_xzpz1sgnjb}} inside the dim cabin, both fully clothed, Gordon leans closely against Lisa's cheek and jawline as she tilts her head back with eyes closed and soft breathless exhales. Quiet desert wind, subtle leather creak and soft breathing, strictly no music.
  ```

---

### 3.3 `VID-04` — Nam chính hớn hở chạy về khoe đồ ăn & cận mặt cười (`5s`)
- **Node ID:** `node_hm5mctfmge` · **Thời lượng:** `5s`
- **Ảnh tham chiếu:**
  - `SHOT-06` (`node_adc59zjn6n`): Cowboy shot chạy hớn hở ôm túi bố gọn `25cm`.
  - `SHOT-07` (`node_9669q9t1fb`): Cận mặt cười ấm áp nói câu tiếp theo.
- **Audio tham chiếu:** `{{res:5332e655-3c6e-4bef-93f0-340e74eb0a09}}` (`≥ 2.30s`)
- **Lời thoại mapping:** *"I found a lot of food this time. Enough for us."* (Câu 1–2a, Nam chính).
- **Kỹ thuật:** Multi-shot Timestamp 2 nhịp (`0–2.5s` chạy hớn hở → `2.5–5s` cận mặt cười) + lip-sync trực tiếp theo audio.
- **Prompt trên Canvas:**
  ```text
  Multi-shot cinematic sequence with exact spoken dialogue {{res:5332e655-3c6e-4bef-93f0-340e74eb0a09}}, vertical 9:16, 35mm film grain, strictly no background music. 0-2.5s: Starting from {{node:node_adc59zjn6n}}, energetic handheld tracking shot as the protagonist jogs joyfully forward along the dusty ruined street hugging his compact 25cm burlap food pouch to his chest with a wide excited grin, speaking happily with accurate lip-sync. 2.5-5s: Hard cut to warm front close-up {{node:node_9669q9t1fb}}, the protagonist smiles warmly as he finishes speaking with accurate natural lip-sync matching {{res:5332e655-3c6e-4bef-93f0-340e74eb0a09}}. Natural footsteps and dry wind ambience, strictly no music.
  ```

---

### 3.4 `VID-05` — Bước vào bãi xe & cận mặt tức giận gọi Lisa (`5s`)
- **Node ID:** `node_65kn8t4yzk` · **Thời lượng:** `5s`
- **Ảnh tham chiếu:**
  - `SHOT-08` (`node_0x2yhwf1x4`): Dọc `9:16`, bước vào bãi xe nhìn thẳng về phía chiếc SUV rêu (chưa có ai đứng ngoài xe).
  - `SHOT-10` (`node_sd2e33a9gj`): Cận mặt tức giận/bàng hoàng siết cổ túi đồ ăn `25cm` gọi *"Lisa! What are you doing?!"* (thay `SHOT-09` cũ; nối thẳng sang `SHOT-10B` rơi túi ở đầu `VID-06` không bị jump-cut).
- **Audio tham chiếu:** `{{res:15e5a408-cd98-446c-8eb5-8e3261e713a6}}` (`≥ 2.30s`)
- **Lời thoại mapping:** *"Lisa! What are you doing?!"* (Câu 2b, Nam chính).
- **Kỹ thuật:** Multi-shot Timestamp 2 nhịp (`0–2.5s` bước vào bãi xe → `2.5–5s` cận mặt tức giận gọi Lisa với lip-sync).
- **Prompt trên Canvas:**
  ```text
  Multi-shot cinematic sequence with exact spoken dialogue {{res:15e5a408-cd98-446c-8eb5-8e3261e713a6}}, vertical 9:16, 35mm film grain, strictly no background music. 0-2.5s: Starting from {{node:node_0x2yhwf1x4}}, the protagonist walks across the dusty wasteland lot looking straight toward the parked moss-green SUV (SUV facing LEFT, nobody standing outside), slowing down as he hears strange sounds coming from inside the car. 2.5-5s: Hard cut to tight intense close-up {{node:node_sd2e33a9gj}}, his face tightens in shocked anger as he grips the top of his compact burlap food pouch and shouts toward the SUV with accurate natural lip-sync matching {{res:15e5a408-cd98-446c-8eb5-8e3261e713a6}}. Dry desert wind ambience and gravel footsteps, strictly no music.
  ```

---

### 3.5 `VID-06` — Túi đồ ăn rơi xuống đất & bốt Gordon bước xuống (`5s`)
- **Node ID:** `node_s7y61622xx` · **Thời lượng:** `5s` · **Thoại:** Không thoại
- **Ảnh tham chiếu:**
  - `SHOT-10B` (`node_xg5mgvtv3t`): Insert góc thấp sát đất, túi bố `25cm` rơi xuống cát bụi (đã duyệt 10/10).
  - `SHOT-11` (`node_g1375zwypx`): Insert góc thấp, cửa SUV mở và giày bốt lính Gordon bước xuống (đã duyệt 10/10).
  - *(Bỏ `SHOT-10` ở đầu để tránh jump-cut 2 mặt nam chính liên tiếp với cuối `VID-05`.)*
- **Kỹ thuật:** Multi-shot Timestamp 2 insert góc thấp (`0–2s` rơi túi → `2–5s` cửa xe mở & giày bốt đạp sỏi), nối Action Match Cut mượt từ cuối `VID-05` sang đầu `VID-07`.
- **Prompt trên Canvas:**
  ```text
  Multi-shot dramatic low-angle insert sequence, vertical 9:16, 35mm film grain, strictly no background music. 0-2s: Starting from {{node:node_xg5mgvtv3t}}, low ground-level insert as the compact burlap food pouch drops heavily from above onto the dusty dirt ground, kicking up a crisp puff of dust. 2-5s: Hard cut to low-angle insert {{node:node_g1375zwypx}}, the dusty moss-green SUV door (SUV facing LEFT) swings open and a heavy weathered combat boot steps firmly down onto the dry dirt and gravel. Dull pouch thud on dirt, metallic car door creak, crisp boot stomp on gravel, strictly no music.
  ```

---

### 3.6 `VID-07` — Gordon bước ra nói khiêu khích (`29–35s`, `6s`)
- **Node ID:** `node_xn48r8d70c` · **Thời lượng:** `6s`
- **Ảnh tham chiếu:** `SHOT-12` (`node_c35t4v887p`) — trung cận Gordon bước ra khỏi xe SUV hướng TRÁI (bỏ hoàn toàn cú cắt sang toàn cảnh `MASTER-LOT-3P` để giữ trọn cảm xúc đối đầu cận mặt như bản gốc).
- **Audio tham chiếu:** `{{res:28f989c3-868f-464e-82b8-f2a9d9801228}}` (`≥ 2.30s`)
- **Lời thoại mapping:** *"Couldn't you just listen quietly? What are you yelling for?"* (Câu 3–4, Gordon).
- **Kỹ thuật:** Continuous slow push-in `6s` (`0–3s` bước ra chỉnh cổ áo nhếch mép → `3–6s` đẩy cận vào biểu cảm khinh bỉ, lip-sync đủ cả 2 câu thoại).
- **Prompt trên Canvas:**
  ```text
  Continuous cinematic medium close-up starting from {{node:node_c35t4v887p}} with exact spoken dialogue {{res:28f989c3-868f-464e-82b8-f2a9d9801228}}, vertical 9:16, 35mm film grain, strictly no background music. 0-3s: Gordon steps smoothly away from the open moss-green SUV door (SUV facing LEFT behind him), calmly straightens his dusty olive military jacket collar with an arrogant smirk, looking directly toward the protagonist off-camera. 3-6s: Camera slowly pushes in tighter on Gordon's cold mocking expression as he finishes speaking with accurate natural lip-sync matching {{res:28f989c3-868f-464e-82b8-f2a9d9801228}}. Dry wasteland wind ambience and crisp dialogue, strictly no music.
  ```

---

## 4. Ghi chú dựng GĐ7 (Cut 2 Preview)

1. **Nhịp cắt đan xen (Cross-cutting) như bản gốc:**
   - `0.00–6.00s`: `VID-01` (Zombie Outbreak).
   - `6.00–10.50s`: `VID-02` phần `0–4.5s` (giày cao gót + tay áp kính) kèm nhạc **R&B Slow Jam** (`rnb_sensual_30s.wav`).
   - `10.50–15.50s`: `VID-04` (Nam chính hớn hở chạy về nói *"I found a lot of food this time. Enough for us."*).
   - `15.50–17.00s`: Chèn `VID-02` phần `4.5–6.0s` (cận mặt 2 người áp sát trong xe) + tùy chọn `1.0s` ảnh 2K `SHOT-04` slow-zoom để giữ cao trào R&B.
   - `17.00–22.00s`: `VID-05` (*"Lisa! What are you doing?!"*) — **ngắt nhạc R&B** ngay khi nam chính khựng lại.
   - `22.00–27.00s`: `VID-06` (sững sờ → rơi túi đất → bốt Gordon bước xuống).
   - `27.00–33.00s`: `VID-07` (Gordon khiêu khích → toàn cảnh 3 người `MASTER-LOT-3P`).
2. **Các node/shot cũ bỏ qua trong v2:** `VID-01B`, `VID-03`, `SHOT-05C`, `SHOT-13`, `SHOT-15`.
