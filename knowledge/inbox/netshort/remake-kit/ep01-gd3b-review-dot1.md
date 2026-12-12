# Biên bản nghiệm thu ảnh mốc GĐ3b — Đợt 1 (Zombie Angel Ep01)

> **Dự án:** `zombie-learning` (`tangerine-project`)
> **Ngày nghiệm thu:** `2026-12-12`
> **Canvas Dreamina:** https://dreamina.capcut.com/ai-tool/ai-canvas/bd40f03e-74af-4b35-865a-66013aae2cb2 (`bd40f03e-74af-4b35-865a-66013aae2cb2`)
> **Model & cấu hình đã kiểm chứng:** `seedream_5.5` (`9:16`, `2K` = `1440×2560`, `1 image`, `Unlimited` — **`0 credit`**, khớp `dl-zombie-learning-img-seedream55`)
> **Trạng thái cổng duyệt (Chương 10–11, Lớp 7):** `locked` (nghiệm thu kỹ thuật xong — chờ người thật `vai-local` duyệt `approved`)

---

## 1. Tổng kết nghiệm thu

- **Tỷ lệ đạt kỹ thuật:** **13/13** ảnh đạt `1440×2560` (`9:16`), `0 credit`, sạch chữ rác, không có UI xanh `#00FF00` lạc vào ảnh.
- **Đánh giá chất lượng theo Checklist 5 nhóm (Chương 10–11):**
  - **12/13 ĐẠT / ĐẠT XUẤT SẮC**
  - **1/13 ĐẠT CÓ LỖI NHỎ (MINOR):** `CHAR-01B` bị thiếu găng tay chiến thuật đen so với `CHAR-01A`.
- **Ghi chú chung toàn lô:** Cả 13 ảnh đều có icon `[AI]` nhỏ ở góc trên trái (mặc định xuất ảnh của Dreamina) — không ảnh hưởng khi dùng làm ảnh mốc reference; khi xuất phim ở GĐ7 không tẩy dấu nước ẩn C2PA/SynthID.

---

## 2. Bảng nhận xét chi tiết từng ảnh mốc (13/13)

