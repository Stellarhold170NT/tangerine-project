# Bộ Prompt Ảnh Mốc GĐ3a — Zombie Angel Ep01 (Remake Nhánh A)

> **Công cụ đích:** Dreamina (Image Generation / Reference-to-Image)
> **Phạm vi:** 6 nhân vật (`CHAR-01A/B/C`, `CHAR-02`, `CHAR-03`, `CHAR-04`), 4 bối cảnh (`LOC-01..04`), 3 phương tiện & đạo cụ (`PROP-01..03`).
> **Nguyên tắc:** Giữ nguyên tạo hình phương Tây bám sát Asset List trong `ep01.md`. Toàn bộ prompt sinh ảnh viết bằng **tiếng Anh** theo quy chuẩn `viet-prompt`; ghi chú thao tác bằng tiếng Việt.

---

## 1. Style Lock & Quy tắc dùng chung cho Dreamina

Áp dụng thống nhất cho toàn bộ 13 tài sản ảnh mốc để bảo đảm khi ghép vào 80 khung đầu (First Frame) không bị lệch chất phim:

- **Phong cách (Style Lock):** Photorealistic cinematic live-action film still, 35mm anamorphic film grain, raw gritty post-apocalyptic realism, sharp focus, natural skin texture.
- **Khung hình & độ phân giải:** Khung dọc **`9:16`** (khuyến nghị xuất 2K hoặc tối thiểu cạnh ngắn `≥ 1024px`).
- **Khóa sáng & độ bão hòa (theo đo đạc gốc Ep01):**
  - Độ sáng trung bình tối, u ám: **`luma ~77 / 255`** (tránh ảnh sáng rực hoặc cháy sáng).
  - Khử bão hòa mạnh: **`sat ~0.33`** (màu đục, bụi, cảm giác hậu tận thế).
- **Bảng màu chủ đạo `[PALETTE]` (tông nâu–xám–đen):**
  - `#DBD2CD` (muted dust ash — tro bụi sáng)
  - `#8D7466` (weathered taupe brown — nâu đất bạc)
  - `#57483F` (dried earth brown — nâu sẫm khô)
  - `#2C2522` (charcoal umber — nâu than)
  - `#120F10` (deep soot shadow — đen khói)
  - `#010101` (pitch black — đen tuyền)
  - *(Lưu ý: Màu xanh neon `#00FF00` chỉ dùng cho lớp UI hậu kỳ GĐ7, **tuyệt đối không** đưa vào bảng màu sinh ảnh GĐ3).*
- **Quy tắc sạch khung hình:** Không chữ (`no text`), không logo, không watermark hiển thị, không khung giao diện UI. Không tẩy watermark ẩn (SynthID / C2PA) khỏi ảnh xuất ra.
- **Kỷ luật tham chiếu trên Dreamina:**
  - Khi sinh biến thể từ ảnh gốc (`CHAR-01B`, `CHAR-01C`), nạp ảnh đã chốt vào ô **Reference Image**, giữ cường độ biến đổi ở mức vừa phải (`denoise < 0.6` hoặc bật chế độ giữ khuôn mặt / Character Reference).
  - Ghi lại **Seed** và ảnh đã chọn để tái lập khi cần. Nếu lỗi quá **3 vòng** sửa, dừng và sinh lại từ đầu thay vì vá chồng nhiều lớp.

---

## 2. Thứ tự sinh khuyến nghị

Thực hiện đúng trình tự 5 bước dưới đây để khóa nhất quán khuôn mặt và màu sắc xuyên suốt 80 shot:

