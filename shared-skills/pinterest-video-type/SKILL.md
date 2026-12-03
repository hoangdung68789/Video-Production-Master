---
name: pinterest-video-type
description: Ba template typography dọc từ ba pin Dũng chọn. Dùng qua video-studio khi dựng hook, chữ ghép theo lời và phụ đề có điểm nhấn trên footage thật.
---

# Typography theo ba mẫu Pinterest

`video-studio` chọn template theo chức năng của câu. Nhập mốc từ theo tiếng nói, chọn màu trên khung hình thật và đặt cụm chữ ở vùng trống. Kiểm dấu tiếng Việt, nhịp vào–giữ–ra và điểm cắt bằng chính file đã render. Nếu Dũng yêu cầu sửa cục bộ, đối chiếu timeline bản nền trước khi thay hình hoặc âm thanh. Ý tưởng ngoài yêu cầu cần khung mẫu đã chỉnh và quyết định của Dũng.

| Template | Dấu hiệu đã quan sát | Cách dùng |
|---|---|---|
| `accumulate` | Cụm sans đậm, căn giữa ở phần trên hình. Dũng chọn cách ghép từng từ. [Pin 586593920264284240](https://www.pinterest.com/pin/586593920264284240/) | Khóa trước bề rộng cả dòng. Từ nào đến thì hiện từ đó; các từ trước đứng yên đến cuối cụm. |
| `focus` | Trong “best FINANCIAL decision”, từ chính lớn có màu, từ phụ ôm quanh. [Pin 1035898351818109669](https://www.pinterest.com/pin/1035898351818109669/) | Dành cho hook hoặc một con số có nghĩa. Đặt phần dẫn ngay trên từ chính, mở dần nét chữ chính theo chiều ngang. |
| `editorial` | Ở 20,63 giây, “your interest becomes” nhỏ phía trên “visible”. Ở 26,10 giây, “a far more” nằm gọn trên B-roll. [Pin 960603795541357312](https://www.pinterest.com/pin/960603795541357312/) | Dùng cặp dòng cùng mép trái hoặc chỉ một dòng ngắn. Cho chữ trượt nhẹ và lấy nét theo lời, dành khoảng trống cho cảnh quay. |

## Dựng lại

[Ba preset](assets/templates.json) quy định bố cục và biên độ chuyển động trên khung 1080 × 1920. Cỡ chữ, khoảng cách và graph là lựa chọn triển khai của Studio. Các quan sát từ pin chỉ xác định thứ bậc chữ và cách bố trí. Màu, chữ, font và mốc thời gian do từng job truyền vào.

Chạy từ gốc workspace, thay đường dẫn đầu vào và đầu ra bằng file của job:

```powershell
python -X utf8 shared-skills/pinterest-video-type/scripts/compose.py timeline.json captions.ass
```

JSON đầu vào gồm `fps`, `fonts` (đường dẫn TTF theo vai `display`, `body`, `support`), `phrases`. Mỗi câu có `template`, `y` (tâm dòng đầu), `end` (giây), `rows`. Mỗi dòng có `role`, `color` (RGB dạng #RRGGBB), `words` (cặp giây bắt đầu, chữ). Có thể đặt `size` và `outline` theo dòng, `gap` và `left` theo cụm. Xem [ví dụ ba mẫu](assets/example.json). Thay font trong ví dụ bằng đường dẫn thật. Nạp ASS vào FFmpeg/libass với `fontsdir` trỏ đến thư mục chứa các font đó. Kiểm các khung trước, trong và sau từ nhấn ở kích thước điện thoại.
