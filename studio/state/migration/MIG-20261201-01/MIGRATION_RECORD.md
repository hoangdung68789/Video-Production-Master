# MIGRATION RECORD — Tích hợp Studio OS riêng cho Antigravity (`MIG-20261201-01`)

> Hồ sơ kỹ thuật ngoài bộ canonical (mục 19.5). Không nạp vào context hàng phiên.

## 1. Định danh & Phạm vi

| Trường | Giá trị |
|---|---|
| Mã kế hoạch | `MIG-20261201-01` |
| Ngày thực thi | `2026-12-01` |
| Nền tảng / Model điều hành | Google Antigravity (Windows 11, sandbox PowerShell, Python 3.12.10) · Gemini 4 Neon (High) |
| Phê duyệt của OWNER | *"ok thực hiện gói tích hợp, tuy nhiên tôi muốn việc này chỉ dành riêng cho antigravity, không xâm phạm đến claude hoặc codex"* (01/12/2026 21:34 +07:00) |
| Bộ canonical đang dùng | `studio/os/`, `MANIFEST.json` sha256 `2856d0e6a0df53eb0732ff7f927d14fc1c38ab9e5a0c75b5a9adbea4a114a637` (**giữ nguyên 100%, không ghi đè**) |
| Store dùng chung | `studio/state/ledger/studio.db` (**giữ nguyên schema**) |
| Nguồn bộ cài đối chiếu | `C:\Users\Admin\Downloads\VIDEO_PRODUCTION_MASTER_ANTIGRAVITY_STUDIO_OS_SETUP.md` (xác minh khớp 25/25 payload SHA-256) |

## 2. Backup & Khả năng Rollback (`studio/state/migration/MIG-20261201-01/backup/`)

| File backup | SHA-256 (bytes) |
|---|---|
| `GEMINI.md` | `2e4f1f3e3a1a05595d52ad23729e296d316bc5224537e731082a412f02edea66` |
| `.agents/hooks.json` | `8348412bf3276f75876e5b68931b8491135d50aec1d4ad179be3d95172fdea54` |
| `.agents/skills.json` | `f8462b3b711ed9fc77bf30285b13acd0a8870934f767fc38b9923e1e399b0d06` |
| `studio/runtime/agy_session_start.py` | `2862f2c2c64a1ed482781faf105fc35a77883f97176be20e22779cd40f893f84` |
| `studio.db.bak` (`PRAGMA integrity_check`: `ok`) | `e3de7ae9544d0032c285f8e4bd0f56f6634af7ed035040a6e764f7c35076333c` |

- **Rollback:** khôi phục 4 file trên theo `backup/MANIFEST.sha256` và xóa thư mục `studio/runtime/antigravity/`, `antigravity_host_registry.json`, `implementation/`. Không chạm tới file của Claude/Codex.

## 3. File tạo mới & cập nhật (chỉ phạm vi Antigravity)

| Đường dẫn | Hành động | SHA-256 (12 hex) | Vai trò |
|---|---|---|---|
| `studio/state/migration/MIG-20261201-01/implementation/PROFESSIONAL_EXECUTION_SESSION_CONTINUITY.md` | Tạo mới (G.23) | `b849bdecb3b0` | Đặc tả thực thi & continuity (LF sha256 khớp tuyệt đối) |
| `studio/state/migration/MIG-20261201-01/implementation/ANTIGRAVITY_HOST_PROFILE.md` | Tạo mới (G.25) | `3c6d587ba495` | Host mapping Antigravity (LF sha256 khớp tuyệt đối) |
| `studio/state/migration/MIG-20261201-01/antigravity_host_registry.json` | Tạo mới | `64d926abfc34` | Mapping vai trò/model, route Lock Q2, vùng zero-touch và giới hạn nền tảng |
| `studio/runtime/antigravity/__init__.py` | Tạo mới | `11f7f113c20f` | Package adapter Antigravity (stdlib Python 3.12) |
| `studio/runtime/antigravity/common.py` | Tạo mới | `9337729754b2` | Đọc stdin camelCase, normalize/resolve path, log redacted, `connect_ro` |
| `studio/runtime/antigravity/session_start.py` | Tạo mới | `7183901a4491` | Hook `SessionStart` đọc trực tiếp từ `studio.db?mode=ro` (sửa lỗi mất event `#140`) |
| `studio/runtime/antigravity/host_guard.py` | Tạo mới | `987b9686745d` | Hook `PreToolUse` (`write_file\|edit_file\|run_command`): 2 tầng bảo vệ + Recovery + Multi-AI Lease |
| `studio/runtime/antigravity/subagent_guard.py` | Tạo mới | `e3e02c1a74dc` | Hook `PreToolUse` (`invoke_subagent`): tự chèn `HO_SO_KIEN_THUC.md` + `prefs` qua `overwrite` |
| `studio/runtime/antigravity/lifecycle.py` | Tạo mới | `393f5252b80f` | Hook `PreInvocation` nhắc `/luat-bat-buoc` + `Stop` Continuous Checkpoint |
| `studio/runtime/antigravity/transcript_bridge.py` | Tạo mới | `75c4630c44af` | Xác minh `DUYỆT <gate> <12-hex>` từ transcript Antigravity |
| `studio/runtime/antigravity/context_packet.py` | Tạo mới | `8faf85a1fd71` | Dynamic Context Compiler (kiểm hash `MANIFEST.json` + `role_packet` từ `studio.db`) |
| `studio/runtime/antigravity/cli.py` | Tạo mới | `95428ccc8bc8` | CLI đầu mối (`doctor-agy`, `preflight`, `packet`, `check-video`, `handoff`, `checkpoint`) |
| `studio/runtime/antigravity/test_antigravity.py` | Tạo mới | `f63e6956a21a` | 12 unit & negative tests chạy sạch trong sandbox |
| `studio/runtime/agy_session_start.py` | Cập nhật | `0c75e68e8c70` | Wrapper tương thích ngược gọi `antigravity.session_start.main()` |
| `.agents/hooks.json` | Cập nhật | `bf22f1ab2a6d` | Đăng ký 4 hook (`SessionStart`, `PreInvocation`, `PreToolUse`, `Stop`) |
| `GEMINI.md` | Cập nhật | `fc1e96ffcc15` | Tinh gọn chỉ giữ quy trình, ranh giới zero-touch và lệnh đặc thù Antigravity |

## 4. Xác nhận Zero-touch Claude & Codex (`git status -s`)

Kiểm tra thực tế sau triển khai: **0 thay đổi** trên toàn bộ:
- `CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, `.claude/**`
- `studio/os/**`
- `studio/runtime/{notebook,knowledge,host_guard,bridge,studio_runtime,orchestrator,a5_controller,professional_gate,expert_gate,learning_gate}.py` và toàn bộ `test_*.py` hiện hữu
- `studio/scripts/*`, `studio/assets/*`, `studio/projects/*`, `studio/core/*`, `studio/state/backup/*`, `studio/state/migration/MIG-20261129-02/*`, `studio/state/migration/TC-20261129-03/*`
- 125 file ở trạng thái `D` tại `studio/knowledge/validation/bds-246-2-duong-so-8/antigravity/` giữ nguyên trạng.
