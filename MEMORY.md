# MEMORY — điều AI đã học và việc đang dở (tự nạp mỗi phiên qua CLAUDE.md)

Luật ghi nhớ:
- Cuối mỗi lượt có điều mới học (Dũng góp ý, sửa sai, kiến thức đã kiểm, việc dở), cập nhật file này **trước** khi trả lời xong.
- Mỗi dòng 1 điều, ghi ngày. Sai thì sửa hoặc xoá, không để 2 dòng mâu thuẫn.
- Chi tiết dài để ở file nguồn; dòng ở đây chỉ trỏ tới nguồn.
- Không chép lại những gì `CLAUDE.md` đã có.

## Góp ý của Dũng (luật bắt buộc)
- 28/11 — Không hỏi lại bản quyền hay quyền sử dụng tài nguyên Dũng đưa vào job.
- 28/11 — Kế hoạch G05 luôn kèm khung mẫu cắt từ footage thật (hoặc từ chính bản dựng mẫu).
- 28/11 — Chỉ nhấn mạnh ở khoảnh khắc nổi bật. Mọi vai (cắt, chữ, chuyển động, SFX, nhạc) cùng phục vụ một cảm xúc của nội dung, không làm hiệu ứng kiểu AI rập khuôn.
- 28/11 — Riser hoặc SFX hồi hộp **chỉ dùng ở mở đầu video**. Không dùng giữa video: đã bị chê ở giây 16–17.
- 28/11 — Typography không được "thô, cứng". Mỗi font một vai, ưu tiên sáng tạo và hài hoà, học từ Pinterest trước khi dựng. Luật ở skill `hoang-dung-bds-video-doc` mục 3a.
- 28/11 — Màu chữ không khoá cứng "1 trắng + 1 nhấn": màu theo vai, đo từ footage. Luật ở skill mục 3, bảng màu ở `KE_HOACH_rev2.md`.
- 28/11 — Âm thanh (nhạc và SFX) là lớp cảm xúc bắt buộc; mỗi tiếng có lý do và gắn với hình. Luật ở skill mục 3b.
- 28/11 — Dũng muốn AI nhớ mọi điều đã học, không quên việc → chính là file này.
- 28/11 (lần 4, Dũng khen "cải thiện rất tốt" nhưng chưa dừng):
  - Lời: cắt khoảng lặng, chỗ vấp, chỗ lặp (lặp ≥3 lần trong một cảnh là lỗi). Mở đầu bỏ từ "và". Cắt khoảng lặng dài sau "để lại bình luận cho em" (~27 s).
  - Phụ đề cũng cần typography, animation và SFX ở ý quan trọng, không chỉ hộp màu.
  - Hook không được hiện sớm hơn lời nói.
  - Màu đừng khoá cứng, sáng tạo hơn theo cảm xúc từng cảnh.
  - Chữ nhãn mảnh (Poppins Light, ngà mờ) ở dải trên bị mờ trên nền sáng → phải có phương pháp xử lý, không chỉ thêm lớp tối nhẹ.
  - Nếu "chưa hết đâu" có trong lời thoại thì dùng lời thật, kèm SFX nhấn.
  - Luôn soát tổng thể xem video có thiếu ý so với lời thoại gốc không.

## Kiến thức đã kiểm (dùng lại được)
- **Font đủ dấu tiếng Việt:** kho `Tài nguyên edit/Fonts` có 189/777 font đủ 134 ký tự dấu (đã kiểm cmap bằng fontTools). Hệ đang dùng: Anton, SVN-Ivy Mode, HLT PF Champion Script Pro, FZ Poppins. Bảng mẫu ở `studio/projects/122.1C-mieu-go-xoai-elite/work/G05/rev2/typo/specimen.jpg`.
- **Nguồn Pinterest:** typography ở `shared-skills/hoang-dung-bds-video-doc/references/nguon-pinterest-typography-2026-11-28.md`; khung xương video BĐS ở `nguon-pinterest-2026-11-28.md`.
- **SFX:** kho `Tài nguyên edit/SOUNDEFFECT TAKING HEARD`. Đặt **đỉnh** của file (đo bằng argmax) trùng mốc hình. Đỉnh đã đo (giây):

  | File | Đỉnh |
  |---|---|
  | Riser.mp3 | 1,453 |
  | CASH REGISTER MONEY 1 | 0,227 |
  | WHOOSH CENTRE | 0,328 |
  | GLEAM SHINE 5 | 0,465 |
  | Action Whoosh Thud | 0,473 |
  | CLICK | 0,009 |

- **Màu footage 122.1C:** tông ấm trung vị RGB 228,188,145. Xanh ngọc thật trong nhà rất ít (260 điểm ảnh).
- **Môi trường:**
  - Python venv: `C:\Users\Admin\HDRE AI\venv\Scripts\python.exe` (có PIL, numpy, cv2, fontTools).
  - Chạy từ Git Bash cần `PYTHONIOENCODING=utf-8`.
  - ffmpeg tổng tối đa 4 luồng (giữ CPU < 70%).
- **Hook host_guard:** chặn lệnh Bash có chuỗi `~/.claude/projects`, kể cả lệnh chỉ đọc → dùng công cụ Read. Memory tích hợp của Claude Code vì vậy không ghi được, nên dùng file này.
- **Claude không nghe được âm thanh:** chỉ đo LUFS và đỉnh; Dũng nghe duyệt.

## Việc đang dở
- **Job A5 `122.1C-mieu-go-xoai-elite`, rev2, cổng G05:** chờ Dũng gõ `DUYỆT G05 53204d18cdc4` hoặc yêu cầu sửa (28/11).
  - Mẫu động: `work/G05/rev2/mau_dong/mau_nhan_manh.mp4` (−18,1 LUFS, đỉnh −1,5 dBFS).
  - Khung mẫu: `work/G05/rev2/khung_mau/tong_hop.jpg`.
  - Script dựng: `e_mau_dong.py`, sau đó chạy `d_khung_mau.py`.
  - Đổi bất kỳ artifact nào thì tính lại mã: chạy `cd studio && PYTHONIOENCODING=utf-8 python runtime/a5_controller.py code G05 projects/122.1C-mieu-go-xoai-elite/control/G05/rev2/record.json`, rồi sửa mã trong `studio/state/activation/READINESS.md`.
  - Còn mở: chữ "thôi!" màu champagne hơi nhạt trên tường sáng; chưa che mờ 0029; chưa chỉnh màu; cụm lời 25,53–26,79 s bị bỏ; phụ đề sửa theo ngữ cảnh cần nghe lại ở G08.
- **Bước sau G05:** G06 Method Lock → G07 PoC → G08 Prototype (Dũng duyệt). Không tự duyệt các cổng G05, G06, G08, G15.
