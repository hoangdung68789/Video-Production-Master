# Kiến thức đã kiểm (Tri thức, không phải luật)

> Chuyển nguyên văn từ mục "Kiến thức đã kiểm" của MEMORY.md cũ (MIG-20261129-02, D1, 29/11/2026; bản gốc ở `studio/state/migration/MIG-20261129-02/backup/MEMORY.md`). Tri thức tham khảo: nếu khác bộ canonical `studio/os/` thì canonical thắng. Số đo cũ: kiểm lại trên footage thật trước khi dùng cho job mới.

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
  | Pop/POP 3 APPEAR 1.wav | 0,013 |
  | Âm Lấp Lánh – Sparkle Ding/Ding Sparkle.wav | 0,117 |
  | Chuông Thông Báo – Ding Notification | 0,14 |
- **Lời 0069 (122.1C):** ASR (Whisper) lệch sớm ~0,12 s so với khởi âm thật. Tiếng trong clip MP4 to hơn a0069.wav ~5 dB, nên ngưỡng RMS đo trên clip. "Và giá" dính liền, không tách được. "Chưa hết đâu" không có trong lời. Mép cắt và RMS ở `work/G05/rev2/plan_rev2.json` → `mep_loi_rms_db`.
- **Màu footage 122.1C:** tông ấm trung vị RGB 228,188,145. Xanh ngọc thật trong nhà rất ít (260 điểm ảnh).
- **Môi trường:**
  - Python venv: `C:\Users\Admin\HDRE AI\venv\Scripts\python.exe` (có PIL, numpy, cv2, fontTools).
  - Chạy từ Git Bash cần `PYTHONIOENCODING=utf-8`.
  - ffmpeg tổng tối đa 4 luồng (giữ CPU < 70%).
- **Hook host_guard:** chặn lệnh Bash có chuỗi `~/.claude/projects`, kể cả lệnh chỉ đọc → dùng công cụ Read. Memory tích hợp của Claude Code vì vậy không ghi được, nên dùng file này.
- **Claude không nghe được âm thanh:** chỉ đo LUFS và đỉnh; Dũng nghe duyệt.
