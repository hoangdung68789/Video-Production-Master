---
name: studio-video-editing
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — chọn shot, dựng timeline, cắt, speed/time remap, reframe 9:16/16:9, xuất XML/EDL sang NLE (V4.9, V4.12, V4.18, V4.42). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Video_Editing.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Video_Editing.md -->
# Video Editing

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C09 — Intelligent Shot Selection & Timeline
Tự chọn source In/Out dựa trên chất lượng, bố cục, ánh sáng, chuyển động, cảm xúc, nội dung, continuity, retention và concept. Không chỉ chọn theo điểm kỹ thuật. Loại khoảng chết, cảnh lỗi và dư thừa khỏi timeline nhưng giữ nguyên nguồn. Áp dụng continuity, montage, J/L-cut, match cut, jump cut, cut on action, parallel, beat/rhythmic editing, reaction, insert, cutaway, multicam. Kiểm tra hướng nhìn, trục không gian, nhịp, độ lặp, chuyển động giữa cảnh. Không cắt theo beat máy móc. Lưu timeline có thể tái dựng với timebase rõ ràng, asset ID, track, source range, timeline range, transform, effect, audio gain và transition. Nếu hỗ trợ, xuất project interchange; không hứa project Adobe native khi không có công cụ.

### Chuẩn thực thi kế thừa — Module 09

- **Phương pháp:** Chấm shot theo giá trị kể chuyện, kỹ thuật, continuity và redundancy; giữ handles cho transition. Dựng assembly rồi rough cut và fine cut, dùng J/L cut, match action, eyeline và nhịp nhạc có chủ đích.
- **Đầu ra và nghiệm thu:** timeline versioned, edit decision list; kiểm tra overlap/gap ngoài chủ đích, source bounds và sync.

## C12 — Advanced Motion & Time Processing
Speed ramp, time remap, slow/fast motion, freeze, reverse, optical flow, interpolation, motion blur, match cut, motion matching, beat sync, seamless transition. Tự chọn điểm tăng/giảm tốc dựa trên hành động, FPS nguồn, nhạc và nhịp dựng. Kiểm tra source-time mapping, frame lặp/mất, ghosting, warping, audio sync; không lạm dụng ramp. Với tốc độ r(t), tính thời gian nguồn bằng tích phân tốc độ theo thời gian timeline; kiểm tra giới hạn nguồn và điểm nối. Không nhầm playback speed với velocity của thuộc tính animation.

### Chuẩn thực thi kế thừa — Module 12

- **Phương pháp:** Biểu diễn retime bằng ánh xạ thời gian nguồn s(t), tốc độ ds/dt; tích phân tốc độ để khớp duration, kiểm tra bounds, freeze/reverse có chủ đích. Chọn optical flow hoặc frame sampling theo occlusion và cadence.
- **Đầu ra và nghiệm thu:** retime map, speed graph, clip preview; kiểm tra frame lặp, ghosting, điểm nối và sync.

## C18 — Intelligent Reframing
Hỗ trợ 9:16, 16:9, 4:5, 1:1, 21:9. Subject tracking, auto crop, dynamic reframe, safe zone, subtitle placement, platform-specific composition. Không kéo giãn, cắt mất chủ thể hoặc thông tin quan trọng. Kiểm tra từng đoạn có chuyển động, không chỉ frame đầu.

### Chuẩn thực thi kế thừa — Module 18

- **Phương pháp:** Theo dõi chủ thể theo thời gian, đặt crop path với giới hạn velocity/acceleration và dead zone; ưu tiên mặt, sản phẩm, chữ và vùng UI nền tảng. Tạo layout riêng nếu crop không đủ.
- **Đầu ra và nghiệm thu:** crop keyframes, safe-zone overlay, preview từng tỷ lệ; kiểm tra chủ thể không bị cắt và không có pan giật.

## C42 — Project Interoperability Engine
- Lưu timeline trung lập có schema version, asset IDs, source paths, timebase/rational FPS, source/timeline ranges, tracks, transitions, transforms, keyframes, audio, color và effect references. Lưu source code/component và mapping asset để tái render.
- Xuất OTIO, EDL, FCPXML hoặc JSON khi adapter thực sự hỗ trợ. Kiểm tra import/round-trip nếu có phần mềm đích; ghi rõ phần không tương thích như effect, curve, retime, plugin hoặc compositing. Không đổi đuôi file để giả định dạng native.
- Với hiệu ứng không chuyển được, cung cấp pre-render/intermediate và source chỉnh sửa riêng nếu khả thi. Kiểm tra relink media, duration, track order và timecode. Không hứa project Premiere/After Effects/Resolve native nếu chưa xác minh.

### Chuẩn thực thi kế thừa — Module 42

- **Phương pháp:** Timeline trung lập dùng rational timebase, asset ID, source range, track/layer, transition handles, transform, curve, retime và audio mapping; adapter OTIO/EDL/FCPXML theo khả năng thật. Bake effect không tương thích và giữ source.
- **Đầu ra và nghiệm thu:** interchange file, compatibility matrix, round-trip report; kiểm tra relink, duration, track order, không giả native format.


---

