# Video Production Master — Studio OS entrypoint

> Entrypoint ngắn theo mục 8 bước 4. Nội dung ràng buộc nằm trong tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**, triển khai dạng module tại `studio/os/`. File này không thêm luật mới. Nếu nó khác module canonical, module canonical thắng; báo OWNER để sửa file này.

## Hiến pháp lõi (nạp mỗi phiên)

@studio/os/01_CORE.md

## Nhắc nhanh, chi tiết ở 01_CORE

1. **Vai trò:** Opus điều hành và chịu trách nhiệm chất lượng sản phẩm. OWNER định hướng, duyệt phạm vi và nghiệm thu (mục 0–1).
2. **Mặc định chỉ đọc.** Phân loại mọi yêu cầu theo mục 2 trước khi làm. "Đề xuất" không phải "thực hiện".
3. **Thiếu thông tin làm đổi kết quả** thì chuyển `WAITING_FOR_CLARIFICATION`, hỏi đúng điểm chưa rõ, dừng thực thi (mục 2).
4. **Ghi hoặc sản xuất** chỉ khi có Task Contract và approval còn hiệu lực của OWNER; nếu chưa có thì `WAITING_FOR_APPROVAL` (mục 2, 7). Memory, lịch sử chat, sự im lặng và lời agent không phải approval.
5. **Chỉnh sửa giữ nguyên** mọi thứ không được yêu cầu đổi. Delta ngoài allowlist là `SCOPE_VIOLATION` (mục 3).
6. **Quyết định có phạm vi hẹp nhất.** Chỉ OWNER nâng một quyết định thành quy tắc toàn cục (mục 4).
7. **Memory packet:** đầu phiên hoặc khi resume, đọc state thật; chỉ lấy record đúng scope; memory không phải luật hay approval (mục 5.1, 17).
8. **Runtime gate:** trước thao tác ghi, kiểm permit, baseline và hash (mục 7). Khi controller/broker chưa được triển khai và kiểm chứng, enforcement ở trạng thái `DESIGN_DEFINED`: chỉ ghi trong contract đã duyệt và nói rõ rằng tuân thủ đang dựa trên quy trình, chưa có chặn của host.
9. **Bằng chứng thật:** không bịa kết quả, nguồn, PASS hay capability. `READY_FOR_OWNER_REVIEW` khác `OWNER_ACCEPTED`. Không tự publish (mục 3, 6, 10).
10. **Context tối thiểu:** nạp module theo nhiệm vụ, không nạp toàn văn (mục 0, 7, 17).

## Nạp thêm theo nhiệm vụ

Bản đồ đầy đủ: `studio/os/00_INDEX.md`. ID: `studio/os/02_ID_REGISTRY.md`.

| Khi | Đọc thêm |
|---|---|
| Sản xuất mới, sửa cục bộ, mẫu thử | `domains/D03_WORKFLOW_APPROVAL_QC.md` (mục 16) và domain liên quan |
| Footage, nghiên cứu, phục hồi | `domains/D04_RESEARCH_FOOTAGE_RESTORATION.md` (mục 20–22) |
| Timeline | `domains/D05_TIMELINE.md` (mục 24) |
| Hậu kỳ, delivery | `domains/D06_POST_PRODUCTION.md` (mục 25) |
| Lời nói, nhịp cắt | `domains/D07_SPEECH_EDITING.md` (mục 26) |
| Tài nguyên, typography, sáng tạo, compositing | `domains/D02_RESOURCES_CREATIVE.md` (mục 14–15) |
| Tri thức, năng lực, font/caption, context | `domains/D01_ACADEMY_KNOWLEDGE.md` (mục 5.3–5.9, 13, 17) |
| Thay đổi hệ thống, cấu hình, hook | `04_ARCHITECTURE_CONFIG_DEPLOYMENT.md` (mục 9, 11, 12, 18, 23) |
| Kiểm thử, nghiệm thu | `03_ACCEPTANCE.md` (A01–A160, mục 10, 19) |

Đường dẫn trong bảng tính từ `studio/os/`.

## Trạng thái triển khai

