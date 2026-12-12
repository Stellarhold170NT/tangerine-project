---
name: netshort
description: "Tải video tập phim FREE từ netshort.com (phim ngắn dọc) để học hỏi cá nhân: dùng chrome-devtools MCP để override navigator.webdriver, cho player chạy thật, bắt URL MP4 từ thẻ <video>, rồi curl về máy. Dùng khi user muốn tải/lưu episode NetShort, hoặc nhắc đến netshort.com, VePlayer, cfcdn.netshort.com."
---

# netshort — Tải video NetShort (mục đích học cá nhân)

> **Ranh giới:** chỉ tải tập FREE (không cần đăng nhập/mua chương) và chỉ dùng
> cho việc học cá nhân. KHÔNG re-upload, KHÔNG đưa vào sản phẩm. Không phá mã
> hoá API, không giả lập request API — URL video luôn lấy từ player đang chạy
> trong browser thật. Tập có biểu tượng khoá (locked) là tập trả phí: bỏ qua và
> báo user, không tìm cách mở.

## Cơ chế của NetShort (đã xác minh 2026-12-12)

1. Trang Next.js, video KHÔNG có trong HTML. Player là **VePlayer** (ByteDance,
   class `xgplayer`), nhận URL qua API nội bộ `/prod-web-api/...` có response
   **mã hoá** (header `encrypt-key`) — không đọc trực tiếp được.
2. Trang **chặn browser tự động**: kiểm tra `navigator.webdriver`. Khi phát
   hiện, app không gọi bất kỳ API nào và video không load (console in
   `You don't have permission to use DEVTOOL!【type = 6】`).
3. Sau khi player chạy, URL video là **MP4 trực tiếp** trên
   `cfcdn.netshort.com` với `auth_key` — **hết hạn sau ~5 ngày**.
4. Phụ đề: web player KHÔNG load file VTT/SRT riêng — thoại đốt sẵn vào hình.

## Yêu cầu

- MCP server `chrome-devtools` (chrome-devtools-mcp) đã kết nối — kiểm tra
  `opencode mcp list`. Config nằm trong `~/.config/opencode/opencode.json`,
  command: `cmd /c npx -y chrome-devtools-mcp@latest` (Windows cần `cmd /c`).
- **Google Chrome** đã cài (MCP này chỉ chính thức hỗ trợ Chrome, không phải
  Edge/Brave).
- `curl.exe` (có sẵn trên Windows 10/11).
- Tool gọi theo pattern: `list_pages` trước để lấy `pageId`, mọi tool sau đều
  truyền `pageId` đó.

## Quy trình 6 bước

### Bước 1 — Mở trang với initScript override webdriver

```js
// tool: chrome-devtools.list_pages → lấy pageId
// tool: chrome-devtools.navigate_page
{
  pageId: <từ list_pages>,
  type: "url",
  url: "<URL tập phim, ví dụ https://netshort.com/episode/ten-phim-<id>>",
  initScript: "Object.defineProperty(navigator,'webdriver',{get:()=>undefined});"
}
```

`initScript` chạy TRƯỚC mọi script của trang. Sau khi navigate, chờ ~5–8s
(bấm lại tool đọc network) cho app visitor-login + gọi API.

Kiểm tra đã qua cổng: `list_network_requests` phải thấy các POST
`/prod-web-api/...`. Nếu vẫn không có POST sau khi navigate lại đúng initScript
→ CẤM thử bypass khác; dừng và báo user (trang có thể đã đổi cơ chế chặn).

### Bước 2 — Kích hoạt player

Player thường tự play nhưng bị chặn autoplay-mute. Nếu chưa chạy:
- `take_snapshot({selector:"video"})` tìm nút play/unmute, hoặc
- dispatch chuột/pointer events lên `.xgplayer-unmute-bt` / vùng video bằng
  `evaluate_script`.

Xác nhận đang chạy: DOM có `div.xgplayer` với class `xgplayer-playing` và text
dạng `00:54 / 02:48`.

### Bước 3 — Lấy URL MP4 từ thẻ <video> có nguồn CDN

```js
// tool: chrome-devtools.evaluate_script
() => {
  const vids = [...document.querySelectorAll('video')];
  const v = vids.find(x => (x.currentSrc || '').includes('cfcdn')) || vids[1];
  return v ? { fullUrl: v.currentSrc, duration: v.duration, paused: v.paused } : null;
}
```

- Chọn thẻ có `currentSrc` chứa `cfcdn`; nếu không có, lấy thẻ thứ 2.
- URL hợp lệ có `cfcdn.netshort.com` + `auth_key=` + `mime_type=video_mp4`.
- Nếu không có thẻ nào thỏa (hoặc `currentSrc` rỗng) → quay lại bước 2.

### Bước 4 — Kiểm tra và tải về

```powershell
# kiểm tra (phải trả 200 + Content-Type: video/mp4; không cần Referer)
curl.exe -sI "<URL>"

# tải (mặc định lưu vào %USERPROFILE%\Downloads\netshort-learning)
$dir = "$env:USERPROFILE\Downloads\netshort-learning"
New-Item -ItemType Directory -Force $dir | Out-Null
curl.exe -s -o "$dir\<TenPhim>_Ep<N>.mp4" "<URL>"
```

### Bước 5 — Xác minh file

- Header phải bắt đầu bằng `ftypisom` (đọc 12 byte đầu).
- Kích thước hợp lý: 1 tập ~2–3 phút thường 10–20 MB (720×1280, ~716kbps).

### Bước 6 — Phụ đề (nếu cần)

Quét `list_network_requests` filter `vtt|srt|subtitle|texttrack` — nếu trống
(không có request nào) → không có phụ đề riêng, thoại nằm trong hình. Khi đó
transcript bằng Whisper local theo hướng dẫn chi tiết trong
`references/whisper-transcribe.md` — điểm mấu chốt: khóa `av==14.2.0`
(PyAV mới bỏ tham số mà faster-whisper cần), model `small`/`int8`/`cpu`,
2:48 audio chạy ~75s.

## Tải nhiều tập

Mỗi tập cần URL riêng: dùng nút "Later" (tập kế) trong player hoặc navigate
thẳng URL `.../episode/<slug>-<id>` của từng tập, lặp lại bước 1–4. Số tập
miễn phí xem trên trang (episode list); tập khoá xử lý theo Ranh giới.

## Sự cố thường gặp

| Triệu chứng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Console `DEVTOOL! type = 6` + không có POST nào tới `/prod-web-api` | `initScript` chưa ăn | Navigate lại với initScript (bước 1) |
| `video.currentSrc` rỗng | Player chưa play | Bước 2: click unmute/play |
| `curl` trả 403 | `auth_key` hết hạn | Lấy URL mới từ player (bước 3) |
| Console `Missing required APP common headers` từ API tìm kiếm | Bình thường, chỉ ảnh hưởng hot-search | Bỏ qua |
| Snapshot báo `Unable to play media` | A11y tree stale | Dùng `evaluate_script` đọc DOM trực tiếp |
