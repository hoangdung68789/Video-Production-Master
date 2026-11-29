# Readiness Studio

## Cutover MIG-20261129-02 (29/11/2026) — trạng thái hiện hành

- Hiến pháp: bộ canonical `studio/os/` (MANIFEST sha256 `2856d0e6…a637`). Phần A0–A6 dưới đây là **lịch sử thời ELITE**, không còn là chỉ thị.
- Pha (1) mục 11 (cách ly legacy + bootstrap memory/context): `IMPLEMENTED`, canary tĩnh 9/9, canary sống 2/2, 115 test runtime OK.
- Chưa được ghi: `HOST_ENFORCEMENT_VERIFIED` (PreCompact auto chưa kiểm), `PRODUCTION_VERIFIED`.
- Báo cáo §11: `studio/state/migration/MIG-20261129-02/REPORT_11.md`. Hồ sơ: `MIGRATION_RECORD.md` cùng thư mục.
- Job 122.1C: quyết định rev2 cũ gắn `UNVERIFIED_LEGACY` trong sổ phiên; G05 chưa được duyệt lại theo bộ mới.

---

# Kích hoạt Studio ELITE A0–A6 — readiness (27/11/2026) — LỊCH SỬ

**Kết luận:**
- **A0–A3 đã xong:** A3 đạt một phần ở mức host enforcement.
- **A4 mới có bằng chứng kỹ thuật,** chưa có chứng nhận năng lực (competency).
- **A5 đang chạy — revision 2** trên job `122.1C-mieu-go-xoai-elite` (28/11): Dũng yêu cầu dựng lại chỉ theo kiến thức học từ Pinterest (skill `hoang-dung-bds-video-doc`) → `restart` lên rev2, mọi gate rev1 (kể cả duyệt `DUYỆT G05 755221890b73`) hết hiệu lực. Rev2: G01–G04 pass trong ledger (soát Haiku 2 lượt, effort high: FAIL 8 major → sửa → PASS). G05 chờ Dũng gõ `DUYỆT G05 00428d0a8763` (mã đổi nếu file kế hoạch đổi). **A6 BLOCKED** (phụ thuộc A5).
- **Toàn bộ runtime:** 6 suite, 88/88 test đạt.
- **Smoke:** 30 pass + 1 N/A, md5 khung 2s `1004db14…` (không đổi so với trước).

| Pha | Trạng thái | Bằng chứng |
|---|---|---|
| A0 Audit read-only | READY | `A0_inventory.json`, `A0_doctor_stdout.txt`, `studio/core/capabilities.json` |
| A1 Backup + tách + idempotence | READY | `A1_backup_manifest.json` (70 file → `studio/state/backup/20261127-212856/`, không ghi đè), `A1_reextract_stdout.txt`. Chạy extract lần 2: 0 file đổi |
| A2 Test suite + probe + fixture | READY | `A2_A3_unittest_stdout.txt` (88 test OK), `A2_smoke_stdout.txt`, `studio/state/smoke_report.json` |
| A3 Controller/ledger/approval/permission/model | PARTIAL | `studio/runtime/bridge.py`, `host_guard.py`, `test_bridge.py`, `.claude/settings.json`; các probe thật trên host ở bảng dưới |
| A4 Profile + competency + method | PARTIAL | `A4_competency_method.json`: có technical evidence cho 6 nhóm role; competency UNVERIFIED; method registry DRAFT |
| A5 Job đại diện G01–G15 | IN_PROGRESS | job `studio/projects/122.1C-mieu-go-xoai-elite/` (vùng `control/ work/ review/ media/ deliveries/`), ledger `studio/state/ledger/122.1C-mieu-go-xoai-elite.db`, controller `studio/runtime/a5_controller.py`. Rev2 (28/11): pass G01–G04; G05 chờ Dũng (`DUYỆT G05 00428d0a8763`). Rev1 hết hiệu lực sau restart |
| A6 Benchmark | BLOCKED | phụ thuộc A5 |

## Cờ readiness (theo Runtime_Implementation G, không cộng thành %)