1. **Bước 1 — Khóa Anchor trung tâm (`CHAR-01A`):** Sinh và duyệt xong sheet 3 góc của **Nam chính người thường** trên nền xám trung tính. Đây là gốc khuôn mặt cho toàn bộ tập phim.
2. **Bước 2 — Sinh 2 biến thể từ `CHAR-01A` (`CHAR-01B` → `CHAR-01C`):**
   - Nạp ảnh chân dung đã chốt của `CHAR-01A` làm **Reference Image** để sinh `CHAR-01B` (bị bắn gục có vết máu trước ngực áo giáp).
   - Tiếp tục nạp chính ảnh `CHAR-01A` gốc (không dùng `CHAR-01B`) làm **Reference Image** để sinh `CHAR-01C` (biến thành Zombie nhưng giữ nguyên cấu trúc xương mặt, chân tóc, quai hàm, tai của `CHAR-01A`).
3. **Bước 3 — Sinh các nhân vật còn lại (`CHAR-02` → `CHAR-03` → `CHAR-04`):**
   - Sinh độc lập `CHAR-02` (Lisa) và `CHAR-03` (Gordon) dạng sheet 3 góc nền xám.
   - Sinh `CHAR-04` (Bầy Zombie nền), có thể đính kèm `CHAR-01C` làm tham chiếu màu da tái xám và gân xanh đen để đồng bộ sắc độ.
4. **Bước 4 — Sinh 4 Location Plates không người (`LOC-01` → `LOC-02` → `LOC-03` → `LOC-04`):** Khóa ánh sáng `[KEY LIGHT]` và bảng màu nâu–xám–đen trước khi đặt nhân vật vào bối cảnh.
5. **Bước 5 — Sinh 3 Đạo cụ & Phương tiện (`PROP-01` → `PROP-02` → `PROP-03`):** Khóa chi tiết chiếc SUV rêu, bao tải bố và súng ngắn để dùng làm ảnh phụ trợ (reference) khi tạo 80 khung đầu.

---

## 3. Bộ Prompt chi tiết theo từng mã Asset

### A. Nhân vật (`CHAR-01A` – `CHAR-04`)

> **Mẹo dùng lại cho GĐ6:** Đoạn mô tả nhân vật trong phần `Character:` của `CHAR-01A`, `CHAR-02`, `CHAR-03` đã được chuẩn hóa gọn trong **50–80 từ** để bạn có thể copy nguyên văn làm `[MÔ TẢ NHÂN VẬT]` khi chạy I2V ở GĐ6.

---

#### `CHAR-01A` — Nam chính (Người thường / Cựu đặc nhiệm — Anchor gốc)

- **Góc máy / Bố cục:** Character sheet 3 khung cạnh nhau trên nền xám trung tính (trái: cận mặt chính diện; giữa: toàn thân chính diện không cắt đầu; phải: nhìn từ sau lưng).
- **Reference Image:** Không (sinh đầu tiên để làm Anchor).
- **Prompt tiếng Anh (Dreamina):**
```text
Character sheet, three frames side by side on a neutral mid-gray studio background, same person: left frame close-up front portrait; middle frame full-body front view standing straight, head NOT cropped; right frame full-body back view. Character: A muscular Western man in his early 30s, former special forces build, rugged square jawline, short slightly tousled black hair, light stubble, intense dark eyes, wearing a fitted black t-shirt under a matte black tactical vest, black tactical gloves, dark charcoal cargo pants with a black thigh holster, and heavy black combat boots. Hair, face, outfit, and tactical gear identical across all three frames. Photorealistic cinematic live-action photograph, desaturated post-apocalyptic color grading, muted dust ash and charcoal umber tones, even soft studio lighting, sharp focus, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `cartoon, anime, 3d render, CGI, glossy skin, overly bright, saturated colors, cropped head, extra fingers, deformed hands, text, watermark, logo, UI`

---

#### `CHAR-01B` — Nam chính (Trạng thái 2: Bị bắn gục)

- **Góc máy / Bố cục:** Trung cảnh góc cao chéo (high-angle medium shot) nhìn xuống nhân vật nằm gục trên nền đất cát, lộ rõ khuôn mặt và vết bắn trước ngực áo giáp để làm mốc cho Beat 3 (Shot 36–58).
- **Reference Image:** **Bắt buộc nạp `CHAR-01A`** (khóa khuôn mặt & trang phục chiến thuật đen).
- **Prompt tiếng Anh (Dreamina):**
```text
Using CHAR-01A as strict facial and outfit reference; keep the exact face structure, short tousled black hair, square jawline, ears, black tactical vest, black t-shirt, dark charcoal cargo pants, AND the matte black tactical gloves on BOTH hands identical to CHAR-01A. Both hands MUST wear black tactical gloves (never bare hands). Only change the pose, expression, and add gunshot wound damage: the muscular Western man lies collapsed on dry dusty dirt and gravel ground, grimacing in pain with furrowed brows and half-open mouth, his right black-gloved hand clutching near a dark crimson gunshot wound with wet dark blood soaking the front center of his matte black tactical vest, his left black-gloved hand propped on the dusty dirt. Overcast late afternoon dusty light from upper left, dim moody atmosphere, low brightness, desaturated post-apocalyptic palette of dried earth brown, weathered taupe brown, charcoal umber, and deep soot shadow. Photorealistic cinematic live-action film still, 35mm grain, sharp detail, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `different person, changed face, clean vest, bright red cartoon blood, sunny bright lighting, saturated colors, extra limbs, deformed hands, text, watermark, UI`

