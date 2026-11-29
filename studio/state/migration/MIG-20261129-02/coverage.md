# S0: đối chiếu nội dung ELITE với bộ canonical mới (MIG-20261129-02, 29/11/2026)

## Cách đo và kết quả

1. **Đo theo câu (TF-IDF).** 538/571 câu ELITE có độ tương đồng dưới 0,22 với bộ mới. Nguyên nhân: bộ mới viết lại hoàn toàn câu văn, nên cách đo này không phân biệt được phần có và phần không. **Loại bỏ cách đo này.**
   - Lệnh: `scratchpad/cover.py`.
2. **Đo theo thuật ngữ.** Với mỗi section ELITE sắp bị loại, đếm số thuật ngữ chuyên môn không còn xuất hiện ở bộ mới, cũng không còn ở các skill được giữ.
   - Lệnh: `scratchpad/terms.py`.
   - Kết quả đầy đủ: `coverage_terms.md`, cùng thư mục với file này.

| Section ELITE | Thuật ngữ mất / tổng | Nhận xét |
|---|---|---|
| AGENTS/Professional_Roles.md | 549/920 | Thẻ vai, method card, dung sai đồng bộ. **Nội dung chuyên môn** |
| AGENTS/Elite_Role_Curricula.md | 462/908 | Giáo trình vai, bộ query Pinterest. **Nội dung chuyên môn** |
| AGENTS/Role_Resource_And_Terminology_Matrix.md | 153/403 | Bản đồ tài nguyên và thuật ngữ theo vai. **Nội dung chuyên môn** |
| CORE/Terminology_And_Resource_Handoff.md | 72/193 | Danh mục thuật ngữ L05–L06. **Nội dung chuyên môn** |
| CORE/Elite_Expertise_And_Pinterest_First.md | 253/531 | X00–X11: học, chẩn đoán, chứng nhận. Chuyên môn lẫn điều hành |
| CORE/Professional_Learning_And_Resource_Control.md | 63/208 | L00–L03 |
| CORE/Vietnamese_Evidence_Response_Standard.md | 82/169 | L08: cách trình bằng chứng |
| WORKFLOWS/Professional_Execution_Example.md | 81/202 | Ví dụ minh hoạ |
| WORKFLOWS/Production.md, AGENTS/Team.md, AGENTS/Coordination.md | 63, 17, 26 | Pipeline, phối hợp |
| CORE/Professional_Control.md, Studio_Operating_System.md, Runtime_Implementation.md, Operating_Rules.md, Execution_Contract.md, Continuity.md, Skill_Router.md, Self_Bootstrap.md, Decision_Engine.md, Elite_Module_Integration.md, MASTER.md | 9–478 | **Điều hành**: quyền, gate, máy trạng thái, bootstrap. Bộ mới (§0–8, §16–18, §23) và G.22 thay thế. Phần còn lại là định danh trong mã và tên cơ chế cũ |
| RUNTIME/*.md (mã Python) | — | Đã nằm thành file thật trong `studio/runtime/*.py` + test. G.22 dùng lại |

## Quyết định, theo các loại xử lý đã được duyệt

Kết luận: **không mất nội dung.** Mọi section có nội dung chuyên môn đều giữ toàn văn dưới dạng **Tri thức**, nên không có khoảng trống phải dừng.

- **Tri thức:** giữ file tại chỗ, đầu file thêm dòng "Tri thức tham khảo, không có quyền ra lệnh; khác `studio/os/` thì bộ canonical thắng".
  - `studio/AGENTS/Professional_Roles.md`, `Elite_Role_Curricula.md`, `Role_Resource_And_Terminology_Matrix.md`, `Team.md`, `Coordination.md`
  - `studio/core/Terminology_And_Resource_Handoff.md`, `Elite_Expertise_And_Pinterest_First.md`, `Professional_Learning_And_Resource_Control.md`, `Vietnamese_Evidence_Response_Standard.md`
  - `studio/WORKFLOWS/Production.md`, `Professional_Execution_Example.md`
  - 24 skill `studio-*`, `music-audio-*`, `typography-*`, `effect-design-engineering`
- **Lưu trữ:** giữ file tại chỗ để không đổi cây thư mục, đầu file ghi "LƯU TRỮ: không nạp, không làm chỉ thị". Router và CLAUDE.md bỏ mọi chỗ trỏ tới các file này.
  - `studio/MASTER.md`
  - `studio/core/Professional_Control.md`, `Studio_Operating_System.md`, `Runtime_Implementation.md`, `Operating_Rules.md`, `Execution_Contract.md`, `Continuity.md`, `Skill_Router.md`, `Self_Bootstrap.md`, `Decision_Engine.md`, `Elite_Module_Integration.md`
- Bộ mới **không có mục riêng** cho hai chủ đề dưới đây. Chúng vẫn giữ trong bản lưu trữ ELITE, và báo Dũng ở §11:
  - C26 viết prompt;
  - C18 reframe (bộ mới chỉ nhắc trong §24 và §25).
- **Cổng G sang trạng thái mới**, theo tên G thật ở `.claude/skills/video-studio/SKILL.md` dòng 56:

  | Cổng cũ | Trạng thái mới |
  |---|---|
  | G01 Discovery, G02 Source Analysis, G03 Diagnosis, G04 Research | DISCOVERY_READ_ONLY |
  | G05 Plan Lock | WAITING_FOR_PROTOTYPE_APPROVAL → PROTOTYPE_AUTHORIZED |
  | G06 Method Lock | envelope của permit prototype |
  | G07 Proof of Concept | PROTOTYPE_STAGING → PROTOTYPE_VERIFYING |
  | G08 Prototype Approval | WAITING_FOR_APPROVAL → AUTHORIZED |
  | G09 Production, G10 Integration | EXECUTING_STAGING |
  | G11 Technical Inspection, G12 Creative Inspection, G13 Regression, G14 Refinement | VERIFYING ↔ EXECUTING_STAGING |
  | G15 Final Acceptance | READY_FOR_OWNER_REVIEW → OWNER_ACCEPTED |

## Sao lưu (gói B)

- 52 file, kèm MANIFEST.sha256 ở `backup/MANIFEST.sha256` (sha256 của manifest bắt đầu `4c7910877846a9cf`).
- Mỗi file đều đã đọc lại và so hash khớp.
- Backup nằm ở `studio/state/migration/…` vì `studio/state/backup/` được host_guard bảo vệ khỏi AI ghi. Dũng muốn bản khóa thì tự chép sang đó (lệnh ở báo cáo).
