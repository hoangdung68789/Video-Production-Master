# Video Production Master — điểm vào riêng cho Codex

Phạm vi được OWNER duyệt: “ok thực hiện gói tích hợp, tuy nhiên tôi muốn việc này chỉ dành riêng cho codex, không xâm phạm đến claude hoặc antigravity”. Hồ sơ: `.codex/studio/integration/contract.json`.

Đây là lớp tích hợp host. Canonical duy nhất vẫn là `studio/os/`; working state authoritative vẫn là `studio/state/ledger/studio.db`. Không sao chép luật, không tạo memory DB mới.

## Bắt đầu mỗi phiên

1. Đọc `studio/os/01_CORE.md` và định tuyến bằng `studio/os/00_INDEX.md`.
2. Đọc `.codex/skills/studio-os-codex/SKILL.md` và context từ adapter.
3. Đọc đúng brief/task hiện tại. Phiên mới không tự nhận job Claude/Antigravity. Nếu tiếp tục, kiểm checkpoint và quyết định scoped mới nhất trước ghi.

```powershell
python -B -X utf8 .codex/studio/codex_adapter.py context
python -B -X utf8 .codex/studio/codex_adapter.py prefs
python -B -X utf8 .codex/studio/codex_adapter.py route TARGETED_REVISION
python -B -X utf8 .codex/studio/codex_adapter.py role R14
```

Role packet xác minh hash thẻ, đọc bài học đang active và competency thật. Việc registry ghi một node `verified` không tự chứng minh thực hành. Kiến thức BĐS chỉ áp đúng brief/phạm vi; không cố định phong cách hay công cụ.

## Phần riêng và phần dùng chung

```mermaid
flowchart TB
    U[OWNER] --> H[Codex hooks đã được trust]
    H --> S[Skill định tuyến trong .codex]
    S --> A[Codex adapter]
    C[studio/os: canonical duy nhất] -. đọc .-> A
    K[Registry, Academy, tri thức, tài nguyên] -. đọc .-> A
    A --> E[codex_events và codex_leases]
    E --> DB[(studio.db dùng chung)]
    DB -. chỉ đọc .-> T[State và tri thức hiện hữu]
    A --> P[Scope P0: .codex]
    P --> Q[Kiểm thử, evidence, OWNER review]
```

- Toàn bộ mã/hook/skill/tài liệu/evidence mới ở `.codex/`.
- Giữ nguyên `AGENTS.md`, `.claude/`, `.agents/`, `CLAUDE.md`, `GEMINI.md`, `MEMORY.md`, `studio/runtime/` và canonical.
- Adapter bổ sung đúng hai bảng `codex_events`/`codex_leases` và constraint append-only trong cùng store. Không sửa định nghĩa bảng/trigger có sẵn; không ghi `events`, `leases`, `checkpoints`, `sessions`, `recovery` chung; không render lại `studio/state/SESSION_NOTEBOOK.md`.
- Claude kiểm mọi global event sau checkpoint, nên chỉ thêm tiền tố vào bảng `events` vẫn có thể khiến Claude yêu cầu recovery. Hai bảng Codex tránh ảnh hưởng đó. Host khác có thể đọc chúng để nhận handoff có chủ đích; không tự ingest vào notebook hay knowledge của họ.
- `shared-before.sqlite` trong integration là backup bất hoạt; không bao giờ dùng làm active store hoặc khôi phục đè lên công việc mới.

## Trạng thái task và khôi phục

Session ID do hook hiển thị. `TASK` là mã công việc đã được giao, `SESSION` là ID phiên Codex; thay các giá trị này trước khi chạy. Lệnh bind trả token hiện tại; mọi thao tác ghi phải dùng token đó.