---

#### `CHAR-01C` — Nam chính (Trạng thái 3: Biến thành Zombie)

- **Góc máy / Bố cục:** Character sheet 2 khung trên nền xám tối trung tính (trên: cận mặt chính diện nhìn rõ cấu trúc mặt + hốc mắt + gân cổ; dưới: bán thân đến thắt lưng nhìn rõ tay nổi gân và áo ba lỗ đen rách bẩn) — hoặc 3 khung ngang nếu khung đủ rõ mặt.
- **Reference Image:** **Bắt buộc nạp `CHAR-01A` gốc** (tuyệt đối không sinh chay không có ref để tránh thành người khác).
- **Prompt tiếng Anh (Dreamina):**
```text
Character reference sheet on a neutral dark-gray studio background, two vertical panels of the same person: top panel close-up front portrait; bottom panel medium shot from waist up showing arms and hands. Using CHAR-01A as strict facial structure reference; keep the exact bone structure, nose, square jawline, hairline, ears, and short tousled black hair identical to CHAR-01A so he is immediately recognizable as the same man. Only transform skin and clothing: pale ashen-gray necrotic skin, dark blue-black veins protruding visibly along his neck, forearms, and hands, deep bruised sunken eye sockets, pale weathered lips, wearing a torn dirty black ribbed tank top and dark worn black pants. Even dim cinematic studio lighting, low brightness, desaturated palette of muted dust ash, charcoal umber, and deep soot shadow. Photorealistic cinematic live-action makeup effect, sharp skin texture, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `different face, unrecognizable monster, skull face, missing nose, cartoon zombie, green skin, neon glow, bright lighting, deformed fingers, text, watermark, UI`

---

#### `CHAR-02` — Lisa (Bạn gái phản bội — 1 tạo hình xuyên suốt)

- **Góc máy / Bố cục:** Character sheet 3 khung cạnh nhau trên nền xám trung tính (cận mặt chính diện, toàn thân chính diện không cắt đầu, nhìn từ sau lưng).
- **Reference Image:** Không (sinh độc lập).
- **Prompt tiếng Anh (Dreamina):**
```text
Character sheet, three frames side by side on a neutral mid-gray studio background, same person: left frame close-up front portrait; middle frame full-body front view standing confidently, head NOT cropped; right frame full-body back view. Character: A Western woman in her mid-20s with long wavy blonde hair, sharp winged eyeliner and bold makeup, large silver hoop earrings, manicured dark red fingernails, wearing a fitted dusty pink leopard-print crop top, a short muted pink faux-leather mini skirt, and pointed dusty pink high heels. Hair, face, jewelry, and outfit identical across all three frames. Photorealistic cinematic live-action photograph, slightly desaturated gritty post-apocalyptic film tone so the pink looks muted and grounded, even soft studio lighting, sharp focus, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `neon pink, overly saturated, anime, 3d render, plastic doll skin, cropped head, extra fingers, mismatched shoes, text, watermark, logo, UI`

