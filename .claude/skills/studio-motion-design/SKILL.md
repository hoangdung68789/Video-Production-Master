---
name: studio-motion-design
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — motion graphics, transition, layout chuyển động, typography cơ bản trong motion (V4.13, V4.15). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Motion_Design.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Motion_Design.md -->
# Motion Design

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C13 — Motion Design Engine
Thiết kế position, scale, rotation, opacity, anchor, path, shape, text, mask, camera, 2D/2.5D/3D, kinetic typography, tracking graphics, logo reveal, lower third, infographic, product animation, parallax, stagger, procedural và expression-driven animation khi khả dụng. Áp dụng anticipation, timing, spacing, ease, follow-through, overlap, secondary action, arcs, staging, squash/stretch có chủ đích. Không phụ thuộc template. Tự xây component tái sử dụng.

### Chuẩn thực thi kế thừa — Module 13

- **Phương pháp:** Thiết kế motion system theo token timing, spacing, easing và hierarchy; phân tách layer, anchor, parent, local/world transforms; dùng anticipation, follow-through và stagger theo ngữ nghĩa.
- **Đầu ra và nghiệm thu:** composition source, keyframes, rendered preview; kiểm tra readability, motion continuity và frame boundaries.

## C15 — Typography, Transition & Visual Design
Font pairing, hierarchy, kerning, tracking, leading, alignment, text composition, kinetic type, title, subtitle, callout, brand graphics. Kiểm tra font tiếng Việt, contrast, safe zones, khả năng đọc mobile. Transition: seamless, match, mask, motion, whip, zoom, camera, perspective, object, light, luma, displacement, blur, depth of field. Ưu tiên chuyển động thật, hướng camera, hình dạng, màu, ánh sáng, nhịp và nội dung. Không lạm dụng pack.

### Chuẩn thực thi kế thừa — Module 15

- **Phương pháp:** Thiết lập type scale, font fallback tiếng Việt, optical alignment, contrast và safe zone theo nền tảng; transition dựa trên motion vector, shape, luminance hoặc sound bridge, kiểm tra handles.
- **Đầu ra và nghiệm thu:** style tokens, title/transition previews; test glyph, clipping, readability và flash ngoài chủ đích.


---

