# Studio OS cho Antigravity — Adapter & Runtime riêng (MIG-20261201-01)

File này chỉ giữ cấu hình và vận hành **đặc thù cho Google Antigravity** (không thêm luật cạnh tranh với `studio/os/` và `AGENTS.md`). Luật canonical nằm tại `studio/os/01_CORE.md` (tra module ở `studio/os/00_INDEX.md`); khi khác nhau, `studio/os/` thắng.

## 1. Bắt buộc đầu phiên và khi nhận việc

1. Kiểm tra gói `SessionStart` do `.agents/hooks.json` nạp trực tiếp từ `studio/state/ledger/studio.db`. Nếu thiếu, chạy `python -X utf8 studio/runtime/notebook.py prefs` và `python -X utf8 -m studio.runtime.antigravity.cli preflight`.
2. `read_file` `studio/os/01_CORE.md` và nạp đúng module theo mục 3 của `studio/os/00_INDEX.md` (hoặc tạo manifest bằng `cli.py packet --mode <MODE> --roles <Rxx>`). Với production/continuity, tham chiếu `studio/state/migration/MIG-20261201-01/implementation/PROFESSIONAL_EXECUTION_SESSION_CONTINUITY.md` (G.23).
3. Phân loại yêu cầu theo mục 2 trước khi hành động; mặc định chỉ đọc. Không tự duyệt `G05/G06/G08/G15`.
4. Việc video: nạp `.claude/skills/video-studio/SKILL.md`, `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` + `SKILL.md`, `.claude/skills/luat-bat-buoc/SKILL.md`; tra kho `studio/assets/README.md` (`python -B -m studio.assets.catalog search ...`) trước khi tìm nguồn ngoài.

## 2. Ranh giới Zero-touch Claude & Codex + Ánh xạ vai trò

- **Không xâm phạm:** Antigravity tuyệt đối không sửa, xóa hay ghi đè `CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, `.claude/**`, `studio/os/**`, `studio/core/source/**`, `studio/state/backup/**`, `studio/state/migration/MIG-20261129-02/**`, `studio/state/migration/TC-20261129-03/**` và các script lõi của Claude/Codex trong `studio/runtime/`.
- **Ánh xạ vai trò/model (`studio/state/migration/MIG-20261201-01/antigravity_host_registry.json`):**
  - Lead / ECD: model điều hành do OWNER chọn (hiện là Gemini 4 Neon (High)).
  - Production / Engineering: `invoke_subagent` có quyền ghi trong staging (`studio/projects/<job>/work/`) theo `lease` hợp lệ.
  - Independent Reviewer: `invoke_subagent` chỉ đọc (`research` hoặc custom `EnableWriteTools: false`), hoặc nhờ Claude/Codex audit chéo read-only.
- **Một nguồn store duy nhất:** dùng chung `studio/state/ledger/studio.db` qua `notebook.py` và `knowledge.py`. Trước khi sửa bất kỳ job nào đang có lease, phải `handoff` fencing token.

## 3. Cơ chế Hook & Đặc thù nền tảng Antigravity

- **4 hook tại `.agents/hooks.json`** (gọi gói `studio/runtime/antigravity/`):
  - `SessionStart` → `session_start.py`: đọc **live** `studio.db?mode=ro` (Preference, việc dở chưa checkpoint, lease, recovery).
  - `PreInvocation` → `lifecycle.py pre-invocation`: nhắc `/luat-bat-buoc` + `check-video`, cảnh báo khi chưa recover hoặc đổi model.
  - `PreToolUse` (`write_file|edit_file|run_command`) → `host_guard.py`: chặn ghi vùng bảo vệ + vùng Claude/Codex, kiểm Context Recovery Gate và Multi-AI Lease Conflict (fail-closed).
  - `PreToolUse` (`invoke_subagent`) → `subagent_guard.py`: tự chèn hồ sơ `K01–K36` và `notebook.py prefs` qua `overwrite`.
  - `Stop` → `lifecycle.py stop`: **Continuous Checkpoint** tự động lưu checkpoint và render `studio/state/SESSION_NOTEBOOK.md` khi có sự kiện mới (bù cho việc Antigravity không có `PreCompact` native).
- **Skills:** nạp qua `.agents/skills.json` (`.claude/skills`, `shared-skills`).
- **Môi trường sandbox Windows:** dùng `python` hệ thống (3.12); `C:\Users\Admin\HDRE AI\venv` và `~/.claude/projects` nằm ngoài sandbox. Chỉ dùng `BypassSandbox: true` cho đúng lệnh đọc media ngoài workspace (vd `Downloads\DJI_001\`) rồi tạo proxy vào thư mục job.
- **Kiểm tra trước gửi sản phẩm video (thay `SendUserFile`):** chạy `python -X utf8 -m studio.runtime.antigravity.cli check-video <work_dir>` đảm bảo `kiem_vai_tro.json` PASS và mới hơn file ảnh/video trước khi gửi cho Dũng.

## 4. Lệnh nhanh cho Antigravity

```powershell
python -X utf8 -m studio.runtime.antigravity.cli doctor-agy
python -X utf8 -m studio.runtime.antigravity.cli preflight --session <conversationId>
python -X utf8 -m studio.runtime.antigravity.cli packet --mode NEW_PRODUCTION --roles R07,R14,R29
python -X utf8 -m studio.runtime.antigravity.cli check-video studio/projects/<job>/work
python -X utf8 -m studio.runtime.antigravity.cli handoff <task> --from claude --to antigravity
python -X utf8 -m studio.runtime.antigravity.cli checkpoint --session <conversationId>
python -B -m unittest discover -s studio/runtime/antigravity -p "test_*.py" -v
```
