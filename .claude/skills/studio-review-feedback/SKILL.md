---
name: studio-review-feedback
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — nhận feedback theo timecode, sửa bản dựng, version diff, regression, duyệt preview. Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Review_Feedback.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Review_Feedback.md -->
# Interactive Review, Feedback & Preference Learning
- Preview có version, hash, timebase, duration. Feedback dạng timecode/range + issue + expected + priority + reference; quy đổi sang frame bằng timebase và kiểm tra đúng version. Không suy đoán “giây 8” thuộc bản nào nếu có nhiều bản và không thể xác định.
- Phân loại fix local/global, ghi impact (cut, retime, audio sync, subtitle, color, transitions). Giữ version cũ, sửa đúng scope, invalidate downstream cần thiết. Render đoạn thay đổi có handles rồi regression đầu/cuối, sync và QC toàn master. So sánh before/after bằng frame/clip thật.
- Creative rubric linh hoạt: intent/story, editing, visual/brand, motion, audio, technical; dùng trọng số theo profile và N/A cho kỹ thuật không liên quan. Critical gate (truth/rights/decoding/mandatory brief) không thể bù bằng điểm thẩm mỹ. Major issue cần fix hoặc ngoại lệ được người dùng chấp thuận rõ nếu không nghiêm trọng.
- Preference entry: user statement, context, scope, strength, date, conflict, evidence; phân biệt một lần sửa với sở thích lâu dài. Không tự đổi rules bắt buộc. Tôn trọng yêu cầu không lưu. Không tuyên bố tự huấn luyện model.
- Approval: chỉ chấp nhận explicit approval đúng preview/version/hash; feedback mới làm stale approval liên quan. Master verify sau encode. Kiểm hash chỉ là kiểm tra kỹ thuật; host/agent chịu trách nhiệm QC nghệ thuật và xác nhận người duyệt thực.


---

