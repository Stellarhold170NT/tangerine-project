# Hồ sơ Casting Giọng GĐ5 — Zombie Angel Ep01 (Chuẩn Chương 12 §12.3)

> **Mục tiêu:** Khóa 4 giọng tiếng Anh phân biệt rõ ràng cho 4 vai (Nam chính, Lisa, Gordon, Hệ thống), lưu `voice_id` vào sổ cái bảng `Character` và tối ưu chi phí bằng chiến lược **gom block theo nhân vật** (`~32–75 credits` thay vì `200–320 credits` nếu tách 40 node lẻ).
> **Cổng 3 (Pháp lý):** Chỉ dùng giọng thư viện công khai của Dreamina (`elevenlabs_v4` / `seedtts3`), tuyệt đối không clone giọng người thật thiếu văn bản đồng thuận.

---

## 1. Danh sách ứng viên `voice_id` đã lọc từ `dreamina-canvas voice list` (0 credit)

| Vai nhân vật | Yêu cầu chất giọng | Ứng viên `elevenlabs_v4` (Ưu tiên chất lượng) | Ứng viên `seedtts3` (Tiết kiệm nhất: 8 cr/block) |
|---|---|---|---|
| **Nam chính** (`char-01-main`) | Nam 30s trầm khàn, giàu cảm xúc (vừa ấm áp, vừa gầm gừ báo thù) | `21489937920344` (**Titan**) · `21489937920329` (**Clyde**) · `21489937920324` (**Bateman**) | `19210298891284` (**Good Guy**) |
| **Lisa** (`char-02-lisa`) | Nữ 20s sắc sảo, đanh đá, kiêu ngạo, dễ hét hoảng loạn | `21489937920341` (**Siren**) · `21489937920308` (**Miranda**) · `21489937920300` (**Natasha**) | `19210298891281` (**Queen**) · `19210298891277` (**Valley Girl**) |
| **Gordon** (`char-03-gordon`) | Nam 20s kiểu công tử lạnh lùng, khinh khỉnh, tách biệt hẳn Nam chính | `21489937920330` (**Archie**) · `21489937920327` (**James**) · `21489937920321` (**Desmond**) | `19210298891283` (**Fussy male**) |
| **Hệ thống** (`SYSTEM`) | Giọng trung tính, lạnh, đều nhịp kiểu AI HUD (thêm EQ nhẹ ở hậu kỳ GĐ7) | `21489937920307` (**Ivy**) · `21489937920299` (**Megan**) | `19210298891278` (**Chill Girl**) |

---

## 2. Bộ 3 đoạn thử Casting chuẩn Chương 12 §12.3

Chấm 4 tiêu chí (**Tự nhiên · Khớp nhân vật · Ổn định 3 vùng cảm xúc · Phân biệt khi đối thoại**):

- **Nam chính:**
  1. *Thoại thường:* `"I found a lot of food this time. Enough for us."`
  2. *Cao trào phẫn nộ:* `"Gordon, Lisa, you sick pieces of shit. You're dead. Both of you."`
  3. *Câu ngắn sững sờ:* `"Am I even still me? Wait, a zombie?"`
- **Lisa:**
  1. *Thoại thường/trơ trẽn:* `"Seriously? Right at the climax. You're such a buzz kill."`
  2. *Cao trào hoảng loạn:* `"Damn, the gunshot drew the zombies!"`
  3. *Câu ngắn khinh bỉ:* `"Because you're a nobody. A useless nobody."`
- **Gordon:**
  1. *Thoại thường lạnh lùng:* `"Couldn't you just listen quietly? What are you yelling for?"`
  2. *Cao trào đe dọa:* `"So what if you used to be special forces? One bullet, and you're done."`
- **Hệ thống:**
  1. *Chuẩn máy:* `"Host detected. System activated. The healing engine system is activated."`

---

## 3. Bốn Block thoại gom sẵn cho GĐ5 (Tiết kiệm gấp 4–8 lần credit)

> *Khi đã chốt 4 `voice_id` ở mục 1–2, chỉ cần chạy đúng **4–5 node audio gom** bên dưới (ngăn cách bằng `...` để dễ tách câu bằng `ffmpeg`/CapCut) thay vì 40 node lẻ:*

- **Block 1 — Nam chính (đã chốt `Bateman` `21489937920324`, bổ sung đủ 22 câu):**
  - *1A (Người thường):* `I found a lot of food this time. ... Enough for us. ... Lisa! What are you doing?! ... Lisa, why? ... I risked my life finding food for you. ... Why would you do this to me? ... No! I'll kill you two bastards!`
  - *1B (Zombie):* `I actually came back! ... Gordon, Lisa, you sick pieces of shit. ... You're dead. ... Both of you. ... Who am I now? ... Am I even still me? ... Wait, a zombie? ... I came back as a zombie? ... How am I supposed to get revenge like this? ... Great. ... A system with this. ... I can become a zombie king. ... Are you joking? ... You actually want a zombie like me to become a healing angel?`
- **Block 2 — Lisa (đã chốt `Siren` `21489937920341`, 10 câu):**
  - `Seriously? ... Right at the climax. ... You're such a buzz kill. ... Because you're a nobody. ... A useless nobody. ... And Gordon is the son of the South District Survivor Camp Chief? ... Look at me, I'm this beautiful. ... You really think I'm going to rot out here with you? ... Damn, the gunshot drew the zombies!`
- **Block 3 — Gordon (đã chốt `Archie` `21489937920330`, bổ sung đủ 5 câu):**
  - `Couldn't you just listen quietly? ... What are you yelling for? ... So what if you used to be special forces? ... One bullet, and you're done. ... Get in the car!`
- **Block 4 — Giọng Hệ thống (đã chốt `Ivy` `21489937920307`, 6 câu):**
  - `Host detected. ... System activated. ... The healing engine system is activated. ... Successfully heal the injured to earn healing points and exchange them for rewards. ... Host, please proceed as soon as possible.`
