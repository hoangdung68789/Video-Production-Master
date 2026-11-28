# Studio OS cho Codex

## Giao tiếp

Mặc định trả lời bằng tiếng Việt có dấu. Giải thích ngắn gọn cho người mới, kể cả lỗi và thuật ngữ kỹ thuật. Khi hướng dẫn thao tác, chia thành từng bước, cho lệnh có thể sao chép và giữ nguyên cú pháp, mã nguồn, đường dẫn. Kết thúc bằng kết quả và cách sử dụng.

## Làm việc với Studio OS

- Với yêu cầu dựng, sửa, phân tích hoặc kiểm tra video, chữ, nhạc hay âm thanh trong dự án này, bắt đầu từ `studio/core/Studio_Operating_System.md` (O01–O11) và `studio/MASTER.md`. Với yêu cầu thiết lập, giải thích hoặc rà soát tài liệu, chỉ thực hiện đúng phạm vi được giao.
- Đọc bộ điều phối dùng chung tại `.claude/skills/video-studio/SKILL.md`. Dùng bảng trong đó và `studio/core/Skill_Router.md` để chọn nhóm công việc phù hợp. Khi cần một mô-đun, mở trực tiếp `.claude/skills/<tên-skill>/SKILL.md` từ gốc dự án. Nội dung nằm ngay trong workspace và dùng được từ Codex.
- Khi cần tìm nhạc, SFX, font, LUT, nền, overlay hoặc tài liệu từ kho `Tài nguyên edit`, mở `studio/assets/README.md` và tra danh mục trước khi tìm nguồn ngoài.
- Với tác vụ nhiều bước, dùng `studio/runtime/Reference_Execution_Gate.md` và `studio/runtime/orchestrator.py`. Khi tiếp tục dự án cũ, đọc `studio/core/Continuity.md`, đối chiếu phiên bản và trạng thái trước khi chỉnh sửa.
- Kiểm tra công cụ cần dùng trong phiên Codex. Đối chiếu kết quả với `studio/core/capabilities.json` và `studio/state/smoke_report.json`. Các báo cáo này ghi nhận lần chạy trước. Nêu rõ phần đã chạy, phần đã kiểm tra và phần người dùng đã duyệt.
- Giữ nguyên tư liệu gốc, lưu đầu ra theo phiên bản trong workspace. Chờ người dùng duyệt đúng bản xem trước trước khi xuất master, trừ khi người dùng miễn bước duyệt một cách rõ ràng. Upload, xuất bản, mua dịch vụ hoặc cài đặt toàn máy cần yêu cầu riêng.

## Lệnh kiểm tra từ thư mục gốc

Chạy kiểm thử bộ điều phối trong thư mục tạm:

```powershell
python -B -m unittest discover -s studio/runtime -p test_orchestrator.py -v
```

Khi cần cập nhật báo cáo công cụ và dựng lại clip kiểm tra mẫu:

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python studio/scripts/studio.py doctor
python studio/scripts/studio.py smoke
```