| Mã Asset | Node ID | Resource ID | Kích thước | Luma / Sat | Đánh giá | Nhận xét chi tiết (Checklist 5 nhóm) |
|---|---|---|---:|---:|---|---|
| `CHAR-01A` | `node_3cpmajbqwq` | `fbf2ba6d-126b-4c5f-8460-850690c86cfa` | `1440×2560` | `77.1` / `0.066` | **ĐẠT** | 3 góc (cận mặt, toàn thân trước không cắt đầu, sau lưng) khớp tuyệt đối; nền xám trung tính chuẩn; đủ áo giáp đen, găng đen, bao súng đùi phải, bốt đen. Đạt làm Anchor gốc `@v1.0`. |
| `CHAR-01B` | `node_f2dxe1cj0z` | `d4a69ee4-56e4-4aa8-b723-8a73ff3b4399` | `1440×2560` | `82.9` / `0.202` | **ĐẠT (MINOR)** | Khóa mặt, tóc, áo giáp và quần cargo trùng khớp 100% với `CHAR-01A`; vết bắn máu ngực & nền đất cát rất thật. **Lỗi MINOR:** hai tay đang để **tay trần (mất găng tay chiến thuật đen)** so với `CHAR-01A`. Có thể giữ nếu chấp nhận hoặc sinh lại 1 lượt (`0 credit`) thêm găng đen. |
| `CHAR-01C` | `node_5rv5pabja1` | `23788e68-bbb9-416b-b104-3db303987efb` | `1440×2560` | `46.1` / `0.076` | **ĐẠT XUẤT SẮC** | Khóa mặt 10/10 với `CHAR-01A` (quai hàm vuông, mũi, tai, chân tóc y hệt — nhìn phát nhận ra ngay cùng 1 người). Da tái xám, gân xanh đen nổi rõ ở cổ/tay, hốc mắt thâm sâu, áo ba lỗ đen rách cực chuẩn. |
| `CHAR-02` | `node_70780cdynw` | `a653b6d1-96f0-4f90-808a-637850d25399` | `1440×2560` | `112.8` / `0.195` | **ĐẠT** | 3 góc Lisa khớp 100%, nền xám sạch; tóc vàng sóng, khuyên vòng bạc, croptop da báo hồng, váy da hồng, cao gót hồng chuẩn. *(Ghi chú: có thêm dây chuyền bạc mảnh + áo tay ngắn; giữ cố định dây chuyền + khuyên vòng làm chi tiết neo xuyên suốt các đợt sau).* |
| `CHAR-03` | `node_rgfct9jg9s` | `40f9606b-2b2a-418e-9aef-1d6be5be2c58` | `1440×2560` | `90.1` / `0.111` | **ĐẠT XUẤT SẮC** | 3 góc Gordon khớp tuyệt đối từng nếp áo; thần thái công tử lạnh lùng, military jacket rêu nâu + áo thun đen + quần cargo đen + bốt đen chuẩn không tì vết. |
| `CHAR-04` | `node_hp8kfjh8pr` | `c64c4653-82ba-4606-83ca-e162d2e7f765` | `1440×2560` | `109.1` / `0.046` | **ĐẠT XUẤT SẮC** | 6 zombie quần chúng khác mặt hoàn toàn (không clone mặt `CHAR-01C`), đồng bộ tông da tái xám & gân tối, đúng dáng khom/chạy về bên trái, trang phục rách bẩn đúng bảng màu. |
| `LOC-01` | `node_4zy9dxwn0v` | `f6ee809f-6b48-4665-97a0-6ade0a9489d2` | `1440×2560` | `104.7` / `0.176` | **ĐẠT** | Phố đổ nát tận thế sạch người, không có biển hiệu chữ rác, chiều sâu hút khung và không khí mù bụi chuẩn Beat 1. |
| `LOC-02` | `node_x5e2cyppg5` | `d90e64ad-4f0a-484b-ba45-b4517152a974` | `1440×2560` | `87.2` / `0.236` | **ĐẠT** | Bãi đất cát ven đường đua bỏ hoang sạch người & xe; có đủ tiền cảnh đất trống để dàn cảnh, hàng rào lưới B40 gỉ, đường piste đỏ bạc màu và nhà cao tầng đổ nát phía xa. |
| `LOC-03` | `node_3jbj68qxbs` | `8f848212-2ad0-470d-ba51-9c2bf244eb4d` | `1440×2560` | `67.0` / `0.163` | **ĐẠT** | Cổng Trại Sống Sót Khu Nam sạch người, không chữ trên khiên kim loại hay lá cờ đen, ánh sáng ngược kịch tính, rất uy quyền. |
| `LOC-04` | `node_6zvc5wne85` | `a2e01064-3649-4faf-8afd-e230b73199ec` | `1440×2560` | `45.4` / `0.131` | **ĐẠT XUẤT SẮC** | Đồn cảnh sát bỏ hoang (*Abandoned Police Station*) đúng chất: tủ hồ sơ sắt xám, cửa gỗ bong tróc hé mở, giấy rải sàn bê tông nứt, tia sáng xiên qua cửa sổ song sắt, sạch người & không có ánh xanh neon. |
| `PROP-01` | `node_rswzxjepdb` | `ba557c7b-ec00-42e3-8363-5b0831e107a3` | `1440×2560` | `80.1` / `0.133` | **ĐẠT XUẤT SẮC** | Xe SUV địa hình quân sự màu rêu bụi đủ cả 4 chi tiết neo: giá nóc chở thùng đồ, lốp dự phòng sau, 3 đèn LED bar (tắt), ống thở snorkel. Không người, không biển số chữ lỗi. |
| `PROP-02` | `node_v9v0twtqmp` | `d5642839-3230-4e52-8801-c16767ea799a` | `1440×2560` | `50.5` / `0.216` | **ĐẠT** | Bao tải bố buộc dây thừng, lộ nhẹ vài lon đồ hộp bên trong rất chân thực, sạch chữ/logo, ánh sáng tối đúng mood. |
| `PROP-03` | `node_gnpx8r1fk4` | `77d17363-6ca4-4302-964a-10255de2d92c` | `1440×2560` | `26.7` / `0.136` | **ĐẠT** | Súng ngắn tối màu nằm nghiêng trên nền tối, không dính tay, không có flash hay chữ khắc lỗi. |

---

## 3. Hạng mục chờ chốt & bước tiếp theo

- [ ] **Quyết định của chủ sở hữu (`vai-local`) về `CHAR-01B`:** Giữ nguyên (chấp nhận lỗi nhỏ mất găng tay đen) **hay** sinh lại 1 lượt đeo găng tay đen (`0 credit`).
- [ ] **Ký duyệt `approved` cho Đợt 1 (`@v1.0`)** để mở **Đợt 2 — Thư viện biểu cảm (Lớp 4, Chương 10–11)** trên Dreamina Canvas (`CHAR-01A/C`, `CHAR-02`, `CHAR-03`).
- [ ] **Đợt 3 — Đóng kho vào sổ cái (Lớp 6 & 7):** Lưu ảnh đạt vào `.media-root/zombie-learning/` kèm mã version + `sha256` và nạp qua `tangerine ledger add asset` / `prompt_version`.
