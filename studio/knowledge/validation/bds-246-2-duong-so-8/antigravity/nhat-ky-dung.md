# Nhật ký dựng thử — `bds-246-2-duong-so-8` (lượt Antigravity)

Thực hiện theo đúng phương pháp [Bài dựng thử BĐS cho Antigravity và Codex](../../../methods/2026-11-28-bai-dung-thu-bds-antigravity-codex-v1.md), kết hợp [Dựng video BĐS dọc theo vai trò](../../../lessons/2026-11-28-dung-video-bds-doc-theo-vai-tro-v1.md), [Nối cảnh tour nhà BĐS](../../../lessons/2026-11-28-noi-canh-tour-nha-bds-v1.md), [Chọn điểm cắt và canh nhãn theo thao tác](../../../lessons/2026-11-28-diem-cat-va-nhan-chu-da-chu-de-v1.md) và [hoang-dung-bds-video-doc](../../../../shared-skills/hoang-dung-bds-video-doc/SKILL.md).

- **Trạng thái:** Dừng ở **bản xem trước (`preview-v1.mp4`)** để Dũng kiểm tra và để Codex đối chiếu lượt sau. Không xuất master.
- **Thư mục nguồn (chỉ đọc, giữ nguyên 100%):** `C:\Users\Admin\Downloads\DJI_001\246.2 Đường số 8 BHHA`

## 1. Brief & dữ kiện đã chốt

- **Loại BĐS:** Nhà phố xây mới `1 trệt 1 lầu`, `50 m²`, `sổ hồng riêng` (dữ kiện đã được Dũng xác nhận trong `studio/state/journal.jsonl`).
- **Điểm bán chính theo tư liệu:** Giá hơn `5 tỷ`, thiết kế `1 trệt 1 lầu`, `2 phòng ngủ rộng`, `hẻm xe hơi`.
- **Những nội dung không đưa lên chữ to vì chưa xác nhận / ASR độ tin cậy thấp:** Tên đường, tên công viên, cụm `"sát mặt tiền"` (`p=0.32`), chữ `"thông"` (`p=0.67`).

## 2. Danh sách tệp nguồn đã sử dụng (`work/source_inventory.json`)

| Vai trò | Tệp nguồn | Độ phân giải / FPS | Thời lượng (s) | SHA-256 (12 ký tự đầu) |
|---|---|---|---|---|
| Người dẫn + lời (`0023`) | `DJI_20261119093058_0023_D.MP4` | 1728×3072 · 59.94 fps | 28.843 | `31bfb13483c6` |
| Mặt tiền + cổng mở (`0001`) | `DJI_20261119090539_0001_D.MP4` | 1728×3072 · 59.94 fps | 8.896 | `d740dd3cd30d` |
| Phòng khách (`0005`) | `DJI_20261119090750_0005_D.MP4` | 1728×3072 · 59.94 fps | 7.875 | `4ff435f156ea` |
| Vách cầu thang (`0006`) | `DJI_20261119090823_0006_D.MP4` | 1728×3072 · 59.94 fps | 6.592 | `af67190879c3` |
| Bếp tủ gỗ (`0007`) | `DJI_20261119090901_0007_D.MP4` | 1728×3072 · 59.94 fps | 8.832 | `fae0f08512fe` |
| Phòng ngủ 1 (`0024`) | `DJI_20261119093227_0024_D.MP4` | 1728×3072 · 59.94 fps | 7.211 | `860319ce423d` |
| Phòng ngủ 2 (`0025`) | `DJI_20261119093257_0025_D.MP4` | 1728×3072 · 59.94 fps | 9.984 | `742bc0174b42` |
| Hẻm nhựa (`0002`) | `DJI_20261119090603_0002_D.MP4` | 1728×3072 · 59.94 fps | 6.940 | `e5af3cb234d9` |
| Đường mặt tiền (`0003`) | `DJI_20261119090649_0003_D.MP4` | 1728×3072 · 59.94 fps | 7.531 | `b5f69eb045bf` |
| Nhạc nền | `Savetik_1795271959.mp4` | 1024×576 · 30 fps | 52.833 | `8752da46d851` |

## 3. Thông số bản xuất (`preview-v1.mp4`)

