# Báo cáo §11 sau cutover — MIG-20261129-02 (29/11/2026)

> Theo Q5 (Dũng chọn "theo khuyến nghị"): báo cáo §11 lập **sau** cutover. Chỉ ghi điều đã đo. Mục nào chưa làm thì ghi `UNASSESSED` hoặc `DESIGN_DEFINED`, không tô hồng. Hồ sơ kỹ thuật: `MIGRATION_RECORD.md`. Kế hoạch đã duyệt: `PLAN_MIG-20261129-02.md` (sha256 `e4a464fe4214…`).

## 1. Kết luận

- **Đã làm và kiểm:** pha (1) của mục 11, gồm hai phần:
  - **Cách ly legacy:** CLAUDE.md, router, AGENTS.md và mô tả skill trỏ `studio/os`. File ELITE gắn nhãn LƯU TRỮ.
  - **Bootstrap core memory/context:**
    - Sổ phiên 24 trường, 12 trigger, checkpoint và khôi phục 13 bước.
    - 28 Preference OWNER trong `studio.db`.
- **Kiểm định:**
  - 6 lệnh công cụ của installer: PASS.
  - Canary tĩnh 9/9.
  - 2 phiên `claude -p` mới nhận đúng hiến pháp mới.
  - 115 test runtime OK.
  - Smoke PASS, 1 N/A.
- **Chưa làm:** pha (2)–(5) của mục 11. Gồm: role registry/academy/competency, Font Designer lab, dynamic handoff và R&D, acceptance fixture và pilot. Mỗi pha cần Task Contract và approval riêng.
- **Không được tuyên bố:**
  - `HOST_ENFORCEMENT_VERIFIED`: PreCompact auto chưa kiểm.
  - `MEMORY_RECALL_VERIFIED`, `PRODUCTION_VERIFIED`.

## 2. Cấu hình đang active (đo 29/11)

| Thành phần | Giá trị | Bằng chứng |
|---|---|---|
| Entrypoint | `CLAUDE.md` 64 dòng, import `studio/os/01_CORE.md` + `HO_SO_KIEN_THUC.md` | bootstrap PASS 2/0/1 |
| Canonical | `studio/os/`, MANIFEST sha256 `2856d0e6…a637` | verify PASS 6/0/0 (có nguồn), 5/0/0 (tại chỗ) |
| Hook dự án | `.claude/settings.json`: host_guard (PreToolUse ghi), hook_luat (luật, chặn gửi file, chèn hồ sơ cho sub-agent), notebook (UserPromptSubmit, SessionStart, PreCompact, PostCompact, SubagentStart/Stop, Stop, SessionEnd) | `N0_host_hooks.md`: 9 loại hook chạy thật |
| Store | `studio/state/ledger/studio.db` (SQLite WAL, events append-only, checkpoint bất biến) | test RC, D1 |
| Host | Claude Code CLI 2.1.330. Bản của app desktop chưa xác minh | `claude --version` |
| Model / effort | `claude-opus-5-5` theo metadata transcript. **Effort không đọc được** từ metadata host, nên không ghi `xhigh` (mục 1: báo blocker, không tự đổi) | `sessions.effort` = NULL |

## 3. File cũ có thể gây xung đột và cách xử lý