```powershell
python -B -X utf8 .codex/studio/codex_adapter.py bind --task TASK --session SESSION
python -B -X utf8 .codex/studio/codex_adapter.py note --task TASK --session SESSION --token 1 --field objective --text 'Mục tiêu đã giao'
python -B -X utf8 .codex/studio/codex_adapter.py note --task TASK --session SESSION --token 1 --field in_progress --text 'Công việc đang làm'
python -B -X utf8 .codex/studio/codex_adapter.py note --task TASK --session SESSION --token 1 --field next_action --text 'Bước cụ thể tiếp theo'
python -B -X utf8 .codex/studio/codex_adapter.py checkpoint --task TASK --session SESSION --token 1
python -B -X utf8 .codex/studio/codex_adapter.py recover --task TASK
python -B -X utf8 .codex/studio/codex_adapter.py verify-recovery --task TASK --session SESSION --token 1 --ack HASH_TRA_VE
```

Đọc `context --session SESSION` để lấy objective, in_progress, decisions, pending, next_action. Note mới hơn checkpoint phải được đối chiếu trước khi checkpoint lại. Bằng chứng/canonical đổi hash thì block; không tự ghi đè nguồn để làm hash khớp.

```powershell
python -B -X utf8 .codex/studio/codex_adapter.py handoff --task TASK --session SESSION --token 1 --to NEW_SESSION
python -B -X utf8 .codex/studio/codex_adapter.py release --task TASK --session SESSION --token 1
```

Handoff thực hiện lease và binding/recovery trong một transaction. Token cũ không được dùng tiếp. Phiên nhận phải recover/verify bằng token mới. Dùng lại token literal `1` trong ví dụ chỉ khi bind thực sự trả `1`.

## Approval và phạm vi thực thi

Bind, note quyết định, checkpoint và verify-recovery KHÔNG cấp approval/permit. Adapter không giả receipt từ bridge Claude và không giả hiệu lực effort từ config mặc định. Model trong hook là quan sát host của event đó; effort không có metadata thì ghi UNVERIFIED.

P0 chỉ hỗ trợ ghi tệp `.codex` khi task có scope SYSTEM_CHANGE tương ứng và tham chiếu OWNER đã duyệt. Production và chỉnh sửa artifact ngoài `.codex` vẫn cần adapter/permit được kiểm riêng; P1 chưa được chứng nhận. Không sao chép hoặc sửa gate chung để nới giới hạn. Trạng thái này là guardrail của adapter, không là approval được máy xác thực.

Ví dụ ghi scope của task bảo trì đã được OWNER duyệt (thay token/ID bằng kết quả bind thật):

```powershell
python -B -X utf8 .codex/studio/codex_adapter.py note --task TASK --session SESSION --token 1 --field scope --json --text '{"mode":"SYSTEM_CHANGE","allowed_paths":[".codex/**"]}'
python -B -X utf8 .codex/studio/codex_adapter.py note --task TASK --session SESSION --token 1 --field owner_decisions --text 'Tham chiếu yêu cầu và phạm vi OWNER đã duyệt'
```

PreToolUse xử lý patch/file-write và shell thuộc allowlist; chặn đích ngoài `.codex`, tool chưa có coverage và shell Python tùy ý. Không áp dụng các hook này cho workspace khác hoặc worktree bên dưới `.claude`. Hooks không thay OS sandbox; hosted tools, stdin của process có sẵn và các đường opt-out không được claim đã kiểm soát. Không tuyên bố whole-host enforcement.

PreCompact/Stop/PostToolUse tạo checkpoint scoped nếu task đã bind và có đủ mục tiêu/đang làm/bước tiếp theo. Checkpoint lỗi đặt trạng thái recovery-required; hook PreCompact thất bại yêu cầu dừng compact nếu host hỗ trợ. Không ép Stop lặp vô hạn. Không tự lưu toàn transcript hoặc coi prompt là lệnh cấp permit.

## Kích hoạt và kiểm tra

Hook đặt duy nhất trong `.codex/hooks.json`; không có thay đổi config toàn máy, không sửa `.agents/skills.json`. Skill được hook định tuyến bằng đường dẫn; chưa claim xuất hiện trong native skill picker.

