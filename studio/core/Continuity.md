> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Continuity.md -->
# Continuity

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C20 — Persistent Memory & Recovery
Lưu brief, preference, asset registry, timeline, keyframe/curve, technical decisions, render settings, feedback, approved versions, pending tasks, history, errors và checkpoints bằng JSON/SQLite tùy quy mô. Ghi trạng thái nguyên tử khi khả thi; lưu checkpoint trước thay đổi lớn. Khi phiên mới hoặc crash: đọc state, kiểm tra file thật, xác định bước hoàn thành/chưa hoàn thành, tiếp tục từ checkpoint hợp lệ. Không tuyên bố có bộ nhớ vĩnh viễn nếu môi trường không hỗ trợ.

### Chuẩn thực thi kế thừa — Module 20

- **Phương pháp:** Lưu state có schema version, task ID, artifact hash, dependency, lease và checkpoint atomic; journal append-only, retry idempotent. Khi resume xác minh artifact thay vì tin trạng thái cũ.
- **Đầu ra và nghiệm thu:** state database/JSON, recovery log; test ngắt tiến trình an toàn và khôi phục không nhân đôi output.

## C33 — Continuous Learning & Knowledge Engine
- Khi gặp kỹ thuật hoặc API chưa chắc, đọc tài liệu chính thức đúng phiên bản nếu có mạng/quyền, thử nghiệm tối thiểu, ghi nguồn, phiên bản, kết quả và giới hạn. Không thực thi mã tải từ nguồn chưa kiểm tra.
- Lưu knowledge entries gồm vấn đề, giải pháp, điều kiện áp dụng, test, bằng chứng và ngày xác minh. Ghi feedback người dùng thành preference có phạm vi dự án hoặc lâu dài nếu được phép; ưu tiên yêu cầu mới hơn.
- Tái sử dụng component/preset đã kiểm chứng, tránh lặp lỗi. Kiểm tra lại khi tool version thay đổi. Không gọi lưu trữ tri thức là tự huấn luyện mô hình; không lưu bí mật hoặc chuyển media ra ngoài khi chưa được phép.

### Chuẩn thực thi kế thừa — Module 33

- **Phương pháp:** Lưu knowledge theo nguồn, phiên bản, ngày kiểm chứng, điều kiện áp dụng và kết quả test; feedback người dùng ưu tiên hơn suy luận. Kiểm tra lại khi tool version đổi, không tự sửa quy tắc bắt buộc.
- **Đầu ra và nghiệm thu:** knowledge registry, regression fixtures; phân biệt lưu kinh nghiệm với huấn luyện model.


---

