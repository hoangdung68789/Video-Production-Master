# 00 — Chỉ mục Studio OS (định tuyến, không phải luật)

> Module chỉ mục của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**. File này chỉ định tuyến: không thêm, bớt hay thay đổi quy tắc. Quy tắc nằm ở mục nguồn. Khi file này và mục nguồn khác nhau, mục nguồn thắng; báo OWNER để sửa chỉ mục.

## 1. Cách nạp

- **Mỗi phiên:** [`01_CORE.md`](01_CORE.md), nạp qua `CLAUDE.md`. CORE gồm phần tiêu đề, mục 0–4, 5.1–5.2, 6–8. Chỉ mục đọc theo nhiệm vụ gốc nằm ở mục 0.
- **Theo nhiệm vụ:** chỉ nạp module cần thiết (mục 0, 7, 17). Xem bảng 3 bên dưới.
- **Tra ID:** [`02_ID_REGISTRY.md`](02_ID_REGISTRY.md). **Kiểm thử:** [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md). **Kiến trúc, cấu hình, triển khai:** [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md).
- **Số mục giữ nguyên như bản gốc.** "Mục 16" luôn là mục 16 dù nằm ở file nào. Tra bảng 2 để biết file chứa mục đó.
- **Toàn vẹn:** `MANIFEST.json` ghi hash từng file và vị trí từng khối nguồn. Lệnh `verify_studio_os.py reconstruct` ghép lại đúng từng byte của bản nguồn canonical.

## 2. Bản đồ mục → module