- **Đường dẫn:** `preview-v1.mp4` (`SHA-256: 10df122f114e5b6a2fbb2e2874239ff6724ccecaa34e7d4bdbf6122d6585968a`)
- **Bảng điểm cắt (đơn vị giây, `30 fps`):** `bang-diem-cat.csv` (`920` khung = `30.667 s`)
- **Video:** `1080×1920` (9:16), `30/1 fps`, H.264 `yuv420p` (`bt709`), giải mã toàn bộ `0` lỗi.
- **Âm thanh (đo số liệu, chưa nghe bằng tai):** AAC 48 kHz stereo, `30.656 s` (lệch A/V `10.67 ms`), độ ồn tổng `-14.1 LUFS`, đỉnh thực `-1.3 dBTP`.
- **Chữ & vùng an toàn:** `16` lớp PNG (`5` cụm chữ to/kết không đóng hộp đen + `11` phụ đề), kiểm tự động `100%` pixel nằm trong vùng an toàn Meta (`14–65%` cao, `6–94%` ngang), `0 px` đè mặt người dẫn (`work/text_layout_check.json`).

## 4. Kết quả so A/B (2 cặp thử thực tế trên cùng nguồn)

### So A/B #1 — Nối cảnh qua cổng vào phòng khách (`ab_tests/ab_cut_A.mp4` vs `ab_tests/ab_cut_B.mp4`, bằng chứng ảnh `ab_tests/ab_compare_cut.png`)
- **Điểm cố định:** Giữ nguyên âm thanh `0023` + nhạc nền (`9.0 s`).
- **Phương án A (`ab_cut_A.mp4`):** Giữ `0001` dài `3.57 s` từ tầng trên xuống cổng rồi cắt sang `0005` tại `7.50 s`.
- **Phương án B (`ab_cut_B.mp4`, đã chọn):** Cắt `0001` lúc cổng vừa mở trọn lộ **vách cầu thang trắng/gỗ** (`6.10 s`) để nối sang `0005` nhìn thẳng chính vách cầu thang đó, rồi tiến cận vào vách cầu thang (`0006` ở `7.73 s`).
- **Lý do chọn B:** Trên `ab_compare_cut.png`, vách cầu thang trắng/gỗ xuất hiện ở cả khung `-0.05 s` (`0001`) và `+0.05 s` (`0005`), giúp người xem đọc ngay hướng bước thẳng từ ngoài cổng vào phòng khách mà không bị trễ nhịp `3.57 s` ở ngoài đường.

### So A/B #2 — Điểm đổi tiếng khi chuyển từ người dẫn sang tour B-roll (`ab_tests/ab_audio_hard.mp4` vs `ab_tests/ab_audio_lcut.mp4`)
- **Điểm cố định:** Giữ nguyên 100% hình (`0023 → 0001 → 0005 → 0006`, cắt hình đầu tiên tại `3.933 s`).
- **Phương án Hard cut (`ab_audio_hard.mp4`):** Cắt ngắt lời tại `3.933 s` đúng lúc hình đổi sang mặt tiền `0001`. Đo RMS đoạn `4.0–7.0 s` là `-20.05 dBFS` (chỉ còn nhạc nền, câu giới thiệu *"diện tích tổng 50 m²..."* bị cắt cụt).
- **Phương án L-cut (`ab_audio_lcut.mp4`, đã chọn):** Cho lời `0023` chảy liền qua điểm cắt hình `3.933 s` sang `0001 → 0005 → 0006`. Đo RMS đoạn `4.0–7.0 s` là `-16.66 dBFS` (lời dẫn rõ ràng đè trên hình minh họa diện tích & mặt tiền/phòng khách, câu nói trọn ý).
- **Giới hạn:** Mới kiểm bằng dữ liệu waveform/RMS và khớp lời–hình; chưa nghe bằng tai thực tế.

## 5. Các từ nghe không rõ / ASR xác suất thấp cần Dũng nghe đối chiếu (`0023`)

