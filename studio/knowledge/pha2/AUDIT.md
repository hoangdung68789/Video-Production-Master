# Pha 2 mục 11 — Audit chỉ đọc 29 vai (TC-20261129-03, V4 bước 1, 29/11/2026)

> Kiểm kê bằng chứng **đang có**, đối chiếu trường `role_dossier` mục 13.4 và thang competency mục 5.5.
> - Script: `audit_roles.py`. Số liệu thô: `audit.json`. Cả hai nằm cùng thư mục với file này.
> - Đây không phải chứng nhận năng lực. Không nâng level nào.

## 1. Kết luận

- **Competency:** cả 29 vai đều `UNASSESSED`. Chưa có record competency nào theo L1–L7 của mục 5.5.
  - `studio/state/activation/A4_competency_method.json` có trạng thái `DRAFT`. File chỉ ghi phiên bản backend và phương pháp cho R13/R14, chưa có level.
- **Role dossier theo mục 13.4:** chưa có.
  - Hiện chỉ có thẻ vai (28 thẻ ELITE + R29 mới lập) và "curriculum seed" ELITE.
  - Cả hai đều là Tri thức tham khảo, không có các trường `competency_record_ids`, `curriculum_gap_ids`, `test_fixture_ids`, `source_ids`.
- **Knowledge graph:** chưa có. `studio.db` chỉ có 6 bảng của sổ phiên: `sessions`, `events`, `checkpoints`, `leases`, `recovery`, `sqlite_sequence`. Không có bảng node, edge, gap, competency.
- **Bài học đã học (K01–K36):** lệch mạnh giữa các vai.
  - R14 có 14 luật, R07 và R15 có 9, R09 có 8.
  - 6 vai chỉ có 3 luật chung, không có luật nào của riêng nghề: R03, R11, R25, R26, R27, R29. Ba luật chung là K05 nhấn đúng chỗ, K06 một cảm xúc mỗi cảnh, K36 quy trình sửa.

## 2. Bảng kiểm kê

Chú thích các cột:
- **Thẻ:** độ dài thẻ vai (ký tự) trong `Professional_Roles.md`.
- **Seed:** độ dài mục curriculum ELITE.
- **Ma trận:** số lần vai được nhắc trong `Role_Resource_And_Terminology_Matrix.md`.
- **Tài nguyên:** số lần vai được nhắc trong `tai-nguyen-28-vai.md`.
- **Luật K:** các luật trong `HO_SO_KIEN_THUC.md` gắn với vai. Các vai ghi "chung" chỉ có K05, K06, K36.
- **Máy kiểm:** số luật K có mã kiểm tự động; phần còn lại là "soát mắt".

| Vai | Thẻ | Seed | Ma trận | Tài nguyên | Luật K | Máy kiểm | Competency |
|---|---|---|---|---|---|---|---|
| R01 | 753 | 1915 | 2 | 1 | 4 (chung + K21) | 4 | UNASSESSED |
| R02 | 644 | 1853 | 4 | 1 | 4 (chung + K33) | 3 | UNASSESSED |
| R03 | 616 | 1921 | 2 | 1 | 3 (chung) | 3 | UNASSESSED |
| R04 | 604 | 1871 | 1 | 1 | 4 (chung + K30) | 3 | UNASSESSED |
| R05 | 602 | 1885 | 2 | 1 | 5 (chung + K30 K31) | 3 | UNASSESSED |
| R06 | 571 | 1870 | 4 | 1 | 5 (chung + K01 K31) | 3 | UNASSESSED |
| R07 | 733 | 1840 | 10 | 1 | 9 | 7 | UNASSESSED |
| R08 | 818 | 1931 | 7 | 1 | 4 (chung + K02) | 4 | UNASSESSED |
| R09 | 640 | 1902 | 5 | 2 | 8 | 6 | UNASSESSED |
| R10 | 542 | 1878 | 5 | 1 | 4 (chung + K32) | 4 | UNASSESSED |
| R11 | 631 | 1920 | 2 | 1 | 3 (chung) | 3 | UNASSESSED |
| R12 | 574 | 1871 | 4 | 1 | 5 (chung + K20 K27) | 4 | UNASSESSED |
| R13 | 523 | 1924 | 5 | 1 | 6 | 5 | UNASSESSED |
| R14 | 605 | 1995 | 8 | 1 | 14 | 14 | UNASSESSED |
| R15 | 665 | 1951 | 4 | 1 | 9 | 7 | UNASSESSED |
| R16 | 637 | 1837 | 3 | 1 | 4 (chung + K25) | 4 | UNASSESSED |
| R17 | 616 | 1909 | 2 | **0** | 4 (chung + K25) | 4 | UNASSESSED |
| R18 | 709 | 1851 | 3 | 1 | 4 (chung + K25) | 4 | UNASSESSED |
| R19 | 632 | 1853 | 4 | 2 | 7 | 6 | UNASSESSED |
| R20 | 645 | 1883 | 2 | 1 | 4 (chung + K26) | 4 | UNASSESSED |
| R21 | 699 | 1874 | 5 | 2 | 5 (chung + K25 K35) | 4 | UNASSESSED |
| R22 | 524 | 1817 | 2 | 1 | 4 (chung + K35) | 3 | UNASSESSED |
| R23 | 654 | 1888 | 9 | 1 | 4 (chung + K28) | 4 | UNASSESSED |
| R24 | 609 | 1883 | 3 | 1 | 4 (chung + K34) | 4 | UNASSESSED |
| R25 | 625 | 1925 | 1 | 1 | 3 (chung) | 3 | UNASSESSED |
| R26 | 654 | 1871 | 2 | 1 | 3 (chung) | 3 | UNASSESSED |
| R27 | 760 | 1934 | 6 | 1 | 3 (chung) | 3 | UNASSESSED |
| R28 | 659 | 1940 | 3 | 1 | 5 (chung + K28 K29) | 5 | UNASSESSED |
| R29 | 1229 | **0** | **0** | **0** | 3 (chung) | 3 | UNASSESSED |

