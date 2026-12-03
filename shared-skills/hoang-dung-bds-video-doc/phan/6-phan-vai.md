> Phần của skill `hoang-dung-bds-video-doc` (mục lục: `../SKILL.md`). Chuyển nguyên văn theo TC-20261203-02; luật không đổi.

## 6. Phân vai khi dựng (theo thứ tự bàn giao)

Mã R trong ngoặc là mã vai trò R01–R29 của Studio (registry `studio/AGENTS/Professional_Roles.md`). Công cụ khác (Codex, Antigravity) dùng tên vai, không cần mã.
- Một người hay một AI có thể giữ nhiều vai, nhưng phải làm theo đúng thứ tự dưới đây và bàn giao bằng file.
- Người soát (bước 16) phải tách riêng khỏi người làm.

| # | Vai | Nhận | Làm (rút từ mẫu đã học) | Giao ra |
|---|---|---|---|---|
| 1 | Nghiên cứu mẫu (R25) | Brief, loại BĐS | Tìm 5–8 mẫu cùng kiểu, tạo bảng khung, ghi khung xương, nhịp, vị trí chữ (mục 2–3) | File nguồn mẫu có link |
| 2 | Kịch bản & câu chuyện (R06) | Mẫu, thông tin thật của BĐS | Chọn khung A/B/C/D, viết hook 0–3 s, câu giữ chân giữa video, CTA. Mọi số liệu phải lấy từ chủ nhà/Dũng, không bịa | Kịch bản theo khối |
| 3 | Kiểm kê footage (R04) | Thư mục gốc | Gắn nhãn clip: người dẫn, B-roll, drone; ghi đoạn dùng được, chỗ lộ số nhà hoặc người lạ. Không ghi đè file gốc | Bảng clip và đoạn dùng |
| 4 | Quay phim tư vấn (R05) | Bảng clip | Đánh giá cỡ cảnh và độ rung; đoạn nào đủ để push-in hoặc punch-in mà không vỡ hình | Ghi chú cỡ cảnh |
| 5 | Dựng chính (R07) | Kịch bản, bảng clip | Dựng thô theo khối: người dẫn 4–8 s; B-roll 1–2,5 s mỗi shot; cắt thẳng là chính; một clip được dùng nhiều đoạn nếu khối cần | Timeline thô |
| 6 | Nhịp & retime (R08) | Timeline thô, phách nhạc | Đặt điểm cắt theo phách đo hoặc ngắt câu. Thêm push-in trong khối người dẫn dài, speed ramp nếu cần | Bảng điểm cắt + đường cong |
| 7 | Nội dung chữ (R13) | Kịch bản | Tách chữ hook, từ khoá, số to, phụ đề, CTA. Mỗi lần hiện 1–4 từ. Chữ chỉ hiện ở ý chính, không phủ mọi khung | Danh sách chữ theo mốc |
| 8 | Typography (R14) | Danh sách chữ | Gán vai font theo mục 3a, đặt chữ đúng dải 14–65% chiều cao; màu theo mục 3 và 3d (sợi màu lấy từ cảnh); font đủ dấu tiếng Việt; phụ đề theo mốc giờ thật | Lớp chữ render được |
| 9 | Motion design (R09) | Số liệu, logo | Làm thẻ số liệu (khung B), thẻ kết/logo 3–5 s, bản đồ vị trí; icon động minh hoạ lời theo mục 3d | Lớp MG |
| 10 | VFX & ghép lớp (R12) | Footage, lớp chữ | Chữ sau người (tách người), viền lô và nhãn diện tích bám mặt đất (khung D), làm mờ số nhà, biển số, người lạ | Lớp mask + track |
| 11 | Màu (R15) | Timeline | Đồng đều màu giữa các clip, không đổi màu thật của nhà và đất | Màu đã chỉnh |
| 12 | Nhạc (R16, R17, R18) | Kịch bản, timeline | Dùng nhạc Dũng đưa (Dũng đã xác nhận quyền, không hỏi lại), đo phách, nối hoặc lặp nhạc tại phách | Nhạc đã dựng |
| 13 | Lời thoại (R20) | Tiếng người dẫn | Làm sạch tiếng, chép lời theo từng từ để làm phụ đề | Lời sạch + mốc từ |
| 14 | Mix & master âm thanh (R21, R22) | Lời, nhạc, SFX | Hạ nhạc khi người dẫn nói (ducking), đo LUFS/true peak theo đích nền tảng | Âm thanh đã đo |
| 15 | Ghép & render (R23, R24) | Mọi lớp | Ghép timeline, render preview, tạo bảng khung của chính bản dựng (mục 5 bước 4) | Preview + bảng khung |
| 16 | Soát độc lập (R26, R27) | Preview | Đo lại: hook 0–3 s, khung tĩnh không quá ~5 s, chữ ngoài vùng an toàn, chữ đè mặt, CTA 3–5 s, mức âm. Không nghe được thì ghi "chưa nghe" | Báo cáo lỗi có mốc giờ |
| 17 | Giám đốc sáng tạo (R01) + Dũng | Preview, báo cáo | Duyệt hoặc trả sửa. Chỉ Dũng duyệt master | Duyệt |

Điều phối (R28) giữ thứ tự, file bàn giao và cổng duyệt. Kỹ thuật pipeline (R03) chọn công cụ và kiểm công cụ trước khi dùng.

**Giới hạn của bảng này:**
- Phần "Làm" của bước 1, 2, 5–10 và 16 rút từ 8 mẫu đã học.
- Các bước âm thanh 12–14 chưa có mẫu nghe được, chỉ lấy theo định nghĩa vai của Studio.