---

#### `CHAR-03` — Gordon (Phản diện — Con trai thủ lĩnh Trại Khu Nam)

- **Góc máy / Bố cục:** Character sheet 3 khung cạnh nhau trên nền xám trung tính (cận mặt chính diện, toàn thân chính diện không cắt đầu, nhìn từ sau lưng).
- **Reference Image:** Không (sinh độc lập).
- **Prompt tiếng Anh (Dreamina):**
```text
Character sheet, three frames side by side on a neutral mid-gray studio background, same person: left frame close-up front portrait; middle frame full-body front view standing with a cold arrogant posture, head NOT cropped; right frame full-body back view. Character: A young Western man in his late 20s with a lean aristocratic build, cold aloof expression, neatly styled short brown hair, clean-shaven sharp face, wearing an open weathered olive-brown military field jacket layered over a plain black t-shirt, black tactical cargo pants, a black leather belt with metal buckle, and black tactical lace-up boots. Hair, face, and outfit identical across all three frames. Photorealistic cinematic live-action photograph, desaturated post-apocalyptic grading in weathered taupe brown, dried earth brown, and charcoal umber tones, even soft studio lighting, sharp focus, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `cartoon, 3d render, smiling warmly, bulky bodybuilder, bright vibrant green jacket, cropped head, deformed hands, text, watermark, logo, UI`

---

#### `CHAR-04` — Bầy Zombie nền (Sheet quần chúng đồng bộ)

- **Góc máy / Bố cục:** 1 khung toàn cảnh ngang tầm mắt (medium-wide group reference sheet) trên nền xám bụi trung tính, gồm 5–6 zombie ở các tư thế khom lưng và lao chạy về một hướng để khóa tông trang phục và màu da cho Beat 1 & Beat 3.
- **Reference Image:** Khuyến nghị nạp **`CHAR-01C`** ở trọng số thấp (chỉ lấy tông màu da tái xám và gân tối, không lấy gương mặt nam chính).
- **Prompt tiếng Anh (Dreamina):**
```text
Crowd character reference sheet on a neutral dusty gray background: a group of six Western background zombies of mixed ages and builds in hunched stalking and frantic running poses moving toward frame left. All have matching pale ashen-gray weathered skin with dark blue-black veins and hollowed dark eyes consistent with the zombie color tone, dressed in tattered mud-stained everyday clothes in muted charcoal, dried earth brown, weathered taupe, and soot black. Photorealistic cinematic live-action practical makeup, desaturated gritty post-apocalyptic aesthetic, dim overcast lighting, sharp fabric and skin detail, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `bright blood splatter, neon colors, identical cloned faces, skeleton monsters, CGI look, sunny lighting, text, watermark, UI`

---

### B. Bối cảnh — Location Plates không người (`LOC-01` – `LOC-04`)

> **Quy tắc bắt buộc:** Mọi Location Plate đều **không có người (`no people`)**, khóa sẵn hướng sáng `[KEY LIGHT]` và bảng màu `[PALETTE]` để làm nền thống nhất cho 80 shot.

---

#### `LOC-01` — Phố đổ nát tận thế (Beat 1: Shot 1–5 & đầu Beat 2)

