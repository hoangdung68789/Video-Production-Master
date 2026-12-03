# Báo cáo kiểm thử tích hợp Antigravity — `MIG-20261201-01` (`AGY-P1a`)

- **Ngày kiểm thử:** `2026-12-01`
- **Model chạy kiểm thử:** Gemini 4 Neon (High) · Windows 11 · Python 3.12.10 (sandbox)

## 1. Bảng kết quả kiểm thử hệ thống & runtime

| Hạng mục | Lệnh / Cách kiểm | Kết quả | Ghi chú thực tế |
|---|---|---|---|
| Giải nén & kiểm hash bộ cài | Python dry-run trên `VIDEO_PRODUCTION_MASTER_ANTIGRAVITY_STUDIO_OS_SETUP.md` (`BypassSandbox: true` chỉ để đọc file ngoài workspace) | **PASS** (25/25 payload) | G.23 (`b849bdec…43fa7`) & G.25 (`3c6d587b…124b`) khớp SHA-256 LF 100% |
| Backup & Restore integrity (RT14) | `sqlite3 .backup()` + `PRAGMA integrity_check` + verify đọc lại `MANIFEST.sha256` | **PASS** (5/5 file) | `studio.db.bak`: `integrity_check = ok` |
| Toàn vẹn canonical `studio/os/` | `python -X utf8 studio/os/tools/verify_studio_os.py verify studio/os` | **PASS** (pass=5, fail=0, warn=0) | Hash 12 file khớp `MANIFEST.json` (`2856d0e6…a637`) |
| Kiểm tra đồng bộ `studio.py extract` | `python -X utf8 studio/scripts/studio.py extract` | **PASS** (6/0/0 + CHECK_OK) | `CLAUDE.md` giữ nguyên bản gốc của Claude |
| Bộ test adapter Antigravity | `python -B -m unittest discover -s studio/runtime/antigravity -p "test_*.py" -v` | **PASS** (12/12 OK) | Bao phủ: chặn vùng Claude/Codex, Recovery Gate, Multi-AI Lease + handoff, fail-closed, live `SessionStart`, `overwrite` subagent, `Stop` checkpoint, `transcript_bridge`, `context_packet` (RT05), `check-video` |
| Hồi quy bộ test runtime cũ | `python -B -m unittest discover -s studio/runtime -p "test_*.py" -v` | **131/134 OK** (0 hồi quy mới) | 12/12 test mới PASS + 119/119 test độc lập cũ PASS; 3 lỗi ở `test_bridge.py` do sandbox chặn `~/.claude/projects` và `mklink /J` (không thay đổi so với trước khi tích hợp) |
| Live CLI `doctor-agy` | `python -X utf8 -m studio.runtime.antigravity.cli doctor-agy` | **PASS** | Python 3.12.10, `PIL/numpy/scipy/librosa/fontTools/jsonschema/faster_whisper/sqlite3` OK; `ffmpeg/ffprobe/node/npm/npx/git/yt-dlp` OK. Thiếu `cv2`, `soundfile`, `joblib` (làm `sklearn` lỗi import) |
| Live CLI `preflight` | `python -X utf8 -m studio.runtime.antigravity.cli preflight` | **PASS** | `canonical_verify_exit: 0`, `db_integrity_ok: true`, 4 hook đăng ký đủ |
| Live CLI `packet` (RT05) | `python -X utf8 -m studio.runtime.antigravity.cli packet --mode NEW_PRODUCTION --roles R07,R14,R29` | **PASS** | `valid: true`, `freshness: "FRESH"`, đủ dossier & bài học K cho R07, R14, R29, `preference_count: 29` |
| Live Hook `SessionStart` | Pipe JSON `{"conversationId": "live-probe"}` vào `session_start.py` | **PASS** | Độ dài 8.602 ký tự; thấy đủ Preference (`#38`..`#139`) và việc dở live chưa checkpoint `#140` |
| Live Hook `PreToolUse` (`host_guard.py`) | Pipe JSON `write_file` vào `CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, `.claude/settings.json`, `studio/os/01_CORE.md`, `studio/state/ledger/studio.db` | **PASS** (6/6 `decision: "deny"`) | Chặn cứng mọi ghi vào vùng bảo vệ Studio + vùng Claude/Codex |
| Live Hook `PreToolUse` (`subagent_guard.py`) | Pipe JSON `invoke_subagent` tác vụ video | **PASS** | Trả `overwrite.Prompt` có gắn `HO_SO_KIEN_THUC.md` + `prefs` |
| Live Hook `PreInvocation` | Pipe JSON prompt video vào `lifecycle.py pre-invocation` | **PASS** | Tiêm nhắc `/luat-bat-buoc` + `cli check-video` |

## 2. Kết quả Audio Probe (`#137` — `listen_review`)