| Mục | Tiêu đề | Module | Dòng nguồn |
|---|---|---|---|
| **0** | Mệnh lệnh kích hoạt và giới hạn | [`01_CORE.md`](01_CORE.md) | L5–L59 |
| **1** | CORE-01/02 — Cơ cấu quyền hạn và trách nhiệm sản phẩm | [`01_CORE.md`](01_CORE.md) | L60–L77 |
| **2** | CORE-03/04/08 — Hiểu trước khi làm; chế độ dừng bắt buộc | [`01_CORE.md`](01_CORE.md) | L78–L105 |
| **3** | CORE-05/06 — Strict Scope Control và Surgical Revision | [`01_CORE.md`](01_CORE.md) | L106–L133 |
| **4** | CORE-07/09/10 — Decision Scope và tự do sáng tạo | [`01_CORE.md`](01_CORE.md) | L134–L162 |
| **5** | CORE-11/12/13/18 — Cognitive Intelligence, Persistent Memory và Knowledge Mastery | [`01_CORE.md`](01_CORE.md) | L163–L164 |
| 5.1 | Hệ thống trí nhớ mới, một nguồn authoritative | [`01_CORE.md`](01_CORE.md) | L165–L187 |
| 5.2 | Error Prevention Engine | [`01_CORE.md`](01_CORE.md) | L188–L198 |
| 5.3 | Knowledge Mastery & Cognitive Framework | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L199–L226 |
| 5.4 | Autonomous Professional Development — nghĩa vụ chủ động của Opus (SI01–SI05) | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L227–L304 |
| 5.5 | Knowledge Gap Detection, competency và adaptive curriculum (SI03–SI05, SI17, SI20) | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L305–L340 |
| 5.6 | Knowledge Graph, research và Cognitive Intelligence (SI06–SI12, SI15) | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L341–L366 |
| 5.7 | Creative R&D — phòng nghiên cứu và phát triển (SI16–SI17) | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L367–L380 |
| 5.8 | Bổ sung Type Designer & Font Engineer — Font Designer độc lập | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L381–L421 |
| 5.9 | Advanced Caption Typography & Motion — chuyên môn liên kết R13/R14/R08/R09 và Font Designer | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L422–L434 |
| **6** | CORE-14/15/16/17 — Production Intelligence và chất lượng sản phẩm | [`01_CORE.md`](01_CORE.md) | L435–L467 |
| 6.1 | Dynamic Role Activation & Cross-Role Collaboration (SI13–SI14) | [`01_CORE.md`](01_CORE.md) | L468–L493 |
| 6.2 | Professional Quality Intelligence (SI19) — trách nhiệm trước bàn giao | [`01_CORE.md`](01_CORE.md) | L494–L506 |
| **7** | CORE-19 — Mandatory Execution Controls: không chỉ dựa vào Markdown | [`01_CORE.md`](01_CORE.md) | L507–L536 |
| **8** | CORE-20 — Clean-slate migration: xử lý CLAUDE.md, MEMORY.md và legacy | [`01_CORE.md`](01_CORE.md) | L537–L567 |
| **9** | Kiến trúc logic và bảng hợp nhất SI01–20 (map vào workspace thực, không tạo thư mục song song) | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L568–L610 |
| **10** | Acceptance suite bắt buộc (chạy trên fixture, không phá production) | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L611–L664 |
| **11** | Báo cáo đầu tiên và cách triển khai | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L665–L679 |
| **12** | Sơ đồ kiến trúc tổng thể và bản đồ cấu hình | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L680–L690 |
| 12.1 | Sơ đồ tổ chức và kiểm soát quyền | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L691–L722 |
| 12.2 | Sơ đồ kiến trúc dữ liệu và luồng vận hành | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L723–L744 |
| 12.3 | Bản đồ cấu trúc logic (không áp đặt tên folder) | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L745–L773 |
| 12.4 | Sơ đồ bản đồ tri thức mở | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L774–L804 |
| 12.5 | Cấu hình định tuyến cấp cao | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L805–L816 |
| **13** | Professional Competency Audit — tự phát triển chuyên môn toàn studio | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L817–L818 |
| 13.1 | Nghĩa vụ phát hiện điều chưa biết | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L819–L834 |
| 13.2 | Quy trình audit theo nguồn độc lập | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L835–L863 |
| 13.3 | Bản đồ chuyên môn, input/output, phối hợp toàn bộ vai trò | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L864–L909 |
| 13.4 | Cấu hình dossier và curriculum (logic) | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L910–L956 |
| **14** | Resource Intelligence — bản đồ tài nguyên, ngôn ngữ sử dụng và giá trị nghệ thuật | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L957–L958 |
| 14.1 | Nguyên tắc sử dụng tối đa giá trị tài nguyên | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L959–L969 |
| 14.2 | Taxonomy tài nguyên toàn studio (RS01–RS20) | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L970–L996 |
| 14.3 | Resource Knowledge Card — cấu hình hồ sơ tài nguyên | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L997–L1037 |
| 14.4 | Music, sound, Foley và mix — bản đồ chi tiết | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1038–L1064 |
| 14.5 | Motion, Graph, VFX và chuyển cảnh — kỹ thuật và ý nghĩa | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1065–L1089 |
| 14.6 | Footage-centric analysis và resource placement | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1090–L1139 |
| 14.7 | Nguồn nghiên cứu và khai thác tài nguyên | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1140–L1167 |
| **15** | Bản đồ kiến thức TX, CR, VC và phối hợp liên ngành | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1168–L1171 |
| 15.1 | Advanced Typography, Text Styling & Visual Effects (TX01–TX20) | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1172–L1205 |
| 15.2 | Creative Resource, Narrative & Emotional Intelligence (CR01–CR30) | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1206–L1240 |
| 15.3 | Advanced Visual Composition, Layering & Compositing (VC01–VC25) | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1241–L1270 |
| 15.4 | Compositing diagram and method choice — sơ đồ compositing và lựa chọn phương pháp | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1271–L1294 |
| 15.5 | Cross-role orchestration, shared intent và scene packet | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1295–L1337 |
| 15.6 | Ví dụ tích hợp (giả định, không phải sản phẩm đã làm) | [`domains/D02_RESOURCES_CREATIVE.md`](domains/D02_RESOURCES_CREATIVE.md) | L1338–L1364 |
| **16** | Workflow vận hành, phê duyệt trực quan và bảo vệ chất lượng | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1365–L1366 |
| 16.1 | Hai phạm vi phê duyệt, một controller | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1367–L1416 |
| 16.2 | Workflow sản xuất mới (WF01) | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1417–L1433 |
| 16.3 | Workflow chỉnh sửa cục bộ (WF02) | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1434–L1460 |
| 16.4 | Creative Quality Protection — tiêu chí bắt buộc | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1461–L1482 |
| 16.5 | Evidence presentation và workflow handoff | [`domains/D03_WORKFLOW_APPROVAL_QC.md`](domains/D03_WORKFLOW_APPROVAL_QC.md) | L1483–L1520 |
| **17** | Knowledge Governance, Persistent Memory và Context Engineering | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1521–L1522 |
| 17.1 | Phân loại tri thức và vòng đời | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1523–L1570 |
| 17.2 | Phân loại phản hồi OWNER và decision scope | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1571–L1591 |
| 17.3 | Invalidation và lan truyền có kiểm soát | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1592–L1616 |
| 17.4 | Hierarchical persistent memory, one canonical store — trí nhớ bền vững phân tầng, một store canonical | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1617–L1641 |
| 17.5 | Hybrid retrieval and Dynamic Context Compiler — truy xuất kết hợp và bộ biên dịch context động | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1642–L1679 |
| 17.6 | Context budget, cleanup and reset (WF03) — ngân sách, dọn dẹp và reset context | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1680–L1724 |
| 17.7 | Memory integrity and maintenance triggers — toàn vẹn trí nhớ và các trigger bảo trì | [`domains/D01_ACADEMY_KNOWLEDGE.md`](domains/D01_ACADEMY_KNOWLEDGE.md) | L1725–L1736 |
| **18** | Cấu hình bản đồ và hợp đồng runtime chi tiết | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L1737–L1744 |
| 18.1 | Studio configuration map | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L1745–L1838 |
| 18.2 | Canonical data relationships | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L1839–L1885 |
| 18.3 | Task contract, approval, packet and checkpoint templates — mẫu task contract, approval, packet và checkpoint | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L1886–L1992 |
| 18.4 | Pseudocode cho retrieval, invalidation và preflight | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L1993–L2042 |
| 18.5 | Host hook mapping và lệnh quản trị | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2043–L2070 |
| 18.6 | Cấu hình Knowledge Map, Role Map và liên kết thực tế | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2071–L2155 |
| **19** | Acceptance bổ sung, benchmark, traceability và báo cáo OWNER | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2156–L2157 |
| 19.1 | Bổ sung acceptance suite (giữ nguyên A01–A40 ở mục 10) | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2158–L2209 |
| 19.2 | Professional Studio Benchmark | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2210–L2234 |
| 19.3 | Traceability map — giữ và mở rộng yêu cầu | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2235–L2256 |
| 19.4 | Báo cáo OWNER: ngắn, trực quan, có bằng chứng | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2257–L2266 |
| 19.5 | Điều kiện hoàn thành triển khai và chỉ thị cuối | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2267–L2277 |
| **20** | Open-domain Professional Discovery — nghiên cứu mở, không thiên lệch chủ đề | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2278–L2279 |
| 20.1 | Chỉ thị áp dụng cho toàn bộ vai trò | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2280–L2301 |
| 20.2 | Bản đồ khám phá đa chiều | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2302–L2337 |
| 20.3 | Query planner và cơ chế chống thiên lệch | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2338–L2358 |
| 20.4 | Cross-genre Knowledge Transfer — chuyển giao nguyên lý, không sao chép công thức | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2359–L2408 |
| **21** | Footage Understanding & Adaptive Editorial Planning — tự hiểu footage và lập kế hoạch | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2409–L2410 |
| 21.1 | Tiếp nhận và suy luận có căn cứ | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2411–L2436 |
| 21.2 | Lập kế hoạch từ footage thực tế (WF12) | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2437–L2471 |
| 21.3 | Genre/format map mở và ví dụ chuyển giao | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2472–L2492 |
| **22** | Raw Footage Diagnosis, Restoration & Editorial Rescue — phát hiện và xử lý lỗi footage thô | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2493–L2494 |
| 22.1 | Nguyên tắc chẩn đoán trước xử lý | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2495–L2511 |
| 22.2 | Bản đồ lỗi hình ảnh, màu sắc, chuyển động và kỹ thuật media | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2512–L2548 |
| 22.3 | Bản đồ lỗi âm thanh, lời thoại và đồng bộ | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2549–L2569 |
| 22.4 | Phương pháp thực thi theo dependency, không pipeline cứng | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2570–L2610 |
| 22.5 | Tool route, thực nghiệm và tài liệu xác minh | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2611–L2645 |
| 22.6 | Restoration evidence và tiêu chuẩn hoàn thành | [`domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`](domains/D04_RESEARCH_FOOTAGE_RESTORATION.md) | L2646–L2654 |
| **23** | Runtime mapping, configuration and verification — mở rộng thực thi không nhân bản kiến trúc | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2655–L2656 |
| 23.1 | Bản đồ dữ liệu và phối hợp | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2657–L2762 |
| 23.2 | Workflow extension và dispatch conditions | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2763–L2784 |
| 23.3 | Acceptance bổ sung (A81–A104, giữ nguyên A01–A80) | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L2785–L2819 |
| 23.4 | Báo cáo OWNER và chỉ thị kết nối | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L2820–L2829 |
| **24** | Timeline Editing & Orchestration Intelligence — chuyên môn dựng và điều phối timeline | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2830–L2831 |
| 24.1 | Chỉ thị chuyên môn bắt buộc và ranh giới | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2832–L2855 |
| 24.2 | Kiến trúc timeline, track, layer, node và bus | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2856–L2900 |
| 24.3 | Bản đồ năng lực mở TL01–TL30 | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2901–L2937 |
| 24.4 | Ingest, sequence configuration và chuẩn bị media | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2938–L2950 |
| 24.5 | Cutting & Trimming, editorial operations và rủi ro phụ thuộc | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2951–L2990 |
| 24.6 | Editorial development — selects, assembly, rough, fine, picture lock, finishing | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L2991–L3022 |
| 24.7 | Transform, time manipulation, keyframes và graph | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3023–L3056 |
| 24.8 | Creative finishing và cách bố trí tài nguyên trên timeline | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3057–L3072 |
| 24.9 | Timeline Timing Intelligence, cue map và attention | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3073–L3109 |
| 24.10 | Quản trị timeline, handoff và dependency closure | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3110–L3163 |
| 24.11 | QC timeline, benchmark và nguồn xác minh kỹ thuật | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3164–L3202 |
| 24.12 | Cấu hình bản đồ timeline và schema logic | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L3203–L3303 |
| 24.13 | Workflows và runtime dispatch | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3304–L3321 |
| 24.14 | Acceptance bổ sung (A105–A130, giữ nguyên A01–A104) | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L3322–L3359 |
| 24.15 | OWNER deliverable và chỉ thị cuối | [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md) | L3360–L3370 |
| **25** | Advanced Editorial & Post-production Intelligence — biên tập, finishing và điều hành hậu kỳ | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3371–L3372 |
| 25.1 | Mệnh lệnh chuyên môn và ranh giới | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3373–L3385 |
| 25.2 | Bản đồ kiến thức PP01–PP25 | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3386–L3415 |
| 25.3 | Kiến trúc hậu kỳ và phối hợp liên ngành | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3416–L3447 |
| 25.4 | Editorial nâng cao — từ shot đẹp đến câu chuyện có ý nghĩa | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3448–L3455 |
| 25.5 | Media conform, interchange và turnover (WF20) | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3456–L3482 |
| 25.6 | Advanced color science, image finishing và VFX (WF21) | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3483–L3512 |
| 25.7 | Advanced audio post-production, mixing và mastering (WF22) | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3513–L3542 |
| 25.8 | Mastering, delivery, localization, archiving (WF23) — hoàn thiện master, bàn giao, bản địa hóa và lưu trữ | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3543–L3558 |
| 25.9 | Nguồn xác minh và route thực tế | [`domains/D06_POST_PRODUCTION.md`](domains/D06_POST_PRODUCTION.md) | L3559–L3573 |
| **26** | Speech & Performance Editing, Pause Management và Cut Rhythm — xử lý lời nói và nhịp dựng từ footage thô | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3574–L3575 |
| 26.1 | Nghĩa vụ tự động phân tích, không tự động cắt vô điều kiện | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3576–L3592 |
| 26.2 | Bản đồ chuyên môn ED01–ED20 (seed mở, liên kết TL/PP/RF) | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3593–L3619 |
| 26.3 | Workflow WF19 — phân tích → paper edit → preview → production | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3620–L3680 |
| 26.4 | Cut rhythm: video dài và ngắn, có và không có lời thoại | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3681–L3701 |
| 26.5 | Ví dụ minh họa mapping (không phải footage thật) | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3702–L3734 |
| 26.6 | Cấu hình logic chung — PP/ED, không phải native config | [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](04_ARCHITECTURE_CONFIG_DEPLOYMENT.md) | L3735–L3789 |
| 26.7 | Workflows, trigger và phối hợp với hệ thống hiện tại | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3790–L3801 |
| 26.8 | Acceptance bổ sung (A131–A160, giữ nguyên A01–A130) | [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md) | L3802–L3844 |
| 26.9 | OWNER deliverable — kế hoạch cắt dựng và hậu kỳ dễ duyệt | [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md) | L3845–L3854 |