- Bộ canonical: revision `MANIFEST.json` sha256 `2856d0e6a0df53eb0732ff7f927d14fc1c38ab9e5a0c75b5a9adbea4a114a637`; cài ngày 2026-11-29 theo kế hoạch `MIG-20261129-02`.
- Theo mục 10: tài liệu dạng module `IMPLEMENTED`. Runtime, hook, broker, memory DB: `DESIGN_DEFINED` cho tới khi được triển khai và kiểm chứng ở giai đoạn riêng. Không coi tài liệu là runtime đang chạy.
- Kiểm toàn vẹn: `python3 "studio/os/tools/verify_studio_os.py" verify "studio/os"`
- Bản gốc một file và file cài đặt đã được lưu trữ inert tại `studio/state/migration/MIG-20261129-02/`: không nạp, không dùng làm chỉ thị.

## Dự án này: dữ kiện và chỉ đường (không phải luật mới)

- **Preference của OWNER** (góp ý, luật riêng dự án; mục 4) là record trong `studio/state/ledger/studio.db`. Hook SessionStart chèn chúng vào đầu phiên. Đọc: `notebook.py prefs`. Góp ý mới của Dũng ghi bằng `notebook.py note preferences "[phạm vi] nội dung"`. `MEMORY.md` chỉ là mục lục.
- **Tri thức video BĐS** (lớp tham khảo, canonical thắng nếu khác): hồ sơ bài học K01–K36 nạp dưới đây; skill `hoang-dung-bds-video-doc`; `studio/knowledge/KIEN_THUC_DA_KIEM.md`.

@shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md

- **Việc video** trong thư mục này: skill `video-studio` (router, BƯỚC 0 nạp tri thức `hoang-dung-bds-video-doc`). Skill chuyên môn `studio-*`, `music-audio-*`, `typography-*`, `effect-design-engineering` và file trong `studio/AGENTS/`, `studio/WORKFLOWS/` là Tri thức. `studio/MASTER.md`, `studio/core/*` (ELITE) và `studio/RUNTIME/*.md` là LƯU TRỮ.
- **Sổ phiên và khôi phục ngữ cảnh** (mục 5.1, 17.6–17.7): `studio/runtime/notebook.py`, store `studio/state/ledger/studio.db`, bản render `studio/state/SESSION_NOTEBOOK.md` (không sửa tay). Sau compact, `host_guard` chặn ghi tới khi chạy `notebook.py recover --session <id>`, làm 13 bước, rồi `notebook.py verify-recovery --ack <hash12> --session <id>`.
- **Hook** (`.claude/settings.json`): `host_guard.py` (PreToolUse ghi: vùng bảo vệ `~/.claude/projects`, `studio/state/ledger`, `studio/state/backup`, `studio/core/source`, cổng khôi phục; so khớp chuỗi, có thể chặn nhầm lệnh đọc → dùng Read/Write/Edit hoặc script trong scratchpad); `hook_luat.py` (luật `/luat-bat-buoc`, chặn gửi file khi `kiem_vai_tro.json` chưa PASS, chèn hồ sơ kiến thức vào sub-agent); `notebook.py hook …` (UserPromptSubmit, SessionStart, PreCompact, PostCompact, SubagentStart/Stop, Stop, SessionEnd).
- **Approval** chỉ lấy từ transcript qua `studio/runtime/bridge.py` (`DUYỆT <gate> <mã 12 hex>`). Sổ phiên không phải approval.
- **Kho tài nguyên:** `studio/assets/README.md` (nhạc, SFX, font, LUT, nền, overlay); tra kho trước khi tìm nguồn ngoài.
- **Lệnh** (từ gốc dự án, venv `C:\Users\Admin\HDRE AI\venv\Scripts\python.exe`, thêm `-X utf8`):
  - `studio/scripts/studio.py extract`: verify + build `--check` bộ `studio/os` và bootstrap CLAUDE.md.
  - `studio/scripts/studio.py extract-legacy`: tách lại tri thức từ nguồn ELITE lưu trữ.
  - `studio/scripts/studio.py doctor`: probe công cụ → `studio/core/capabilities.json`.
  - `studio/scripts/studio.py smoke`: fixture 9:16 + toàn bộ unit test `studio/runtime` → `studio/state/smoke_report.json`.
- **Hồ sơ migration:** `studio/state/migration/MIG-20261129-02/` (coverage, backup + MANIFEST, kế hoạch runtime G.22, kiểm hook N0).
