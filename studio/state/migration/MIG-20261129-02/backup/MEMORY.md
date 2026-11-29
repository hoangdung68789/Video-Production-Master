# MEMORY — điều AI đã học và việc đang dở (tự nạp mỗi phiên qua CLAUDE.md)

Luật ghi nhớ:
- Cuối mỗi lượt có điều mới học (Dũng góp ý, sửa sai, kiến thức đã kiểm, việc dở), cập nhật file này **trước** khi trả lời xong.
- Mỗi dòng 1 điều, ghi ngày. Sai thì sửa hoặc xoá, không để 2 dòng mâu thuẫn.
- Chi tiết dài để ở file nguồn; dòng ở đây chỉ trỏ tới nguồn.
- Không chép lại những gì `CLAUDE.md` đã có.

## Góp ý của Dũng (luật bắt buộc)
- 28/11 — Không hỏi lại bản quyền hay quyền sử dụng tài nguyên Dũng đưa vào job.
- 28/11 — Kế hoạch G05 luôn kèm khung mẫu cắt từ footage thật (hoặc từ chính bản dựng mẫu).
- 28/11 — **Khung mẫu phải là khung "sau khi dựng"**: có chữ, vị trí, khung cắt và zoom như video thật. Khung footage thô chưa có chữ là chưa đủ. Kịch bản dựng nào cũng gửi kèm loại khung này.
- 28/11 — Chỉ nhấn mạnh ở khoảnh khắc nổi bật. Mọi vai (cắt, chữ, chuyển động, SFX, nhạc) cùng phục vụ một cảm xúc của nội dung, không làm hiệu ứng kiểu AI rập khuôn.
- 28/11 — Riser hoặc SFX hồi hộp **chỉ dùng ở mở đầu video**. Không dùng giữa video: đã bị chê ở giây 16–17.
- 28/11 — Typography không được "thô, cứng". Mỗi font một vai, ưu tiên sáng tạo và hài hoà, học từ Pinterest trước khi dựng. Luật ở skill `hoang-dung-bds-video-doc` mục 3a.
- 28/11 — Màu chữ không khoá cứng "1 trắng + 1 nhấn": màu theo vai, đo từ footage. Luật ở skill mục 3, bảng màu ở `KE_HOACH_rev2.md`.
- 28/11 — Âm thanh (nhạc và SFX) là lớp cảm xúc bắt buộc; mỗi tiếng có lý do và gắn với hình. Luật ở skill mục 3b.
- 28/11 — Dũng muốn AI nhớ mọi điều đã học, không quên việc → chính là file này.
- 29/11 — Dũng muốn kiến thức đã học **luôn được AI và sub-agent thực thi** → hồ sơ `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` (K01–K29), hook `hook_luat.py agent` chèn hồ sơ vào prompt sub-agent, mã kiểm mới MAU6/ICON1/NHAN1. Dũng thấy 5 agent riêng có trí nhớ là phiền → chốt **một nguồn chung**: `CLAUDE.md` nạp `@MEMORY.md` + `@…/HO_SO_KIEN_THUC.md`, phiên chính và sub-agent cùng đọc (Explore/Plan/web-fetch bỏ qua CLAUDE.md → hook agent chèn thay). Làm trong worktree `pinterest-typography-video-de8759`, đã gộp vào bản chính 29/11 (chưa commit).
- 29/11 — Học Pinterest đợt 2 (phụ đề, màu, motion, icon, phối hợp vai): nguồn `references/nguon-pinterest-caption-mau-motion-2026-11-28.md`, luật ở skill §3d, mã K13, K16–K22.
- 29/11 — Dũng yêu cầu học thêm và tìm tài nguyên cho 28 vai → đợt 3: K30–K35 (quay phim R05, chương phòng R02, whip có động cơ R10, xuất R24 mã XUAT1, độ to R22), bản đồ tài nguyên `references/tai-nguyen-28-vai.md`. Còn thiếu: icon bản đồ, room tone, công cụ lọc ồn, chuẩn chính thức Reels/TikTok; R11 chưa có bài học.
- 29/11 — Dũng chọn "Lucide + BigSoundBank" → đã tải: `lucide-static` 1.83.0 trong `toolkit/`; room tone CC0 `studio/assets/ngoai/bigsoundbank/0080_…mp3` (MP3 vì WAV bị 403; −27,1 LUFS, LRA 14,1 → **chờ Dũng nghe**). Nguồn, sha256 ở `studio/assets/ngoai/README.md`. Icon chưa dựng thử trong Remotion.
- 29/11 — Video thử icon động 5 s (Dũng rút từ 10 s): `work/poc_icon/icon_thu_5s.mp4`, nguồn `toolkit/poc-icon/index.jsx` + `nen_0054.py` (che biển 150/150 khung). Máy kiểm PASS, **chờ Dũng xem**. Dũng duyệt champagne + xanh trời **chỉ cho bản thử**, chưa cho kb60. Bài học soát mắt: icon/chữ xanh trời chìm vào nền trời 0054 (dải sáng 190–210) → icon đặt trên đĩa kính tối, chữ dùng ngà. Kho nhạc trong catalog không còn trên đĩa → dùng `nhạc nền.mp4` của job.
- 28/11 — Dũng mệt vì phải nhắc lại màu/typography → có **lệnh bắt buộc `/luat-bat-buoc`** cho MỌI vai (skill `.claude/skills/luat-bat-buoc`, máy kiểm `studio/scripts/kiem_vai_tro.py`, hook `studio/scripts/hook_luat.py`). Hook UserPromptSubmit chèn quy trình; hook SendUserFile chặn gửi ảnh/video trong `work/` khi `kiem_vai_tro.json` chưa PASS (đã chặn thật 28/11). Luật mới Dũng dạy → thêm cả mã kiểm + test trong `tu_kiem`.
  - 29/11 đã sửa khung `kb60/khung_dung` theo đủ 30 lỗi → **CHO_DUYET, 0 lỗi** (bản cũ ở `kb60/_saoluu_20261129-0002/`). `khung_sau_dung.py` nay là **một nguồn**: cùng danh sách SC vừa vẽ vừa sinh `vai_tro.json`, cuối script tự chạy máy kiểm.
  - Màu đo từ footage (k-means): champagne #E4C59C cho giá trị/sang trọng/cơ hội/tự hào/mời gọi; xanh trời #A0C7E9 cho yên tâm/tiện lợi/rộng rãi/tiện nghi; ngà #F7F2E8 cho giọng chính → **chờ Dũng duyệt 2 màu nhấn**. Bỏ font script (chữ nhấn đều >1 từ). Nhãn Poppins Medium trên viên kính tối; lớp tối thích ứng theo độ sáng đo.
  - Đo 29/11: mặt người dẫn 0054 ở 57,8–65 % chiều cao (Haar) → phụ đề 0054 đặt 50 %, trên đầu. Mặt 0069 ở 43–57 %. Gần như mọi khung có dải chữ sáng 150–210/255.
  - Biển đỏ nhỏ trên cửa trắng 0029 (gốc 1728×3072): t=2 x1245–1300 y2750–2795; t=4 x755–795 y2540–2570. "Bảng xanh" ghi ở G02 nhìn gốc chỉ là mái che sọc, không chữ → chờ Dũng xác nhận. Video thật phải bám chuyển động (G07).
  - Luật mới CHU9 (chữ/viên không chạm nhau, cách ≥8 px): mắt bắt dấu hỏi "TỶ" đè viên nhãn, máy bắt thêm 3 chỗ. Máy kiểm chưa đo t_hien so với lời cho khung tĩnh (chưa có mốc từ "6").
  - 29/11 sau khi gộp máy kiểm mới (MAU6/ICON1/NHAN1): khung kb60 (kiểm trên bản sao) **FAIL 2 lỗi NHAN1** — cảnh 06 và 10 là khoảnh khắc nhấn nhưng chỉ có 1 vai; cần thêm icon hoặc SFX (K21). Chưa sửa, chờ Dũng.