## 3. Gap so với mục 13.4 và 5.5–5.6

| ID | Gap | Ảnh hưởng | Vai |
|---|---|---|---|
| G2-01 | Chưa có store `role_dossier` (thẻ hiện là văn bản Tri thức, không có ID liên kết) | Không truy xuất được dossier theo task (mục 17) | tất cả |
| G2-02 | Chưa có competency record nào ở thang L1–L7 | Không route task theo năng lực đã kiểm được (mục 6.1). Mọi giao việc đang dựa vào chức danh | tất cả |
| G2-03 | Curriculum seed ELITE dùng thang L1–L6 riêng (L1 "giải thích nguyên lý" … L6 "capstone theo X06"), **khác** L1–L7 canonical (Recognition … Innovation) | Không được dùng seed làm level. Chỉ dùng làm nguồn ý tưởng bài học | R01–R28 |
| G2-04 | Chưa có knowledge graph: node (role, skill, lesson, check, source…) và edge (USED_BY, VALIDATED_BY, FAILS_WHEN…) | Bài học K không lan sang vai liên quan theo cạnh (mục 5.6) | tất cả |
| G2-05 | 6 vai không có bài học riêng nghề | Ở các vai này, AI đang làm theo kiến thức chung, chưa có căn cứ đã học | R03, R11, R25, R26, R27, R29 |
| G2-06 | R29 chưa có curriculum, tài nguyên, nhánh FD01–FD16 chưa có learning unit | Gọi R29 thì chưa có bài kiểm năng lực | R29 |
| G2-07 | R17 không có dòng trong `tai-nguyen-28-vai.md` | Thiếu nguồn tài nguyên khi cần R17 | R17 |
| G2-08 | Chưa có gap record theo mẫu 5.5 (gap_id, required/observed level, lab plan, cost…) | Không có dashboard coverage cho Dũng | tất cả |

## 4. Đề xuất bước 2 (CHƯA làm, chờ Dũng duyệt)

**Đ1. Schema trong `studio.db`.** Thêm bảng `role_dossier`, `competency`, `gap`, `kg_node`, `kg_edge` vào store hiện có, không tạo DB mới (mục 5.1, 5.6).
- Dossier chỉ trỏ tới thẻ bằng ID và hash, không chép nội dung.
- Có test append-only và test truy xuất theo scope.

**Đ2. Seed 29 dossier ở trạng thái `UNASSESSED`.** Lấy từ thẻ vai + trường mục 13.4.
- Nối các luật K01–K36 thành node `lesson`.
- Nối mã kiểm thành node `check` với cạnh `VALIDATED_BY`.
- Nối vai với bài học bằng cạnh `USED_BY`.
- Không gán level nào.

**Đ3. Ghi 8 gap ở mục 3 thành gap record.** Thêm một báo cáo coverage (render từ store) cho Dũng.

**Đ4. Lab competency đầu tiên** (cần Dũng chọn, có tốn thời gian render và đo). Gợi ý gắn với video BĐS đang làm:
- (a) R14 + R29: dấu tiếng Việt và độ đọc của caption khi chuyển động (FD08, FD10, FD14). Mục tiêu L3 trên fixture footage thật.
- (b) R19 + R21: SFX và ducking (K24, K25). Mục tiêu L3 có số đo LUFS.
- (c) Một trong 6 vai chưa có bài học riêng, ví dụ R26/R27 soát QC.
