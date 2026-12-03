> Phần của skill `hoang-dung-bds-video-doc` (mục lục: `../SKILL.md`). Chuyển nguyên văn theo TC-20261203-02; luật không đổi.

## 3e. Quay phim, chương phòng, xuất (đợt 3, 29/11; nguồn `references/nguon-dot3-quay-chuyen-canh-xuat-2026-11-29.md`)

- **K30, chọn footage nội thất:** ưu tiên đoạn có tường và khung cửa thẳng đứng, máy ngang ngực, đi chậm. Đoạn nghiêng thì xoay hoặc cắt sửa; không sửa được thì bỏ.
- **K31, danh sách cảnh:**
  - Người dẫn đi về phía máy.
  - Có ít nhất 1 cảnh cho thấy vị trí: drone nhìn xuống, hoặc icon bản đồ theo K19 nếu không có drone.
  - Kết bằng người dẫn và lời mời liên hệ.
- **K33, tour nhiều phòng:**
  - Mỗi phòng một chương 2–4 s.
  - Nhãn phòng dùng cùng font, cùng vị trí, theo K11 về độ đọc.
  - Tông màu đồng bộ toàn bài.
  - Kết bằng thẻ thương hiệu.
- **K34, xuất master:**
  - Định dạng MP4, H.264 High, yuv420p, BT.709, 1080p khoảng 8 Mbps ở 24–30 fps.
  - Âm thanh AAC 48 kHz stereo 384 kbps.
  - Ghi số đo ffprobe vào `vai_tro.json` → `xuat`. Máy kiểm bằng mã XUAT1.
- **K35, độ to:** lời hoặc hỗn hợp khoảng −18 LUFS, nhạc thuần −16 LUFS. Đo bằng ebur128. Ngưỡng true peak và chuẩn riêng của Reels hoặc TikTok chưa có nguồn chính thức: không tự đặt luật.
- Tài nguyên từng vai: `references/tai-nguyen-28-vai.md`.
