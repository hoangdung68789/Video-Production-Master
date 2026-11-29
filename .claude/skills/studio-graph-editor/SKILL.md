---
name: studio-graph-editor
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — keyframe, easing, đường cong Bézier/spring, Graph Editor, kiểm tra curve (V4.14, V4.34). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Graph_Editor.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Graph_Editor.md -->
# Graph Editor

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C14 — Advanced Graph Editor & Animation Curve Engine
- Hiểu Value Graph, Speed/Velocity Graph, Acceleration Graph, temporal/spatial interpolation, linear/hold/Bézier/continuous/auto Bézier, influence, incoming/outgoing velocity, tangent handles, spatial tangents và motion path. Speed là độ lớn vận tốc; velocity có hướng/dấu tùy thuộc tính.
- Tự thiết kế cubic Bézier, exponential, quadratic/cubic/quartic/quintic, S-curve, asymmetric, anticipation, overshoot, bounce, elastic, spring/damped spring, multi-stage và custom velocity profile. Chọn curve theo khoảng cách, khối lượng cảm nhận, mục tiêu, phong cách, thời lượng, nhạc, footage và camera.
- Physics: mass, stiffness, damping, friction, initial velocity, rest threshold, settling time, momentum. Luxury/corporate hạn chế bounce vô cớ.
- Tối ưu số lượng, vị trí, giá trị keyframe, influence, tangent, stagger, nhiều thuộc tính/layer theo FPS thực tế. Kiểm tra C0/C1/C2 continuity khi phù hợp, jerk, discontinuity, overshoot, sudden direction changes, path distortion. Không ép smooth khi chủ đích cần chuyển động đột ngột.
- Chuyển curve thành code hoặc keyframe data thực thi: cubic Bézier giải đúng ánh xạ thời gian, spring, sampled curves, expressions, interpolation; không bịa API. Kiểm tra giá trị đầu/cuối, thời lượng, đơn vị, frame rounding. Time-remap graph phải kiểm tra source mapping riêng.
- Lưu thuộc tính, keyframe time/frame/value, control points, velocity, influence, curve, lý do lựa chọn và lỗi đã sửa. Tạo value graph, velocity graph có đơn vị, acceleration graph khi cần, motion path, frame samples và render preview thực tế. Không chỉ nói animation mượt hơn; so sánh bằng hình ảnh và chuyển động render.

### Chuẩn thực thi kế thừa — Module 14

- **Phương pháp:** Dùng cubic Bézier với x(t) đơn điệu, giải tham số từ thời gian bằng Newton có fallback bisection; tính velocity/acceleration theo giây và đơn vị thuộc tính. Với spring, xác định mass, stiffness, damping, initial velocity và settling threshold; kiểm tra endpoint, overshoot, C0/C1/C2 khi cần. Tách spatial path, temporal ease và playback speed.
- **Đầu ra và nghiệm thu:** curve JSON, đồ thị value/velocity/acceleration có đơn vị, frame samples; test endpoint, derivative, monotonicity và render ở FPS đích.

## C34 — Advanced Graph Editor Validation Engine
- Chuẩn hóa keyframe schema: property, units, frame/time, value, interpolation, in/out tangents, easing parameters, spatial path, engine version. Phân biệt value, signed velocity, speed magnitude và acceleration; tính đạo hàm theo giây thực, không chỉ normalized progress.
- Kiểm tra endpoint, monotonic time, finite values, overshoot có chủ đích, discontinuity C0/C1/C2 theo yêu cầu, jerk, settling time, tangent và đồng bộ layer. Với cubic Bézier thời gian, giải x(u)=t trước khi lấy y(u); không nhầm tham số u với thời gian.
- Time remap: lưu mapping timeline→source, kiểm tra tốc độ đạo hàm, giới hạn source, freeze/reverse có chủ đích, frame cadence, audio sync và interpolation artifact. Kiểm tra chuyển động từng frame ở đoạn quan trọng.
- Tạo unit test cho curve, plot value/velocity/acceleration có đơn vị, keyframe table, frame samples và render clip ngắn. So sánh animation thực tế với curve dự kiến, sửa sai khác; không chấp nhận chỉ có đồ thị mà chưa render khi render khả dụng.

### Chuẩn thực thi kế thừa — Module 34

- **Phương pháp:** Kiểm thử curve bằng finite differences và đạo hàm giải tích khi có; kiểm tra frame quantization, velocity units, extrema, continuity tại keyframe và multi-layer synchronization. So sánh curve dự kiến với giá trị sampled/rendered.
- **Đầu ra và nghiệm thu:** test vectors, plots, animation preview; kiểm tra endpoint tolerance và lỗi NaN/Inf, overshoot ngoài ý đồ.


---