- **Góc máy / Bố cục:** Toàn cảnh góc rộng tầm mắt (wide establishing shot) nhìn dọc đại lộ đổ nát có chiều sâu hút vào giữa khung.
- **Reference Image:** Không.
- **`[KEY LIGHT]`:** Diffuse overcast hazy daylight from upper back-left through thick dust clouds.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic still: a devastated post-apocalyptic Western city street, collapsed concrete buildings with exposed twisted steel rebar lining both sides, cracked asphalt road buried in concrete rubble, dust, and abandoned burned debris, thick gray smog and drifting ash haze obscuring the distant skyline. Diffuse overcast hazy daylight slanting weakly from upper back-left through heavy dust clouds, dim low-key exposure. Dominant palette: muted dust ash, weathered taupe brown, dried earth brown, charcoal umber, and deep soot shadow. No people, no cars moving, raw 35mm live-action film grain, sharp foreground rubble detail, vertical 9:16, no text, no signs with readable letters, no watermark.
```
- **Negative prompt gợi ý:** `people, zombies, bright blue sky, sunny daylight, green lush trees, saturated colors, readable street signs, text, CGI matte painting, watermark, UI`

---

#### `LOC-02` — Bãi đất ven đường đua bỏ hoang (Beat 2 & Beat 3: Shot 6–58)

- **Góc máy / Bố cục:** Toàn cảnh rộng (wide establishing shot) thấy rõ khoảng đất cát phẳng ở tiền cảnh bên phải, đường chạy piste đỏ bạc màu chạy chéo bên trái, và đường chân trời nhà cao tầng đổ nát phía xa.
- **Reference Image:** Không.
- **`[KEY LIGHT]`:** Dim hazy late-afternoon sunlight slanting from the left of frame through dusty overcast sky.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic still: an abandoned open dirt and gravel lot beside a faded weathered red-brown running track overgrown with sparse dry dead weeds, rusty broken chain-link fence segments along the edge, and ruined high-rise concrete buildings silhouetted in the hazy distance. Dim hazy late-afternoon sunlight slanting from the left of frame through thick overcast dust, low brightness and muted shadows. Dominant palette: weathered taupe brown, dried earth brown, muted dust ash, charcoal umber, and deep soot shadow. Empty open ground in foreground ready for staging, no people, no vehicles, raw photorealistic 35mm live-action film look, sharp detail, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `people, cars, SUV, vibrant red track, green grass, bright blue sky, lens flare, overly bright, saturated colors, text, watermark, UI`

---

#### `LOC-03` — Cổng Trại Sống Sót Khu Nam (Beat 2: Shot 24–26)

- **Góc máy / Bố cục:** Góc máy thấp ngước nhẹ (low-angle wide shot) để tạo cảm giác uy quyền, thế lực lớn của Trại Khu Nam.
- **Reference Image:** Không.
- **`[KEY LIGHT]`:** Heavy backlit overcast gray sky from directly behind the steel gate, casting long dark silhouettes forward.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic still: a towering fortified post-apocalyptic survivor camp entrance gate built from heavily rusted corrugated steel plates, reinforced concrete barriers, and barbed wire coils. Centered above the main steel gate is a weathered metallic shield emblem without text, and a tattered plain black flag whipping hard in the wind on a steel pole to the upper right. Strong dim backlighting from a brooding overcast gray sky directly behind the gate, dramatic dark silhouettes, low-key exposure. Dominant palette: charcoal umber, deep soot shadow, weathered taupe brown, muted dust ash, and pitch black. No people, no text or letters on the emblem or flag, photorealistic 35mm live-action film still, sharp metallic rust texture, vertical 9:16, no watermark.
```
- **Negative prompt gợi ý:** `people, soldiers, readable text, letters, numbers, colorful flags, bright sunny sky, clean shiny metal, CGI, watermark, UI`

---

#### `LOC-04` — Đồn cảnh sát bỏ hoang / Abandoned Police Station (Beat 4–7: Shot 59–80)