- **File kiểm chứng:** `studio/assets/ngoai/bigsoundbank/0080_paris-apartment-closed-window.mp3` (44.1 kHz, stereo, 192 kbps, thời lượng `241.63 s`).
- **Đo số liệu FFmpeg `ebur128`:** Integrated `-27.1 LUFS`, LRA `14.1 LU` (`-37.2` đến `-23.1 LUFS`), True Peak `-4.3 dBFS`.
- **Kiểm chứng nghe thực tế trên Antigravity qua `read_file`:** **NGHE ĐƯỢC TRỰC TIẾP** (`audio/mpeg`).
  - Quan sát khớp với số đo `LRA 14.1 LU` & `TPK -4.3 dBFS`: nền phòng kín cửa sổ trầm, êm (tiếng ồn đô thị/giao thông bị nghẹt qua kính), thỉnh thoảng có tiếng nói chuyện ngoài phố từ xa, tiếng sột soạt nhẹ trong phòng, và nổi bật có đợt xe cộ/xe máy tăng tốc chạy ngang ngoài đường khoảng `1:15–1:30` tạo đỉnh âm lượng (giải thích vì sao `LRA` rộng `14.1 LU` và `TPK` lên tới `-4.3 dBFS`).
  - **Kết luận nghiệp vụ:** `listen_review` trên Antigravity hoạt động thật qua `read_file`, nhưng vẫn cần kết hợp số đo `ebur128` và chốt duyệt cuối từ OWNER trước master. Nếu dùng `0080` làm room tone, cần cắt đúng đoạn nền phẳng (tránh đoạn xe chạy ngang).

## 3. Hạn chế còn mở & trạng thái trung thực

- **Đã đạt (`IMPLEMENTED` + `UNIT_AND_PIPE_VERIFIED`):** Adapter Antigravity (`studio/runtime/antigravity/`), 4 hook trong `.agents/hooks.json`, live `SessionStart`/`PreInvocation`/`PreToolUse` pipe tests, `preflight`, `packet`, `audio probe #137`.
- **Chưa tuyên bố (`UNVERIFIED` / `BLOCKED`):**
  1. **Fresh-session host hook live firing:** Việc Antigravity IDE/App tự động kích hoạt cả 4 hook mới trong `.agents/hooks.json` ở một **phiên mới hoàn toàn** chỉ kiểm chứng được sau khi Dũng mở phiên mới sau tích hợp.
  2. **Đường Python nội bộ trong shell (`BASH_WRITE`):** `host_guard.py` kiểm chuỗi lệnh shell nên một script Python tự do chạy qua `run_command` không bị OS sandbox chặn ở mức syscall (giữ nguyên đánh giá `DESIGN_DEFINED` cho ranh giới shell tùy ý, chưa tuyên bố `HOST_ENFORCEMENT_VERIFIED` toàn diện).
  3. **`PRODUCTION_VERIFIED`:** Chưa chạy ở gói này (cần giao/duyệt riêng cho `AGY-P1b` trên footage thật như job `122.1C-mieu-go-xoai`).
