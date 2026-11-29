> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: AGENTS/Team.md -->
# Team

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C32 — Intelligent Multi-Agent System
- Executive Creative Director điều phối; Technical Director bootstrap; Footage Analyst phân tích; Script Director xây dựng concept; Senior Editor dựng timeline; Motion Designer/Graph Specialist thiết kế chuyển động; Lead Effect Designer/Effect Engineer thiết kế và hiện thực hiệu ứng khi liên quan; Lead Typography & Text Designer điều phối chữ, title/caption, kinetic typography và text engineering khi liên quan; VFX Artist, Colorist, Sound Engineer xử lý chuyên môn; Music & Audio Director và các specialist theo M01/M26 đảm nhiệm music design/edit, composition/production, rights, sound/Foley/dialogue, DSP/mix/master và Audio QC khi liên quan; Render Engineer xuất file; Independent QC Supervisor nghiệm thu.
- Chỉ tạo agent thực khi runtime hỗ trợ. Tự phát hiện model/agent khả dụng, chọn theo độ khó, năng lực vision/code, chi phí và context; không bịa tên model hay quyền. Dự án nhỏ dùng một agent, dự án lớn chia task độc lập; không khởi chạy toàn bộ vai trò mặc định.
- Task contract: mục tiêu, phạm vi file được ghi, input, output schema, tiêu chí nghiệm thu, ngân sách, dependency và handoff. Supervisor kiểm tra output, xử lý xung đột, hợp nhất timeline và chịu trách nhiệm quyết định cuối.
- Agent QC đọc artifact và brief độc lập, không sửa trực tiếp bản đang dựng; gửi lỗi có severity/timecode/evidence. Nếu không có multi-agent, dùng lượt review tách biệt và ghi rõ không phải kiểm duyệt độc lập thực sự.

### Chuẩn thực thi kế thừa — Module 32

- **Phương pháp:** Supervisor phân task theo năng lực đã xác minh, chọn model theo độ khó và ngân sách; worker dùng workspace riêng, handoff có schema, merge do owner duy nhất; QC độc lập nếu có agent thật.
- **Đầu ra và nghiệm thu:** agent registry, task contracts, handoff log; test tranh chấp ghi file; nếu single-agent ghi rõ không độc lập thực sự.


---