Codex yêu cầu OWNER review/trust định nghĩa hook. Mở `/hooks` trong Codex CLI tại workspace này, kiểm nguồn `.codex/hooks.json`, trust những hook đã xem, rồi mở phiên Codex mới. Không dùng bypass và không tự ghi trusted_hash vào config người dùng. Native trust và canary lifecycle thật là bước riêng với unit test.

```powershell
python -B -X utf8 .codex/studio/test_codex_adapter.py
python -B -X utf8 .codex/studio/isolation.py verify
```

Sau khi trust: kiểm SessionStart có gói CODEX ONLY; bind một task thử; checkpoint; compact; kiểm RECOVERY_REQUIRED và verify-recovery; kiểm deny một patch giả tới CLAUDE.md bằng hook fixture, không thử ghi file thật. Kết quả native host chỉ ghi verified sau khi quan sát được invocation thật.

## Rollback

Trong `/hooks`, tắt các handler của nguồn `.codex/hooks.json`. Chỉ loại bỏ/khôi phục tệp theo `.codex/studio/artifacts/install-manifest.json`; không xóa `.codex` bằng wildcard. Giữ hai bảng Codex như lịch sử bất hoạt và release đúng lease đang giữ; không DROP bảng chung. Không restore các backup SQLite vào store live và không sửa global checkpoint, recovery hoặc sổ tay của host khác.

Tài liệu đối chiếu: https://learn.chatgpt.com/docs/hooks và https://learn.chatgpt.com/docs/build-skills (đã đọc 01/12/2026).


## Lộ trình bắt buộc cho job video Codex

OWNER yêu cầu ngày 01/12/2026: phải phối hợp hồ sơ/kiến thức R01–R28 theo Studio OS, không thay bằng template AI hoặc danh sách vai trên giấy. Bộ kiểm tra là preflight của orchestrator hiện hữu, không là canonical/DB/permit hay pipeline cạnh tranh.

1. Compile context từ store thật cho đúng project; đọc các role packet, bài học và giới hạn. Compiler nạp đủ 28 vai; không tự tạo 28 agent hoặc ép mỗi vai thêm hiệu ứng. R29 chỉ bổ sung khi có vấn đề font.
2. Lập coordination JSON: disposition/lý do, quyết định có knowledge IDs, input/output/evidence có hash và bàn giao producer → consumer. Review cùng executor phải ghi self-review, không khai độc lập.
3. Đưa Task Contract, baseline/timeline/audio locks, mẫu bố cục từ nguồn đã học và phạm vi OWNER giao vào hồ sơ. Thiếu bằng chứng thì BLOCKED, không gọi renderer.
4. Chạy render qua guard + orchestrator. Renderer mới phải gọi guard ngay trong entrypoint. Khi bàn giao kiểm lại phase delivery, ảnh/frame thật, glyph, decode, scope diff và audio/timeline bảo vệ.
5. Đọc policy chung studio/knowledge/policies/owner-video-style-20261201.json. Không dùng lại mẫu card đã bị OWNER cấm. Script xác minh dữ liệu và route thực thi; không tự chứng nhận AI hiểu bài, thẩm mỹ, nghe âm thanh hoặc toàn host.

Lệnh từ gốc workspace (thay PROJECT/TASK và các tên file bằng giá trị thật):

~~~powershell
python -B -X utf8 studio/scripts/studio_os_guard.py compile studio/projects/PROJECT --out control/studio-os/context-v001.json
python -B -X utf8 studio/scripts/studio_os_guard.py check studio/projects/PROJECT --packet control/studio-os/context-v001.json --coordination control/studio-os/coordination-v001.json
python -B -X utf8 studio/scripts/studio_os_guard.py run studio/projects/PROJECT TASK --packet control/studio-os/context-v001.json --coordination control/studio-os/coordination-v001.json
python -B -X utf8 studio/scripts/studio_os_guard.py check studio/projects/PROJECT --packet control/studio-os/context-v001.json --coordination control/studio-os/coordination-delivery-v001.json --phase delivery
~~~

Khả năng chặn native hook toàn máy và trust vẫn cần invocation thật riêng; không đổi hook trust hoặc nới guard P0 bằng phần bổ sung này.