- **Góc máy / Bố cục:** Trung cảnh rộng nội thất (interior wide-medium shot) lấy góc phòng làm việc bỏ hoang có sàn bê tông trống ở tiền cảnh để đặt nhân vật tỉnh dậy.
- **Reference Image:** Không.
- **`[KEY LIGHT]`:** Weak cold-gray dusty daylight slanting down from a high grimy barred window on the upper right, leaving deep shadows in the room corners.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic still: interior of an abandoned decaying Western police station office, cracked dusty concrete floor scattered with torn blank papers and debris, dented dull gray metal filing cabinets along the left wall, a peeling weathered wooden door slightly ajar in the back center, dark concrete walls with water stains and grime. Weak dusty overcast daylight slanting dimly through a high dirty barred window on the upper right, deep shadows filling the corners, very low-key moody exposure. Dominant palette: deep soot shadow, charcoal umber, muted dust ash, dried earth brown, and pitch black. Empty room, no people, no green glow, no readable text on walls or doors, raw 35mm live-action film texture, sharp detail, vertical 9:16, no watermark.
```
- **Negative prompt gợi ý:** `people, zombies, green neon light, hologram, UI text, readable police sign, bright fluorescent lamps, clean office, saturated colors, watermark`

---

### C. Phương tiện & Đạo cụ (`PROP-01` – `PROP-03`)

---

#### `PROP-01` — Xe SUV địa hình quân sự màu rêu bụi (Beat 2–3)

- **Góc máy / Bố cục:** Góc 3/4 phía trước bên trái (front three-quarter view) trên nền đất bụi tối giản, hiển thị trọn thân xe, giá nóc, lốp dự phòng, 3 đèn LED bar và ống thở (snorkel).
- **Reference Image:** Không (có thể dùng `LOC-02` làm tham chiếu ánh sáng khi ghép vào khung đầu).
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic vehicle reference shot: a rugged boxy military-style off-road SUV painted in matte dusty olive-drab brown, front three-quarter angle parked on flat dark dusty dirt against a plain overcast hazy gray background. Equipped with a heavy black steel roof rack loaded with strapped dark supply crates, a rear-mounted spare off-road tire, three rectangular black LED light bars mounted along the front roof edge (turned off), a matte black raised air intake snorkel along the right A-pillar, mud-caked chunky all-terrain tires, and scratched dusty bodywork. Dim overcast late-afternoon light from upper left, desaturated post-apocalyptic palette of weathered taupe brown, dried earth brown, charcoal umber, and deep soot shadow. No people, no license plate text, sharp mechanical detail, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `people, driver, shiny clean paint, bright green, glowing headlights, readable license plate, logo, text, futuristic sci-fi vehicle, watermark, UI`

---

#### `PROP-02` — Bao tải bố đựng đồ ăn (Đầu Beat 2: Shot 6–11)

- **Góc máy / Bố cục:** Cận cảnh vật thể (hero prop still) góc ngang tầm mắt trên nền xám bụi trung tính, dáng bao đầy căng nặng có thể ôm gọn bằng hai tay.
- **Reference Image:** Không.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic prop reference shot: a heavy, bulging weathered earth-brown woven burlap sack stuffed full of scavenged canned food and supplies, tied tightly at the top with rough hemp rope, sized to be carried in two arms. Coarse dusty jute fabric texture with subtle dirt smudges and creases, resting upright on a neutral dark-gray concrete surface. Even dim overcast lighting from the left, low brightness, desaturated palette of dried earth brown, weathered taupe brown, and charcoal umber. No people, no printed logos or text on the sack, sharp fabric weave detail, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `people, hands, printed brand logo, text on bag, clean brand-new sack, bright studio lighting, saturated orange, CGI, watermark, UI`

---

#### `PROP-03` — Súng ngắn của Gordon (Beat 3: Shot 36–43)

- **Góc máy / Bố cục:** Cận cảnh góc nghiêng bên (side three-quarter profile) đặt trên nền xám tối trung tính để khóa kiểu dáng súng ngắn tối màu cho các shot rút súng và bắn.
- **Reference Image:** Không.
- **Prompt tiếng Anh (Dreamina):**
```text
Photorealistic cinematic prop reference shot: a compact matte dark gunmetal semi-automatic tactical pistol with worn black polymer grip and subtle metallic edge scratches from field use, resting flat in side profile on a neutral dark charcoal surface. Dim moody overhead soft lighting from upper left, low brightness, desaturated palette of charcoal umber, deep soot shadow, muted dust ash, and pitch black. No hands, no muzzle flash, no smoke, no engraved readable serial text or brand logos, sharp realistic metal texture, vertical 9:16, no text, no watermark.
```
- **Negative prompt gợi ý:** `hands, people, muzzle flash, fire, smoke, bullets flying, futuristic sci-fi gun, bright chrome silver, readable text, logo, watermark, UI`

---

> **Nhắc lại quan trọng về `GFX-01` (Bảng UI Hệ thống & Nhãn địa điểm):**
> - **KHÔNG sinh `GFX-01` bằng Dreamina / AI Image ở GĐ3.**
> - Toàn bộ bảng hologram **Healing Engine System** màu xanh neon `#00FF00` (Shot 71–80) và nhãn địa điểm **Abandoned Police Station** (Shot 59) sẽ được dựng bằng lớp đồ họa sắc nét ở hậu kỳ **GĐ7** để tránh lỗi chính tả và nhòe chữ.
> - Khi sang bước tạo ảnh khung đầu cho Shot 71–80, chỉ cần mô tả **ánh hắt xanh lục rất nhẹ lên mặt `CHAR-01C`** khi nhìn vào khoảng không, tuyệt đối không bắt AI vẽ khung chữ.

