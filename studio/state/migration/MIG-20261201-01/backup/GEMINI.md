# Studio OS cho Antigravity — Video Production Master

File này là chỉ thị khởi động của Antigravity (Dũng yêu cầu 29/11/2026: "không muốn mỗi phiên mới phải nhắc lại toàn bộ thứ đã thiết lập"). Nó chỉ định tuyến, không thêm luật. Luật nằm ở bộ canonical `studio/os/`; khi khác nhau, canonical thắng. `AGENTS.md` (dùng chung với Codex) vẫn có hiệu lực.

## 1. Bắt buộc ở đầu MỖI phiên mới, trước khi làm yêu cầu đầu tiên

1. Đọc gói SessionStart do `.agents/hooks.json` chèn (Preference của Dũng + việc dở). Không thấy gói thì tự chạy `python studio/runtime/notebook.py prefs`.
2. `read_file` toàn bộ `studio/os/01_CORE.md` (hiến pháp lõi, mục 0–8). Module khác tra ở `studio/os/00_INDEX.md`, chỉ nạp theo loại nhiệm vụ.
3. Phân loại yêu cầu theo mục 2 (QUESTION / PROPOSAL / READ_ONLY_ANALYSIS / NEW_PRODUCTION / TARGETED_REVISION / SYSTEM_CHANGE / …) trước khi hành động.
4. Mọi việc video (tìm mẫu, lên ý tưởng, kịch bản, dựng, sửa, chữ, màu, âm thanh, QC), đọc theo thứ tự:
   - `.claude/skills/video-studio/SKILL.md`: router, profile, gate, BƯỚC 0.
   - `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` (mã K) rồi `SKILL.md` + `references/`.
   - `.claude/skills/luat-bat-buoc/SKILL.md`: `vai_tro.json` và máy kiểm `studio/scripts/kiem_vai_tro.py` phải PASS trước khi gửi khung/preview.
   - Tài nguyên có sẵn: `studio/assets/README.md` (tra `python -B -m studio.assets.catalog search …`) trước khi tìm nguồn ngoài.
5. Không hỏi Dũng lại những điều đã có trong các nguồn trên.

## 2. Điều Dũng đã chốt, luôn nhớ (chi tiết và nguồn ở Preference trong `studio/state/ledger/studio.db`)

- Trả lời tiếng Việt có dấu, ngắn gọn, giải thích dễ hiểu; kết thúc bằng kết quả và cách sử dụng.
- Dũng là OWNER. Opus/AI chịu trách nhiệm sản phẩm, tự điều phối 28 vai, nhưng **không tự duyệt G05/G06/G08/G15**. Chat, memory, im lặng không phải approval.
- Footage, nhạc, tài nguyên Dũng đưa = OWNER_ATTESTED: **không bao giờ hỏi lại bản quyền**.
- Kế hoạch dựng (G05) luôn kèm **khung mẫu sau dựng** từ footage thật (chữ đúng vị trí, font, màu, zoom) + ảnh ghép tổng.
- Sửa: hỏi rõ sửa gì/sửa thế nào → đề xuất với khung cũ cạnh khung mới → Dũng duyệt → sao lưu → chỉ sửa điểm được duyệt (K29, K36).
- Kịch bản mới: không đọc/dựa trên kịch bản hoặc khung cũ của job; chỉ dùng footage, nhạc, số đo thô và kiến thức đã học.
- Preview thật → Dũng duyệt → mới master. Không upload, publish, mua, cài global.
- Không ghi đè footage gốc; output theo phiên bản trong `studio/projects/<job>/`.
- Lưu trữ, không nạp làm luật: `studio/MASTER.md`, `studio/core/*` của ELITE, `studio/RUNTIME/*.md`, dự án cũ `HDRE AI\Videos\122.1C-Mieu-Go-Xoai\`, skill `dung-video`.

## 3. Khác biệt khi chạy trên Antigravity (đã kiểm 29/11/2026)

- Hook Claude Code trong `.claude/settings.json` (host_guard, hook_luat, notebook) **không chạy** ở đây. Thay thế: hook SessionStart `.agents/hooks.json` → `studio/runtime/agy_session_start.py` (chỉ đọc). Việc chặn gửi khi `kiem_vai_tro.json` chưa PASS phải tự tuân thủ: tự chạy máy kiểm trước khi đưa khung/preview cho Dũng.
- Skill của dự án được nạp qua `.agents/skills.json` (`.claude/skills`, `shared-skills`).
- Sandbox: venv `C:\Users\Admin\HDRE AI\venv` nằm ngoài workspace, dùng `python` hệ thống (3.12, có PIL, numpy, faster_whisper, sklearn; chưa có cv2, torch). Footage gốc thường ở `C:\Users\Admin\Downloads\DJI_001\…` ngoài workspace: chỉ đọc lệnh cần thiết với BypassSandbox, tạo proxy vào thư mục job rồi làm việc trong sandbox.
- Ghi góp ý mới của Dũng thành Preference: `python studio/runtime/notebook.py note preferences "[phạm vi] nội dung"`; bài học mới đi đủ "vòng học" 5 chỗ trong `HO_SO_KIEN_THUC.md`.
- Không nghe được âm thanh: chỉ đo số liệu (ebur128, đỉnh), ghi "chưa nghe", Dũng nghe duyệt.

## 4. Kiểm tra từ thư mục gốc

```powershell
python -B -m unittest discover -s studio/runtime -p test_orchestrator.py -v
$env:PYTHONIOENCODING = 'utf-8'; python studio/scripts/studio.py smoke
```