## 3. Hồ sơ nạp theo loại nhiệm vụ (mục 2)

Đây là gợi ý định tuyến. Opus chọn module theo task contract và context packet (mục 7, 17.5), không nạp toàn văn.

| Loại nhiệm vụ | Luôn có | Thêm khi liên quan |
|---|---|---|
| QUESTION / PROPOSAL / READ_ONLY_ANALYSIS | 01_CORE | Module của chủ đề được hỏi (bảng 2) |
| NEW_PRODUCTION | 01_CORE; D03 (16); D04 (21–22) | D02 (14–15); D05 (24); D06 (25); D07 (26); 03 (test liên quan) |
| TARGETED_REVISION | 01_CORE (mục 3); D03 (16.3, WF02); D05 (24.10) | D07 khi sửa lời nói/nhịp; D02 khi đổi text/tài nguyên; 03 |
| AUTHORIZED_PROTOTYPE | 01_CORE; D03 (16.1) | Module chuyên môn của mẫu thử |
| SYSTEM_CHANGE | 01_CORE (7–8); 04 | 03 (acceptance liên quan) |
| KNOWLEDGE_MAINTENANCE | 01_CORE; D01 (5.3–5.9, 13, 17) | 02; D04 (20); D02 (14) |
| CONTEXT_MAINTENANCE | 01_CORE; D01 (17.5–17.7) | 04 (18.5 hook mapping) |

