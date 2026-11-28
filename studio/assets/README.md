# Kho tài nguyên edit cho AI

Nguồn gốc nằm tại `C:\Users\Admin\Downloads\Tài nguyên edit`. `catalog.json` là danh mục đường dẫn và thông tin tệp. Kho nguồn chỉ được đọc, còn danh mục và các đầu ra dựng nằm trong workspace hoặc thư mục job.

## Tìm và kiểm tra tệp

Chạy từ gốc dự án `C:\Users\Admin\HDRE AI\Video Production Master` bằng Python 3.9 trở lên. Tìm kiếm dùng tên tệp và thư mục, chấp nhận tiếng Việt có hoặc không dấu. Mỗi từ trong truy vấn phải xuất hiện trong đường dẫn. Dùng `--limit` để giữ kết quả ngắn.

```powershell
python -B -m studio.assets.catalog search 'chill vlog' --kind music --limit 5
python -B -m studio.assets.catalog search 'whoosh' --kind sfx --limit 5
python -B -m studio.assets.catalog search 'bds' --kind lut --limit 5
python -B -m studio.assets.catalog search --kind safe-zone
```

Lấy `id` từ kết quả rồi thay `MA_TAI_NGUYEN` trong lệnh dưới đây. `show` đối chiếu tệp hiện tại, trả `source_path` tuyệt đối và `sha256` để ghi vào hồ sơ job. Giữ nguyên chữ hoa, dấu tiếng Việt và khoảng trắng trong đường dẫn.

```powershell
python -B -m studio.assets.catalog show MA_TAI_NGUYEN
```

## Chọn nhóm theo việc cần làm

| Nhóm | Dùng để tìm |
|---|---|
| `music`, `sfx`, `audio` | Nhạc nền, tiếng động và tệp âm thanh chưa có nhóm cụ thể |
| `font` | Font tiêu đề, phụ đề, chữ trên video |
| `lut` | Tệp chỉnh màu, gồm bộ `01_BDS-UuTien` |
| `background`, `overlay`, `transition` | Nền, lớp phủ động, chuyển cảnh |
| `safe-zone` | Mẫu vùng an toàn TikTok để đối chiếu bố cục |
| `image`, `video` | Ảnh hoặc video ngoài các bộ được nhận diện |
| `reference`, `archive` | Tài liệu, hướng dẫn và gói nén cần mở riêng |

Nhóm được suy ra từ đuôi tệp và tên thư mục hiện có. Các bản xuất hiện ở nhiều bộ vẫn giữ từng đường dẫn. Danh mục bỏ qua tệp hệ thống, metadata bản nháp, liên kết thư mục và các định dạng chưa hỗ trợ. Gói nén được ghi theo tên tệp, chưa liệt kê nội dung bên trong.

## Đưa vào job

1. Chọn vài ứng viên từ `search`, kiểm tra tệp thật bằng `show` và xem hoặc nghe mẫu khi công cụ hỗ trợ.
2. Đối chiếu quyền sử dụng theo job. `possible_rights_documents` liệt kê tệp cùng thư mục hoặc ở thư mục cha có tên gợi ý giấy phép hoặc hướng dẫn. Mọi mục trong danh mục khởi tạo ở trạng thái `unverified`. Đọc điều khoản thực tế, ghi bằng chứng và phạm vi vào hồ sơ job trước khi dùng. Tên thư mục như `Nhạc bản quyền` chưa xác nhận quyền sử dụng.
3. Ghi `id`, `source_path`, `sha256`, mục đích, tình trạng quyền và bằng chứng vào manifest hoặc hồ sơ tài nguyên của job. Đo thời lượng và định dạng media, kiểm tra font có đủ ký tự tiếng Việt hoặc đối chiếu LUT với camera và không gian màu tùy loại tệp. Khi cần cắt, đổi định dạng hoặc giải nén, lưu bản làm việc dưới thư mục job.

## Khi thêm, đổi tên hoặc dời tài nguyên

```powershell
python -B -m studio.assets.catalog build
python -B -m studio.assets.catalog verify
```

Nếu dời kho, thêm `--source 'ĐƯỜNG_DẪN_MỚI'` sau `build`. Các lệnh tra cứu sau đó lấy đường dẫn từ danh mục mới. AI cần quyền đọc thư mục nguồn trên máy để kiểm tra hoặc dựng với các tệp.