- 28/11 (lần 4, Dũng khen "cải thiện rất tốt" nhưng chưa dừng):
  - Lời: cắt khoảng lặng, chỗ vấp, chỗ lặp (lặp ≥3 lần trong một cảnh là lỗi). Mở đầu bỏ từ "và". Cắt khoảng lặng dài sau "để lại bình luận cho em" (~27 s).
  - Phụ đề cũng cần typography, animation và SFX ở ý quan trọng, không chỉ hộp màu.
  - Hook không được hiện sớm hơn lời nói.
  - Màu đừng khoá cứng, sáng tạo hơn theo cảm xúc từng cảnh.
  - Chữ nhãn mảnh (Poppins Light, ngà mờ) ở dải trên bị mờ trên nền sáng → phải có phương pháp xử lý, không chỉ thêm lớp tối nhẹ.
  - Nếu "chưa hết đâu" có trong lời thoại thì dùng lời thật, kèm SFX nhấn.
  - Luôn soát tổng thể xem video có thiếu ý so với lời thoại gốc không.
  - Đã làm xong lần 4 (28/11); luật ghi vào skill mục 3c.
- 28/11 (lần 5, Dũng chê lần 4) — **Sửa đúng điểm được yêu cầu, giữ nguyên mọi phần khác.** Lần 4 AI tự làm lại toàn bộ và không hỏi trước. Từ nay:
  - trước khi sửa, liệt kê việc sẽ đổi theo từng góp ý và hỏi Dũng;
  - không tự đổi phần Dũng không nhắc tới (bố cục, cảnh, màu, kiểu chữ toàn bài);
  - sao lưu bản cũ (video, script) trước khi dựng lại.