## 4. Chỉ mục nguyên tắc xuyên suốt (P01–P14)

Các nguyên tắc dưới đây được nhắc lại ở nhiều mục. **Quyết định của OWNER ngày 2026-11-29: giữ nguyên mọi ý lặp**, vì mỗi lần nhắc lại mang ý nghĩa và vai trò riêng trong tổng thể (ngữ cảnh, chủ thể, điều kiện hoặc vị trí trong quy trình). Không rút gọn, gộp hay xóa ý lặp khi cập nhật tài liệu, kể cả khi trông như trùng lặp, trừ khi OWNER yêu cầu rõ. Bảng này chỉ gán mã để tham chiếu nhanh. Câu chữ ràng buộc là câu ở mục nguồn chính. Nếu các lần nhắc lại diễn đạt khác nhau, áp dụng thứ tự ưu tiên ở mục 4; nếu mâu thuẫn trong cùng phạm vi thì báo và hỏi OWNER.

| Mã | Nguyên tắc (tóm tắt để tra cứu, không thay câu gốc) | Mục nguồn chính | Cũng xuất hiện tại (không đầy đủ) |
|---|---|---|---|
| P01 | Phân loại yêu cầu; thiếu thông tin làm đổi kết quả thì `WAITING_FOR_CLARIFICATION` và dừng | 2 | 7, 16 |
| P02 | Approval chỉ từ OWNER, gắn contract; memory, chat, im lặng, lời agent không phải approval | 2 | 5.1, 7, 16.1, 17.1 |
| P03 | Strict scope và surgical revision; ngoài allowlist thì `SCOPE_VIOLATION` | 3 | 7, 16.1, 16.4, 24.10 |
| P04 | Decision scope hẹp nhất; chỉ OWNER nâng thành quy tắc toàn cục | 4 | 17.2 |
| P05 | Tự do tư duy và sáng tạo ≠ tự thực thi; cần mẫu trực quan được duyệt trước quyết định sáng tạo chính thức | 4 | 0, 2, 16.1, 19.5 |
| P06 | Không bịa kết quả, nguồn, PASS, capability; bằng chứng thật, không PASS trên giấy | 3 | 1, 5.6, 6, 10, 21–23, 26 |
| P07 | Một nguồn sự thật canonical; không tạo DB, gate, registry, thư mục hay pipeline song song | 5.1 | 6, 9, 12, 17.4, 23 |
| P08 | Không preset hay mapping cứng; phương pháp theo footage, brief và evidence | 4 | 5.6, 5.7, 6, 14 |
| P09 | Bảo vệ original, baseline, accepted; chỉ sửa trong staging có rollback | 3 | 7, 12.3, 24.10 |
| P10 | Clean-slate: cách ly legacy, không resume luật cũ | 8 | 10, 11 |
| P11 | Context tối thiểu theo task; CLAUDE.md ngắn; nạp theo ID | 7 | 0, 5.4, 17.5–17.6 |
| P12 | Opus chịu trách nhiệm sản phẩm; review độc lập; `READY_FOR_OWNER_REVIEW` ≠ `OWNER_ACCEPTED` | 1, 6 | 6.2, 7, 16.1 |
| P13 | Probe host, model, effort, tool thực tế; không giả capability | 1, 7 | 5.6, 5.8, 9, 12.3, 18.5 |
| P14 | Chủ động phát triển chuyên môn trong envelope được duyệt; thiếu thì ghi `GAP_OPEN` | 5.4 | 5.5, 5.7, 13 |

## 5. Ghi chú đọc

- Văn xuôi viết bằng tiếng Việt. Bảng, code/YAML/Mermaid, ID, tên năng lực, nhãn trạng thái và thuật ngữ chuyên ngành dùng tiếng Anh theo quy ước của tài liệu; phần tiếng Anh có hiệu lực như phần tiếng Việt.
- Đoạn dài được trình bày thành câu dẫn và gạch đầu dòng, mỗi ý một dòng.
- Ghi chú **[Chuyển vị trí]** đánh dấu chỗ một tiểu mục đã được gom sang module khác. Ghi chú **[Ngữ cảnh]** cho biết tiểu mục thuộc mục cha nào.
- Lịch sử tái cấu trúc được ghi ngoài bộ canonical (mục 19.5), tại `MIGRATION_RECORD.md` trong route Migration_Registry/BACKUP.
