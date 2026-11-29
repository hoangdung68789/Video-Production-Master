# MIGRATION RECORD: tái cấu trúc tài liệu canonical thành module

> Hồ sơ kỹ thuật ngoài bộ canonical (mục 19.5: lịch sử kỹ thuật ghi ngoài tài liệu canonical). Lưu trong route CONTROL/Migration_Registry hoặc BACKUP. Không nạp vào context mỗi phiên. Các trường `{{…}}` được Claude điền bằng dữ liệu thật khi cài.

## 1. Định danh

| Trường | Giá trị |
|---|---|
| Mã kế hoạch | `MIG-20261129-02` |
| Approval của OWNER | `"Duyệt theo đề xuất" — transcript `00010d14-4e22-4b91-9597-982abac6eef6.jsonl` dòng 716, 2026-11-29 12:04:34 UTC (19:04 giờ VN); kế hoạch sha256 `e4a464fe4214…`, lưu tại `PLAN_MIG-20261129-02.md`. Câu duyệt không kèm mã 12 hex nên `bridge.py` không kiểm bằng máy được` (trích nguyên văn câu duyệt, ngày giờ) |
| Ngày cài | 2026-11-29 |
| Máy / OS / Claude Code / Python | Windows 11 Home 10.0.26300; Claude Code CLI 2.1.330 (`claude --version`; app desktop chưa xác minh cùng bản); Python 3.12.10 (venv `HDRE AI\venv`) |
| Model / effort xác minh được | model `claude-opus-5-5` (metadata `message.model` trong transcript); effort **không xác minh được** từ metadata host (`sessions.effort` = NULL), nên không ghi `xhigh` |
| Bản nguồn dùng để dựng | `studio/state/migration/MIG-20261129-02/SOURCE_REVISED.md`, sha256 (LF) `2250b572bc4502367c41be79eef99a24445927ffc0315b5d3c8ee5da8e219337`, trạng thái `REV-20261129-01 áp lên bản gốc OWNER gửi (sha256 `911c032d507ff938…`); chờ Dũng chép vào `studio/core/source/` (vùng AI không được ghi)` |
| Revision bộ canonical | sha256 `MANIFEST.json` = `2856d0e6a0df53eb0732ff7f927d14fc1c38ab9e5a0c75b5a9adbea4a114a637` |
| Vị trí bộ canonical | `studio/os` |
| Vị trí công cụ | `studio/os/tools` |
| Backup run folder | `studio/state/migration/MIG-20261129-02/backup/` (tên file thật: `MANIFEST.sha256`, 52 file; đặt ở migration/ vì `studio/state/backup` thuộc vùng bảo vệ)` + `BACKUP_MANIFEST.sha256` |

## 2. Những gì đã thay đổi

- **Nội dung canonical:** chỉ thay đổi đúng các thao tác trong revision `REV-20261129-01` (OWNER duyệt ngày 2026-11-29). Câu gốc bị thay được lưu nguyên văn trong `REV-20261129-01_NOTES.md` và file JSON. `apply_revision.py` chứng minh: bản gốc + revision = bản nguồn mới (trùng sha256). Mọi dòng của bản nguồn mới nằm nguyên văn trong đúng một khối `VPM:SRC`; `verify` và `reconstruct` chứng minh việc ghép lại trùng sha256.
- **Revision:** `REV-20261129-01`, kết quả `REVISION_OK REV-20261129-01: áp 41/41 thao tác, F01 tách 165 đoạn dài, kết quả sha256=2250b572…9337 trùng result_sha256` (output thật của `apply_revision.py`); vị trí hồ sơ revision `studio/state/migration/MIG-20261129-02/revision/`.
- **Cấu trúc:** một file được chia thành `00_INDEX`, `01_CORE`, `02_ID_REGISTRY`, `03_ACCEPTANCE`, `04_ARCHITECTURE_CONFIG_DEPLOYMENT`, `domains/D01–D07`, kèm `MANIFEST.json`. Số mục giữ nguyên; bản đồ mục → module ở `00_INDEX.md`.
- **Gom nhóm:** acceptance (mục 10, 19, 23.3, 24.14, 26.8) vào `03`; kiến trúc/cấu hình/schema/triển khai (mục 9, 11, 12, 18, 23 trừ 23.3, 24.12, 26.6) vào `04`; 5.3–5.9 cùng mục 13, 17 vào `D01`.
- **Bổ sung ngoài khối nguồn:** header module, ghi chú [Chuyển vị trí]/[Ngữ cảnh], chỉ mục nguyên tắc P01–P14, sổ đăng ký ID sinh tự động, công cụ `build_modules.py`, `verify_studio_os.py` và `apply_revision.py`, entrypoint `CLAUDE.md` ngắn, mẫu MEMORY index.

## 3. Quyết định của OWNER ghi nhận trong lần cài này

| Ngày | Quyết định | Phạm vi |
|---|---|---|
| 2026-11-29 | Duyệt `REV-20261129-01`: tách đoạn dài, dịch văn xuôi tiếng Anh, nguồn dự phòng cho Pinterest-first, đổi tên R26/R27 theo chức năng | Tài liệu canonical |
| 2026-11-29 | **Giữ nguyên mọi ý lặp**: mỗi lần nhắc lại mang ý nghĩa và vai trò riêng trong tổng thể; không rút gọn, gộp hay xóa ý lặp trừ khi OWNER yêu cầu rõ | Tài liệu canonical và mọi lần cập nhật sau |

## 3b. Kết quả kiểm thử (điền output thật)

| Bước | Lệnh | Kết quả |
|---|---|---|
| 4.1 | `apply_revision.py` | REVISION_OK; 41/41 thao tác; sha256 kết quả 2250b572bc450236… = `SOURCE_REVISED.md` |
| 4.2 | `verify … --source …` | PASS (pass=6, fail=0, warn=0) |
| 4.3 | `build_modules.py … --check` | CHECK_OK |
| 4.4 | `reconstruct` + so byte | PASS (pass=1, fail=0, warn=0); `cmp` bản ghép với `SOURCE_REVISED.md`: khớp từng byte |
| 5.5 | `bootstrap CLAUDE.md` | PASS (pass=2, fail=0, warn=1). WARN: CLAUDE.md import thêm `HO_SO_KIEN_THUC.md`. Giữ theo quyết định "một nguồn chung" của Dũng 29/11 (Preference #47) |
| 5.8 | `verify` tại vị trí cuối | PASS (pass=5, fail=0, warn=0) tại `studio/os` |
| 6.1–6.4 | Kiểm thử phiên mới, canary legacy, hành vi | Canary tĩnh 9/9 PASS. 2 phiên `claude -p` mới nhận đúng `studio/os`, không coi P/L/X của ELITE là luật. Lần 1 lộ lỗi gói SessionStart 23KB bị host cắt (thấy 8/28 Preference); đã sửa, lần 2 thấy đủ 28. Chi tiết: `studio/state/activation/MIG-20261129-02/S5_CANARY.md`. Phiên do Dũng tự mở trong app desktop chưa kiểm |

Trạng thái theo mục 10: tài liệu module, `CLAUDE.md`, `MEMORY.md` index: `IMPLEMENTED`. Sổ phiên và cổng khôi phục: chạy thật trên host (N0, S5), nhưng PreCompact auto chặn được hay không **chưa kiểm**, nên không ghi `HOST_ENFORCEMENT_VERIFIED`. Broker, controller đầy đủ, memory DB theo mục 18: `DESIGN_DEFINED`. Cách ly legacy: canary PASS trong phạm vi đã kiểm (CLI); phiên app desktop chưa kiểm. Không ghi `HOST_ENFORCEMENT_VERIFIED`, `MEMORY_RECALL_VERIFIED` hay `PRODUCTION_VERIFIED` khi chưa có giai đoạn runtime.

## 4. File đã thay, chuyển lưu trữ hoặc cách ly

| Đường dẫn cũ | Hành động | Vị trí backup | sha256 |
|---|---|---|---|
| `CLAUDE.md` | Thay bằng entrypoint mới (mục 8 bước 4) | backup/CLAUDE.md | `44e169162c65ae9acafb8e4d16a2cf3342ca1f219cf91643e421eecaf065d998` |
| `MEMORY.md` | Thay bằng index; 20 góp ý + 8 luật dự án → 28 Preference, 4 việc dở → `not_done` UNVERIFIED_LEGACY, 8 tri thức → `studio/knowledge/KIEN_THUC_DA_KIEM.md` | backup/MEMORY.md | `20be39d14cbba460b58f0fed36fd7610c6b95685c701fab8a8e328622b75815e` |
| `.claude/skills/video-studio/SKILL.md` | Viết lại phần đầu, nạp, Gate (ánh xạ G01–G15 → mục 7/16.1); giữ BƯỚC 0, profile, quyền, khung mẫu, capability, công cụ | backup/.claude/skills/video-studio/SKILL.md | `b42d8ba88005880441d47dbb1f2538986da8cc11cdb5af5dd2ce1f9826a1de0a` |
| `AGENTS.md` | Trỏ `studio/os`; 3 gạch đầu dòng đổi | backup/AGENTS.md | `9357e50a11d35e90e0d6702b60078aba634601fb81debb008f0d82b191a077ef` |
| `studio/scripts/studio.py` | `extract` mới kiểm `studio/os`; bản cũ thành `extract-legacy` + nhãn Tri thức/Lưu trữ | backup/studio/scripts/studio.py | `685ac68e5a6a49846d23a3d1e66cab5760016536b0fd92f8c532fce7db2195df` |
| `studio/scripts/hook_luat.py` | 2 chuỗi "MEMORY" → `notebook.py prefs` | backup/studio/scripts/hook_luat.py | `4b1b0ba5179c7670a43f91f28b96edae4c2a3a8f859c9d28f88995fb8b2d5bba` |
| `.claude/skills/luat-bat-buoc/SKILL.md` | Bước 1 trỏ Preference thay MEMORY | backup/.claude/skills/luat-bat-buoc/SKILL.md | `247c2340aace0dc38715b9b19a9ffdf2547e2deb8aafca6c5f32201c4ac9a849` |
| `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` | Vòng học dòng 5 + 5 ô "Luật ở" MEMORY → Preference (store) | backup/shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md | `8f8d59de07f21ade1ca2bbcfbb79e4166937acf4dd6eccfaba499be8796c4527` |
| `shared-skills/hoang-dung-bds-video-doc/SKILL.md` | 1 dòng: "Mã R trong ngoặc là mã vai trò trong Studio ELITE." → trỏ registry R01–R28 | không có trong backup; câu cũ ghi nguyên văn ở cột này | `(hiện tại 19e93279952f…)` |
| `.claude/settings.json` | Thêm 7 loại hook sổ phiên (N2) | backup/.claude/settings.json | `23c2e2e4d584c68d401b194e531cf0928be979da6c83baa6a0569779fc84d5f5` |
| `studio/runtime/host_guard.py` | H1–H5 + cổng khôi phục (N2) | backup/studio/runtime/host_guard.py | `03579f4a49aaf85f5c8943679c1420cce767d019a9e24ef98bb82d0d13a1628f` |
| 24 skill sinh tự động `.claude/skills/studio-*`, `music-audio-*`, `typography-*`, `effect-design-engineering` | Đổi mô tả + nhãn Tri thức tham khảo (thân giữ nguyên) | backup/.claude/skills/ | xem `backup/MANIFEST.sha256` |
| `studio/MASTER.md`, 10 file `studio/core/*` ELITE, 5 file `studio/RUNTIME/*.md` | Gắn nhãn LƯU TRỮ tại chỗ (2 dòng đầu), không di chuyển, không xoá | core/: backup/studio/core/; MASTER, RUNTIME, AGENTS, WORKFLOWS: không có trong backup, git diff chỉ +2 dòng/0 xoá → rollback = xoá 2 dòng đầu | xem `backup/MANIFEST.sha256` |
| `studio/AGENTS/*`, `studio/WORKFLOWS/*` | Gắn nhãn Tri thức tham khảo (2 dòng đầu) | như trên | — |
| Mới: `studio/os/`, `studio/runtime/notebook.py` + test, `studio/knowledge/KIEN_THUC_DA_KIEM.md`, `studio/state/ledger/studio.db` (bảng sổ phiên) | Tạo mới | — | MANIFEST.json 2856d0e6a0df… |

## 5. Điểm chưa đổi, chờ OWNER quyết định

Các mục ở Phần D.5 của file cài đặt còn mở (hiện là: dịch bảng tiếng Anh nếu OWNER muốn), cùng các phát hiện mới trong audit: (a) Dũng chép `SOURCE_REVISED.md` vào `studio/core/source/` và chuyển nguồn ELITE vào `studio/core/source/archive/` (vùng AI không được ghi); (b) PreCompact auto có bị host bỏ qua khi nén reactive hay không: chưa kiểm; (c) C26 prompt engineering và C18 reframe không có mục riêng trong bộ mới (ma trận `coverage.md`); (d) UserPromptSubmit chưa phân biệt prompt OWNER với `claude -p` tự động; (e) mọi phiên mới phải làm 13 bước khôi phục khi store đã có checkpoint (thiết kế đã duyệt, cần Dũng xác nhận có giữ không); (f) đề xuất (chưa làm) đoạn cho `~/.claude/CLAUDE.md` của Dũng: chỉ Dũng sửa; (g) canary trên phiên app desktop do Dũng mở.

## 6. Cách cập nhật về sau

Không sửa trực tiếp bên trong khối `VPM:SRC` của module: làm vậy lệch số dòng trong marker. Quy trình cập nhật nội dung canonical (mỗi lần đều là SYSTEM_CHANGE cần OWNER duyệt):

1. `verify_studio_os.py reconstruct "<STUDIO_OS_DIR>" --out "<staging>/SOURCE.md"` để lấy lại bản một file.
2. Sửa `SOURCE.md` đúng phạm vi đã duyệt.
3. `build_modules.py "<staging>/SOURCE.md" "<staging>/canonical"`, rồi `verify "<staging>/canonical" --source "<staging>/SOURCE.md"`.
4. Trình diff theo mục (bản cũ và bản mới) cho OWNER; sau khi duyệt mới thay bộ canonical, backup bộ cũ, cập nhật `2856d0e6a0df53eb0732ff7f927d14fc1c38ab9e5a0c75b5a9adbea4a114a637` trong `CLAUDE.md`.

Không sửa tay `02_ID_REGISTRY.md` hay `MANIFEST.json`; chúng được sinh lại ở bước 3.