| Mốc trong `preview-v1.mp4` | ASR gốc (`0023.json`) & độ tin cậy (`p`) | Cách xử lý tạm trên preview | Cần Dũng nghe kiểm tra |
|---|---|---|---|
| `0.00–0.20 s` | `"Với"` (`p = 0.46`) | Không đặt phụ đề lên đoạn Hook (`0.0–3.45 s`) | Kiểm đầu câu có bị nuốt chữ *"Với"* không. |
| `4.90–6.56 s` | `"50"` (`p = 0.45`), `"m2"` (`p = 0.68`), `"ngang"` (`p = 0.78`), `"4m"` (`p = 0.79`) | Chữ to ghi `50 M²` (đã xác nhận); phụ đề ghi `"diện tích tổng 50 m², ngang 4 m nha anh chị,"` | Nghe xác nhận lại cụm *"ngang 4 m"*. |
| `8.16–9.34 s` | `"chật lầu"` (`"chật"` `p = 0.46`) | Chữ to & phụ đề tạm sửa thành `"1 trệt 1 lầu"` (theo dữ kiện đã xác nhận) | Nghe kiểm lời nói thật là *"1 trệt 1 lầu"* hay *"trệt lầu"*. |
| `10.94–11.74 s` | `"2"` (`p = 0.76`), `"phòng"` (`p = 0.76`) | Ghi `"2 phòng ngủ rộng"` | Nghe đối chiếu lại số phòng. |
| `13.82–14.10 s` | `"thông"` (`p = 0.67`) | Phụ đề giữ `"điểm đặc biệt là hẻm xe hơi thông"`; **chữ to chỉ giữ `HẺM XE HƠI`** (bỏ chữ `"THÔNG"`) | Nghe xác nhận có đúng nói chữ *"thông"* không. |
| `16.44–16.72 s` | `"xét"` (`p = 0.32`, thấp nhất clip) trong `"công viên xét mặt tiền"` | Phụ đề tạm sửa `"sát mặt tiền"`; **không đưa lên chữ to** | Nghe kiểm xem bạn nói *"sát mặt tiền"*, *"xéo mặt tiền"* hay *"kế mặt tiền"*. |
| `25.34–25.70 s` | `"nhấn"` (`p = 0.77`) + `"kênh"` (`p = 0.97`) | Phụ đề tạm sửa `"có thể nhắn tin liên hệ cho em."` | Nghe chốt là *"nhắn tin"* hay *"nhấn kênh"*. |

## 6. Bảng kiểm 5 mục (theo chuẩn bài dựng thử)

| Mục kiểm | Trạng thái | Mốc giờ & bằng chứng đã kiểm |
|---|---|---|
| 1. Mở & điểm bán | **đạt** (chữ & hình) | `0.20–3.45 s` (`qc_01_hook.jpg`): người dẫn nói mức giá + chữ sạch `NHÀ XÂY MỚI / HƠN 5 TỶ` đặt ngang thân dưới cằm. Các ý `50 M² / 1 TRỆT 1 LẦU` (`4.20–7.45 s`), `2 PHÒNG NGỦ RỘNG` (`11.20–13.95 s`), `HẺM XE HƠI` (`14.50–17.20 s`), cảnh kết `SỔ HỒNG RIÊNG` + CTA (`26.80–30.65 s`) mỗi cảnh trả lời đúng một ý. |
| 2. Hướng di chuyển qua điểm cắt | **đạt** (đã so A/B) | Mốc `6.10 s` (`ab_tests/ab_compare_cut.png`): vách cầu thang trắng/gỗ thấy qua cổng `0001` khớp liền sang góc rộng phòng khách `0005`, tiếp cận vách cầu thang `0006` (`7.73 s`) rồi bếp `0007` (`9.37 s`). `17.53–26.50 s` đổi cỡ cảnh `1.15x ↔ 1.0x` không cắt mất đầu (`qc_05_punchin.jpg`). |
| 3. Chữ & số liệu | **đạt** (với lưu ý 7 từ ASR) | Kiểm 3 mốc trên `ab_tests/qc_text_transitions.png`: nhãn cũ tắt sạch trước điểm cắt (`3.60 s` trước cắt `3.93 s`; `14.10 s` trước cắt `14.27 s`), nhãn mới lên sau khi cảnh mới vào (`4.30 s`, `14.60 s`). Không đóng hộp đen ở chữ to & CTA; dấu tiếng Việt đủ; `100%` trong dải `14–65%` Meta; `0 px` đè mặt. Cần Dũng nghe chốt 7 mốc ASR ở mục 5. |
| 4. Tiếng | **chưa kiểm** (bằng tai) / **đạt** (số liệu) | Số liệu đã đo: không cắt đứt lời ở `3.93 s` (L-cut đo RMS `4.0–7.0 s` đạt `-16.66 dBFS` vs hard cut `-20.05 dBFS`), toàn bài `-14.1 LUFS`, đỉnh `-1.3 dBTP`, có ducking nhạc khi nói và nâng nhạc + fade-out ở `26.50–30.67 s`. Phần nghe thực tế chỗ nối tiếng, độ ấm giọng và nhạc lấn lời **chưa kiểm** (AI không nghe được, chờ Dũng nghe). |
| 5. Thông số bản xuất | **đạt** | `preview-v1.mp4`: `1080×1920`, `30/1 fps`, `920 frames` (`30.667 s`), H.264 + AAC 48 kHz, lệch A/V `10.67 ms`, full decode `0` lỗi (`qc_report_v1.json`). |