- 28/11 (lần 5) — Dũng yêu cầu khôi phục bản lần 3 (bản lần 4 sao lưu ở `work/G05/rev2/_saoluu_lan4/`). Dũng **không thích màu xanh ngọc #2EE6C5** và kiểu phụ đề hiện tại → đổi màu, font, kiểu phụ đề; đưa phương án cho Dũng chọn trước khi dựng.
  - Đã khôi phục lần 3 (33,07 s, −18,1 LUFS, đỉnh −1,5 dBFS). Script lấy lại từ lịch sử phiên (Dũng cho phép đọc). Mã G05 hiện là `ddcb400498a0`, khác mã cũ `53204d18cdc4`, chưa rõ lý do; READINESS chưa cập nhật.
  - Yêu cầu mới: video dài ~60 s; bỏ cảnh "Cảm ơn anh chị" (người dẫn, cuối video).
  - Kịch bản 60 s đã viết, **chờ Dũng duyệt**, chưa dựng: `work/G05/kb60/KICH_BAN_60s.md`, khung mẫu `khung_kb60.jpg`. Sau khi duyệt mới đưa phương án màu, font, phụ đề.
- 28/11 — Kiến thức: clip 0054 (người dẫn ở hẻm) có 10,8 s lời mà lần 3 chưa dùng.
  - Lời nghe bằng large-v3: hẻm 8 m thông, xây mới 5 tầng "44", Lê Văn Quới, chợ Gò Xoài, giá. Dũng xác nhận ("chính xác"): 4×14, Lê Văn Quới, chợ Gò Xoài, "trục đường", 6 tỷ.
  - Mốc từ: "Giá" 9,62; "thôi" kết thúc 11,10; "Anh chị cùng em…" 11,12–12,60.
  - 0056 (đi từ cổng vào nhà) dùng được từ 1,5 s, không cần che mờ. Dũng **bỏ cảnh này** (28/11), thay bằng phòng khách tầng lửng 0039 3,5–7,8. Kịch bản còn khoảng 55 s.
  - Che biển "122/1" ở 0054: nội suy tuyến tính trượt khỏi biển. Cách đúng là so khớp mẫu đa tỉ lệ (0,7–1,1) trong dải hàng gốc 1550–1820, xem `kb60/khung_sau_dung.py`.
  - Khung mẫu có chữ: `work/G05/kb60/khung_dung/tong_hop.jpg`. Màu, font, phụ đề trong khung là bản tạm (ngà + champagne, không xanh ngọc).

- 29/11 — Dũng yêu cầu kịch bản 60 s **mới** và chê AI đã nạp `kb60/KICH_BAN_60s.md`: "tôi không yêu cầu nạp kịch bản kb60 hiện có". Từ nay yêu cầu lập kịch bản mới thì **không đọc, không dựa trên kịch bản/khung cũ** của job, chỉ dùng footage, nhạc, số đo thô và kiến thức đã học (hồ sơ K). Kịch bản mới ở `work/G05/kb_moi_60s/`.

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

## Việc đang dở
- 29/11 — Codex rà soát trước dựng theo yêu cầu Dũng: đọc MEMORY, Studio OS O01–O11, MASTER, router, Continuity, luật bắt buộc, hồ sơ K01–K36 và các nguồn bài học. Đọc ledger bằng SQLite read-only: rev2 chỉ ghi G01–G04, 21 artifact khớp SHA-256; chưa có event duyệt G05. Thư mục nguồn có 16 MP4 DJI + `nhạc nền.mp4`; chưa chỉnh hoặc render video trong lượt rà soát này.
- 29/11 — Cảnh báo khi resume 122.1C: `control/G01/rev2/brief.json` và `control/G05/rev2/owner_answers.json` còn quyết định cũ (hỏi lại quyền nhạc, giới hạn 2 màu, xanh ngọc #2EE6C5); áp dụng góp ý mới trong MEMORY và K14–K18/K36. Các mã G05 ghi bên dưới là lịch sử, không dùng làm approval hiện tại. Báo cáo capability/hook/model của Claude từ phiên cũ không chứng minh đã hoạt động trong Codex.
- **Job A5 `122.1C-mieu-go-xoai-elite`, rev2, cổng G05:** chờ Dũng gõ `DUYỆT G05 00428d0a8763` hoặc yêu cầu sửa (28/11, sau lần 4).
  - Mẫu động: `work/G05/rev2/mau_dong/mau_nhan_manh.mp4` (27,50 s, −17,7 LUFS, đỉnh thật −1,1 dBFS).
  - Thứ tự chạy: `plan_rev2.py` → `e_mau_dong.py` → `d_khung_mau.py`.
  - Khung mẫu: `work/G05/rev2/khung_mau/tong_hop.jpg`.
  - Đổi bất kỳ artifact nào thì tính lại mã: chạy `cd studio && PYTHONIOENCODING=utf-8 python runtime/a5_controller.py code G05 projects/122.1C-mieu-go-xoai-elite/control/G05/rev2/record.json`, rồi sửa mã trong `studio/state/activation/READINESS.md`.
  - Còn mở: Dũng nghe mép cắt 22,18 s và 24,68 s, mức SFX sparkle/pop; chưa che mờ 0029; chưa chỉnh màu; `c_verify.py` chưa chạy lại cho timeline lần 4.
- **Bước sau G05:** G06 Method Lock → G07 PoC → G08 Prototype (Dũng duyệt). Không tự duyệt các cổng G05, G06, G08, G15.
