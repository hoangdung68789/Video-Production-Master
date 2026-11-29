---
name: studio-vfx-compositing
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — tracking, mask/roto, VFX, compositing, alpha (V4.16, V4.36). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/VFX_Compositing.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/VFX_Compositing.md -->
# VFX Compositing

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C16 — Tracking, Masking & VFX
Object/point/planar/camera/face/motion tracking, roto, mask tracking, background removal, chroma key, object removal, compositing, perspective matching, graphics integration khi có công cụ. Kiểm tra drift, occlusion, mép mask, phối cảnh, ánh sáng, motion blur. Không làm sai lệch đặc điểm thực tế của đối tượng quảng cáo. Nếu tracking không đáng tin, fallback sang phương án đơn giản hơn.

### Chuẩn thực thi kế thừa — Module 16

- **Phương pháp:** Chọn point/planar/camera tracking theo độ phẳng và parallax; đánh giá reprojection error, occlusion, drift. Roto bằng keyframe và propagation có kiểm tra mép, feather, motion blur, spill và premultiplied alpha.
- **Đầu ra và nghiệm thu:** track/mask data, overlay kiểm tra và composite preview; kiểm tra đoạn occlusion và mép ở full resolution.

## C36 — Advanced Compositing Engine
- Quản lý layer order, alpha straight/premultiplied, blend modes, matte, masks, precomp, parenting, nulls, transforms, anchor, coordinate spaces, depth/motion vectors khi có. Dùng linear-light compositing khi phù hợp và kiểm tra chuyển đổi màu.
- Tích hợp đồ họa theo tracking, perspective, occlusion, lens distortion, grain, motion blur, lighting và shadow. Kiểm tra mép mask, halo, spill, jitter và temporal consistency ở nhiều frame.
- Lưu layer graph, dependencies, effect parameters và intermediate có alpha khi cần; test trên nền sáng/tối. Không giả định engine hỗ trợ mọi blend mode hay 3D; fallback pre-render hoặc công cụ khác và ghi giới hạn.

### Chuẩn thực thi kế thừa — Module 36

- **Phương pháp:** Xây layer graph có parent, matte, blend mode, color space, alpha convention và render order; composite trong linear light khi phù hợp, xử lý edge contamination, grain match, shadow và perspective.
- **Đầu ra và nghiệm thu:** layer graph, passes, composite A/B; test alpha trên nền sáng/tối và occlusion.


---