| Cờ | Trạng thái | Căn cứ |
|---|---|---|
| CONTROL_LOGIC_READY | **READY** | 5 suite seed (77 test) + bridge (11 test) |
| MODEL_ROUTING_VERIFIED | **READY** (3 lane) | Đọc metadata host trong transcript JSONL: Director = `claude-opus-5-5`/high (phiên chính); PRODUCTION = `claude-sonnet-5-5`/high; REVIEW = `claude-haiku-5-5`/high. Lane EXPERT_REVIEW (Opus ở invocation riêng) chưa probe riêng. **Lưu ý A5:** mỗi lần gọi Agent phải truyền rõ `effort: "high"` (không có mặc định) → receipt sai effort bị `identity` từ chối |
| HOST_ENFORCEMENT_READY | **PARTIAL** | Đã chặn thật trên host: Write vào `core/source` (phiên chính và subagent Sonnet), Bash ghi transcript giả, junction trỏ vào vùng bảo vệ, lệnh duyệt giả nằm trong tool output. Giới hạn: kiểm Bash bằng so khớp chuỗi, không phải sandbox (lệnh mã hoá hoặc ghép đường dẫn có thể lọt); chưa test GUI/MCP; ledger SQLite thật chưa đặt vào `studio/state/ledger/` vì chưa có job |
| MEDIA_ADAPTER_READY | **READY** cho FFmpeg 9.0.2 / librosa 1.0.0 / numpy 2.5.4 / scipy 1.18.1 | doctor + smoke. Remotion, HyperFrames, Blender, NLE: UNTESTED |
| ROLE_COMPETENCY_VERIFIED | **UNVERIFIED** | Smoke do lane DIRECTOR chạy, chưa có worker Sonnet + Haiku review theo tuple. 12 role sáng tạo cần nguồn thật |
| PRODUCTION_VERIFIED | **BLOCKED** | chưa có job |
| CREATIVE_REVIEWED | **BLOCKED** | chưa có job; nghe audio = BLOCKED (Claude không nghe được) |

## Lỗi phát hiện và đã sửa trong A3
- **host_guard fail-open:** khi đọc stdin lỗi, hook thoát mã 1, và Claude Code coi mã 1 là lỗi không chặn nên vẫn cho ghi. Đã sửa: mọi lỗi đều thoát mã 2 (chặn), đọc stdin bằng UTF-8; có test `test_fail_closed_on_bad_input` và `test_utf8_path_with_vietnamese`.
- **Lần probe Write đầu tiên lọt:** file được tạo rồi đã xoá. Nguyên nhân là hook chưa nạp hoặc bị crash do sai bảng mã. Sau khi sửa, lần probe Write thứ 2 và probe qua subagent đều bị chặn.

## Phát hiện trong A5 (27/11)
- **bridge.host_receipt báo "không nhất quán"** khi transcript subagent có dòng `model: <synthetic>` (host tự chèn lúc rate limit). Đã sửa: bỏ qua dòng `<synthetic>`; thêm `test_synthetic_host_row_ignored` → `test_bridge` 12/12 OK.
- **Subagent không ghi được REPORT.md** (do harness): Director chép handback vào `control/<gate>/`.
- **Pinterest:** ACCESS_BLOCKED (cần đăng nhập) → `work/G04/attempt-1/pinterest_route.json`. Không vượt đăng nhập; hỏi Dũng ở G05. **28/11: Dũng tự đăng nhập trong khung Browser → ACCESSED** (2 truy vấn, 1 pin video mở được) → `work/G06/research/pinterest_route.json`. Phiên đăng nhập lưu trong profile Browser dùng chung giữa các phiên.
- **Soát Haiku bắt được lỗi thật:** lưới phách 143,55 cố định trôi tới −1,02s (12/13 điểm cắt lệch >1 khung); che 0054 chỉ tới 9s; thiếu che 0056; lần 2 bắt mối nối nhạc không ở đầu khối người dẫn (trái KICH_BAN dòng 24). Đã sửa hết; lần 3 PASS 0 major.

## Kênh duyệt của Dũng
Gõ đúng một dòng `DUYỆT G05 <mã 12 hex>` vào khung chat (mã do controller in kèm gói review). Bridge chỉ chấp nhận tin nhắn có `origin.kind = human` trong transcript phiên chính. Dòng duyệt nằm trong tool output, trong lời model hay trong subagent đều bị bỏ qua (đã test).
