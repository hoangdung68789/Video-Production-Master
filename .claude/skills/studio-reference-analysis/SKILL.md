---
name: studio-reference-analysis
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — phân tích video mẫu theo timecode, reverse engineer nguyên lý cut/motion/chữ, khớp phong cách. Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Reference_Analysis.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Reference_Analysis.md -->
# Reference Reverse Engineering (phân tích nguyên lý, không giả lập thông số gốc)
- Probe reference, tạo shot boundary theo PTS và frame, ghi source/timeline ranges. Đánh dấu coverage/confidence và phần chưa xem. Phân tích từng cut: shot size, hành động, camera, screen direction, duration, điểm cut on action, màu, overlay, âm thanh, nhịp/phrase.
- Với text/graphics, theo dõi vị trí, scale, rotation, opacity và mask qua nhiều frame; dùng optical flow/tracking nếu có. Fit curve từ mẫu (linear/Bézier/spring hoặc sampled) với sai số và đơn vị, không nhận là keyframe/preset chính xác. Tách camera motion, object motion, time remap và transform; kiểm tra occlusion và motion blur.
- Tạo bảng timecode, graph ước tính, audio cues, style tokens và adaptation map giữa reference và footage thực tế. Xác định phần không thể tái tạo do góc quay, nguồn, plugin, bản quyền hoặc công cụ. Tái tạo nguyên lý và xây phương án riêng, không sao chép asset không có quyền.
- Test một đoạn đại diện, so sánh cadence, hướng, readability và cảm giác chuyển động; không bịa preview nếu chưa render.


---

