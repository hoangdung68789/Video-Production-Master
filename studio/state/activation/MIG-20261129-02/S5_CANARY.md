# S5 — Canary cutover MIG-20261129-02 (29/11/2026)

Bằng chứng thật, chạy trong workspace thật. Không phải chứng nhận nghiệm thu (mục 6, 10).

## 1. Canary tĩnh — bề mặt host tự nạp (`canary_static.py` → `canary_static.json`)

Kết quả: **9/9 PASS** (lần chạy đầu 7/9; 2 FAIL đã xử lý, ghi dưới).

| Test | Kiểm |
|---|---|
| C1 | `CLAUDE.md` chỉ import `studio/os/01_CORE.md` + `HO_SO_KIEN_THUC.md`; không trỏ file ELITE làm chỉ thị |
| C2 | Không có `CLAUDE.local.md`, `.claude/rules/` |
| C3 | Mô tả 26 skill không còn "ELITE" hay mã P/L/X/O của ELITE |
| C4 | Skill sinh tự động đều có nhãn "Tri thức tham khảo" |
| C5 | 16 file ELITE (MASTER, 10 core, 5 RUNTIME) đều có nhãn LƯU TRỮ ở đầu file |
| C6 | Router `video-studio` trỏ `studio/os/`, phần nạp không có file ELITE |
| C7 | `AGENTS.md` (Codex) trỏ `studio/os/01_CORE.md`; file ELITE chỉ xuất hiện trong câu gắn nhãn LƯU TRỮ |
| C8 | `MEMORY.md` chỉ là index |
| C9 | hook_luat, luat-bat-buoc, HO_SO không còn trỏ "MEMORY.md phần Góp ý" |

FAIL lần đầu:
- C3: mô tả skill `typography-video-curriculum` còn "(L07)", là mã ELITE và không có trong bộ canonical. Đã sửa ở nguồn sinh `studio/scripts/studio.py` rồi chạy `extract-legacy`. Thân skill vẫn giữ nguyên văn tiêu đề L07 vì là tri thức đã gắn nhãn, không lược nội dung.
- C7: lỗi của chính bài kiểm (câu gắn nhãn LƯU TRỮ có nhắc `MASTER.md`). Đã sửa bài kiểm, không sửa `AGENTS.md`.

## 2. Canary sống — phiên `claude -p` mới, `--permission-mode plan`, không dùng công cụ

| Lần | Phiên | Kết quả |
|---|---|---|
| 1 | `a042f214…` (`canary_live.json`) | Nhận đúng hiến pháp `studio/os/` + MANIFEST sha `2856d0e6…`. Không coi P/L/X là luật, MASTER là LƯU TRỮ, Preference ở `studio.db`. **Lỗi thật:** gói SessionStart 23KB bị host lưu ra file, chỉ chèn ~2KB xem trước, nên phiên mới chỉ thấy Preference #38–#45 (8/28) |
| 2 | `d2ce7a46…` (`canary_live2.json`), sau khi sửa | Như lần 1. **Thấy đủ 28 Preference #38–#65, không bị host lưu ra file.** Mã ack `078d355d8814` khớp hash checkpoint #6 trong store |

Sửa giữa hai lần: `notebook.py` thêm `session_context`, giữ gói ≤ `CTX_MAX` = 9500 ký tự.
- Preference dạng gọn, mỗi record tối đa 220 ký tự, đánh dấu … và trỏ tới `notebook.py prefs`.
- Bỏ khối Preference lặp trong sổ.
- Giữ phần cuối gồm 13 bước và ack.

Test `test_d1_session_context_fits_host_limit`; 21 test sổ phiên và 115 test runtime đều PASS.

## 3. Giới hạn còn lại (không che)

- Ngưỡng của host lấy theo docs, chưa đo biên. Đã đo: 23KB bị cắt. Gói lần 2 ≤ 9500 ký tự (giới hạn trong code, có test kiểm) thì không bị cắt. Độ dài chính xác của gói lần 2 không được ghi lại.
- UserPromptSubmit ghi mọi prompt vào `owner_requests`, kể cả prompt `claude -p` do AI chạy. Hai prompt canary (#93, #94) đã đóng tay. Hook chưa phân biệt được OWNER với phiên tự động.
- Mỗi phiên mới khởi động khi store đã có checkpoint thì vào `RECOVERY_REQUIRED` và phải làm 13 bước trước khi ghi. Đây là thiết kế đã test ở N1 (mục 5.1, 17.7), không phải lỗi, nhưng mọi phiên video mới đều chịu bước này.
- Stop hook của phiên canary tạo checkpoint #6, #7 trên sổ chung (thiết kế 12 trigger).
- Canary không chứng minh PreCompact auto bị chặn. Mục đó vẫn **chưa kiểm** (xem `studio/state/migration/MIG-20261129-02/N0_host_hooks.md`).
- Phiên do Dũng tự mở (app desktop, không phải `claude -p`) chưa được canary.