- 16 file ELITE: `studio/MASTER.md`, 10 file `studio/core/*`, 5 file `studio/RUNTIME/*.md`. Gắn nhãn LƯU TRỮ tại chỗ, không xoá, không di chuyển (quyết định #13). Canary C5 PASS.
- Nguồn ELITE vẫn ở `studio/core/source/`. AI không được ghi vùng này; lệnh cho Dũng ở mục 9.
- `~/.claude/CLAUDE.md` (user, ngoài dự án) vẫn được nạp, nhưng không chứa luật ELITE. Chỉ đề xuất, không sửa (D3).
- 2 worktree `.claude/worktrees/*` ở commit `84e005a` vẫn mang CLAUDE.md, MEMORY.md, router **cũ**. Phiên mở trong worktree sẽ nạp luật ELITE. Chưa xử lý, chờ Dũng quyết.
- `control/G01/rev2/brief.json`, `control/G05/rev2/owner_answers.json` của job 122.1C còn quyết định cũ. Đã ghi vào `not_done` nhãn `UNVERIFIED_LEGACY` (#66–#69). Không sửa job.

## 4. Yêu cầu và thư mục OWNER bổ sung đã kiểm kê

Có 28 Preference trong store:
- 20 góp ý từ MEMORY.md cũ;
- 8 luật dự án từ CLAUDE.md cũ: `/luat-bat-buoc`, hồ sơ K, không ghi đè footage, không hỏi lại bản quyền, khung mẫu G05, preview trước master, A0–A6, nạp module theo profile.

Ngoài ra:
- Hồ sơ K01–K36 và skill `hoang-dung-bds-video-doc`: giữ là Tri thức.
- `studio/knowledge/KIEN_THUC_DA_KIEM.md`: 8 mục.
- Kho `studio/assets/`: giữ nguyên.

## 5. Role inventory, competency, SI01–20

| Mục | Trạng thái |
|---|---|
| R01–R28 | Có 28 thẻ trong `studio/AGENTS/Professional_Roles.md` (Tri thức) |
| Font Designer (Type Designer & Font Engineer) | Registry canonical ghi R29 là "đề xuất có điều kiện". Chưa có thẻ trong registry thật. `UNASSESSED`, chờ duyệt cơ cấu (mục 1) |
| Competency/gap dashboard | `UNASSESSED`. `A4_competency_method.json` cũ chỉ có technical evidence |
| SI01–20 mapping | `DESIGN_DEFINED` (mục 5.3–5.9, 13 trong D01). Chưa ánh xạ vào runtime |
| R&D envelope, curriculum theo job | Chưa đề xuất. Cần job thật để chọn (mục 5.7) |

## 6. Capabilities (theo `studio/core/capabilities.json`, smoke 29/11)

- READY: FFmpeg, Remotion, toolkit npm, yt-dlp, HyperFrames CLI.
- UNTESTED: HyperFrames render, Blender, Premiere/AE/Resolve.
- N/A: nghe audio. Claude không nghe được, chỉ đo số liệu.

## 7. Kiến trúc mới đã ánh xạ

- **Gate:** G01–G15 → luồng trạng thái mục 7 và nhánh mẫu thử 16.1. Bảng ở router `video-studio`. Không tạo gate mới.
- **Trạng thái khôi phục:** ánh xạ vào controller (CONFLICT → STALE; BLOCKED/REQUIRED/RECOVERING → BLOCKED). Không phải state machine thứ hai.
- **Một store** `studio.db`. Markdown chỉ là bản render.

## 8. Acceptance đã chạy

| Nhóm | Kết quả |
|---|---|
| Công cụ installer 4.1–5.8 | Tất cả PASS (`MIGRATION_RECORD.md` mục 3b) |
| Test runtime | 115 OK (sổ phiên 21, host_guard 4, bridge 13, seed + orchestrator) |
| Smoke | PASS, 1 N/A |
| Canary S5 | Tĩnh 9/9. Sống 2/2 (`studio/state/activation/MIG-20261129-02/S5_CANARY.md`) |
| Khôi phục sau compact thật | 2 lần trong phiên này. CONFLICT được phát hiện đúng khi file bằng chứng đổi; chỉ VERIFIED sau khi ghi lại và ack |
| A01–A160 | Chưa chạy theo từng ID. Cần fixture riêng (pha 5) |

## 9. Việc Dũng cần làm (AI không được ghi vùng này)

Chép nguồn canonical vào `studio/core/source/` và chuyển nguồn ELITE vào `archive/`. Sau đó chạy `studio.py extract`: kết quả phải báo nguồn ở `studio/core/source`, không còn câu "(bản sao trong migration…)".

```powershell
Copy-Item "C:\Users\Admin\HDRE AI\Video Production Master\studio\state\migration\MIG-20261129-02\SOURCE_REVISED.md" "C:\Users\Admin\HDRE AI\Video Production Master\studio\core\source\VIDEO_PRODUCTION_MASTER_PROFESSIONAL_STUDIO_INTELLIGENCE.md"
```

```powershell
Move-Item "C:\Users\Admin\HDRE AI\Video Production Master\studio\core\source\VIDEO_PRODUCTION_MASTER_ELITE_PROFESSIONAL_STUDIO_INTELLIGENCE_SYSTEM.md" "C:\Users\Admin\HDRE AI\Video Production Master\studio\core\source\archive\"
```

Tuỳ chọn: thêm một bản backup vào vùng `studio/state/backup`.

```powershell
Copy-Item -Recurse "C:\Users\Admin\HDRE AI\Video Production Master\studio\state\migration\MIG-20261129-02\backup" "C:\Users\Admin\HDRE AI\Video Production Master\studio\state\backup\MIG-20261129-02"
```

## 10. Lệch so với kế hoạch (báo thẳng)

1. Backup đặt ở `studio/state/migration/…/backup/` (file `MANIFEST.sha256`), không ở `studio/state/backup`, vì vùng đó bị host_guard chặn AI ghi.
2. H6: hook_luat giữ `permissionDecision: allow` cho Agent. Bỏ đi có thể mất phần chèn luật.
3. Câu duyệt "Duyệt theo đề xuất" không kèm mã 12 hex, nên bridge không kiểm bằng máy được.
4. CLAUDE.md giữ import `HO_SO_KIEN_THUC.md` (1 WARN bootstrap) theo quyết định "một nguồn chung" 29/11.
5. `studio/RUNTIME/*.md` xếp vào LƯU TRỮ. Mã gate tương ứng đã có trong `studio/runtime/*.py`.
6. File ELITE gắn nhãn tại chỗ, không di chuyển. `studio/MASTER.md`, `RUNTIME/`, `AGENTS/`, `WORKFLOWS/` không có trong backup 52 file; diff chỉ gồm +2 dòng nhãn, nên rollback = xoá 2 dòng đầu.
7. Thêm việc ngoài kế hoạch, phát hiện khi chạy canary:
   - sửa kích thước gói SessionStart (`session_context`, có test);
   - sửa PostCompact không hạ RECOVERING (test RC09b).

## 11. Câu hỏi thật sự cần Dũng chốt

1. Hai worktree cũ còn luật ELITE: có cần cập nhật hoặc dọn không?
2. Giữ quy tắc "mọi phiên mới phải làm 13 bước khôi phục khi đã có checkpoint" hay chỉ áp cho phiên resume/compact?
3. Font Designer (R29): có lập thẻ role không?
4. Pha tiếp theo của mục 11: chọn pha (2) role/competency hay quay lại job 122.1C?

Các điểm còn mở khác (PreCompact auto, C26 prompt engineering, C18 reframe, UserPromptSubmit lẫn prompt tự động, canary phiên desktop) ở `MIGRATION_RECORD.md` mục 5.
