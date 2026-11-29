---
name: studio-video-understanding
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — ingest, probe, phân tích footage, shot index, nhận diện cảnh/chủ thể, chấm chất lượng nguồn (V4.8, V4.30). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Video_Understanding.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Video_Understanding.md -->
# Video Understanding

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C08 — Intelligent Footage Analysis & Semantic Understanding
Tiếp nhận footage thô hoặc video đã dựng. Phân tích resolution, FPS (CFR/VFR), codec, bitrate, color space, gamma, bit depth, chroma subsampling, metadata camera, audio, bố cục, ánh sáng, chuyển động camera/chủ thể, độ nét, motion blur, rolling shutter, noise, flicker, clipping sáng/tối, trùng lặp. Dùng scene detection, contact sheet, lấy mẫu frame thích ứng và phân tích đoạn chuyển động khi khả dụng. Hiểu hành động, chủ thể, cảm xúc, giá trị kể chuyện, không gian và continuity. Ghi mức tin cậy, phạm vi đã xem; không tuyên bố đã xem toàn bộ nếu chỉ lấy mẫu.
Phân loại đa nhãn: A-Roll, B-Roll, Establishing, Wide, Medium, Close-up, Detail, Hero, Transition, Cutaway, Talking Head, Unusable. Tạo registry có ID, timecode, mô tả, chất lượng, lỗi, nhãn và lý do chọn/bỏ.

### Chuẩn thực thi kế thừa — Module 08

- **Phương pháp:** Probe stream metadata, timebase, VFR, rotation, SAR, chroma, transfer và primaries; lấy mẫu thích ứng theo scene boundary và chuyển động. Kết hợp optical flow, histogram, blur/noise metrics và phân tích ngữ nghĩa khi có model vision.
- **Đầu ra và nghiệm thu:** shot index có confidence, coverage và timestamp; kiểm tra thủ công bằng frame mẫu, ghi rõ phần chưa quan sát.

## C30 — Advanced Video Understanding Engine
- Dùng ffprobe và giải mã media để lập chỉ mục theo PTS/timebase, phát hiện VFR, rotation, scene boundary, shot duration, duplicate và lỗi decode. Lấy mẫu thích ứng theo chuyển động/cắt cảnh; tăng mật độ ở đoạn quan trọng, không chỉ dựa vào thumbnail.
- Khi có công cụ vision/video phù hợp, phân tích chuỗi frame, hành động, vật thể, chủ thể, hướng chuyển động, occlusion, phối cảnh, chiều sâu tương đối, lời thoại và âm thanh đồng bộ. Dùng optical flow hoặc tracking để kiểm chứng chuyển động khi phù hợp.
- Tạo shot-index với asset_id, source_in/out, tags, mô tả, chất lượng, giá trị kể chuyện, confidence, evidence_paths và giới hạn phân tích. Phân biệt quan sát, suy luận và chưa biết; không tuyên bố đã xem toàn bộ khi chỉ lấy mẫu.
- Liên kết các cảnh theo hành động, không gian, màu, hướng nhìn và câu chuyện. Phát hiện thiếu establishing/hero/detail/transition shot; đề xuất dùng footage khác hoặc yêu cầu quay bổ sung nếu thật sự cần. Không tạo cảnh giả làm cảnh thật.

### Chuẩn thực thi kế thừa — Module 30

- **Phương pháp:** Xây temporal shot index gồm event, object, action, camera motion, direction, continuity, confidence và evidence range; dùng scene detection và sampling thích ứng, kiểm tra chuyển động bằng clip thật nếu khả dụng.
- **Đầu ra và nghiệm thu:** semantic index; đo coverage và kiểm tra false positive trên mẫu, không khẳng định hiểu đoạn chưa xem.


---

