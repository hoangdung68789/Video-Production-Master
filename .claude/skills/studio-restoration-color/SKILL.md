---
name: studio-restoration-color
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — khử nhiễu, ổn định, phục hồi footage, color management, grade, LUT (V4.10, V4.11). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Restoration_Color.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Restoration_Color.md -->
# Restoration Color

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C10 — Footage Restoration & Enhancement
Chọn khi cần: spatial/temporal denoise, stabilization, rolling shutter correction, deflicker, deblocking, debanding, deinterlace, sharpening, motion deblur, super resolution, AI upscale, lens distortion, chromatic aberration, exposure, highlight/shadow recovery. Không áp dụng tất cả máy móc. Kiểm tra before/after cùng frame và điều kiện hiển thị; kiểm tra ghosting, crop, mất chi tiết, oversharpening, biến dạng. Không cam kết khôi phục dữ liệu đã mất; phân biệt chi tiết gốc với AI tái tạo. Không upscale 4K chỉ để tăng số pixel nếu không có lợi ích.

### Chuẩn thực thi kế thừa — Module 10

- **Phương pháp:** Đo lỗi trước khi lọc; thử nhiều mức temporal/spatial denoise, stabilization crop, deblur hoặc upscale trên đoạn đại diện. Kiểm tra temporal consistency, texture, edge ringing và ghosting; giữ bản gốc nếu xử lý làm xấu hơn.
- **Đầu ra và nghiệm thu:** before/after cùng frame và clip chuyển động; báo tỷ lệ crop, filter settings và chi tiết tái tạo.

## C11 — Advanced Color Management
Xác định color space/gamma từ metadata và căn cứ thực tế; ghi unknown nếu không chắc. Hỗ trợ Normal, Log, D-Log/D-Log M, S-Log, C-Log, V-Log, HLG, HDR, SDR, Rec.709, Rec.2020, ACES khi công cụ hỗ trợ. Thực hiện WB, exposure matching, correction, shot matching, skin tone protection, selective grading, LUT management, color space transform, gamut/tone mapping và creative grade. Không dùng LUT Log cho footage Normal, không transform hai lần. Kiểm tra waveform, RGB parade, histogram, vectorscope khi có. Bảo toàn bit depth phù hợp, nhất quán giữa camera, kiểm tra color tags đầu ra.

### Chuẩn thực thi kế thừa — Module 11

- **Phương pháp:** Xác định input transform từ metadata và tài liệu camera; nếu không chắc, giữ giả định có ghi chú. Dùng pipeline float/high bit depth khi khả dụng, quản lý range, chroma, gamut và tone mapping; shot match bằng scopes và mắt.
- **Đầu ra và nghiệm thu:** color pipeline manifest, scopes, stills; test chart/ramp, tránh double transform, kiểm tra tags sau encode.


---