---

## 4. Checklist tự duyệt ảnh mốc (GĐ3b)

Trước khi chuyển sang bước tạo 80 ảnh khung đầu (First Frame), kiểm tra đủ **6 điểm** sau trên từng ảnh ở mức phóng 100%:

- [ ] **1. Khóa khuôn mặt chuỗi `CHAR-01A → 01B → 01C`:** Đặt 3 ảnh cạnh nhau và soi 3 vùng rủi ro (**chân tóc, quai hàm, tai**). `CHAR-01C` phải nhìn ra ngay là cùng một người với `CHAR-01A` dù da tái xám và nổi gân.
- [ ] **2. Giải phẫu & chi tiết neo nhân vật:** Bàn tay đủ 5 ngón, không biến dạng răng/đồng tử; trang phục khớp tuyệt đối Asset List (đặc biệt **Lisa**: croptop da báo hồng + váy da hồng + khuyên vòng bạc + móng đỏ; **Gordon**: military jacket rêu nâu + cargo đen).
- [ ] **3. Sạch khung bối cảnh & đạo cụ:** Cả 4 Location Plate (`LOC-01..04`) tuyệt đối **không có người**; `PROP-01` đủ 4 chi tiết neo (giá nóc thùng đồ, lốp dự phòng, 3 đèn LED bar, ống thở); `PROP-03` không bị dính chớp súng.
- [ ] **4. Khóa sáng & bảng màu tận thế:** Toàn bộ 13 ảnh có độ sáng tối đều (`luma ~77/255`), khử bão hòa (`sat ~0.33`), nằm trong dải nâu–xám–đen (`#DBD2CD #8D7466 #57483F #2C2522 #120F10 #010101`), không bị ảnh nào quá sáng hoặc rực màu.
- [ ] **5. Chuẩn kỹ thuật khung dọc:** Đúng tỷ lệ **`9:16`**, cạnh ngắn `≥ 1024px`, sắc nét, không có chữ lỗi, không có UI xanh `#00FF00` bị AI tự vẽ vào ảnh, không watermark hiển thị.
- [ ] **6. Bảo toàn tính toàn vẹn file:** Không tẩy dấu nước ẩn (SynthID / C2PA); chỉ dùng ảnh đã đạt 5 mục trên làm Reference Image cho lô 80 ảnh khung đầu tiếp theo.
