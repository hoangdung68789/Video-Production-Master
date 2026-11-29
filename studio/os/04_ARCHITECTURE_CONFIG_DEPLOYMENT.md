# 04 — Kiến trúc, cấu hình logic, schema, mapping runtime và triển khai

> **Module `04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 9; mục 11; mục 12; mục 18; mục 23 (mở đầu), 23.1, 23.2, 23.4; mục 24.12; mục 26.6.
>
> **Nạp khi:** Khi SYSTEM_CHANGE, migration, mapping vào workspace/host, hook, schema hoặc cấu hình.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L568-L610 -->
## 9. Kiến trúc logic và bảng hợp nhất SI01–20 (map vào workspace thực, không tạo thư mục song song)

- CONTROL hiện hữu: Constitution, Owner_Approvals, Request_Contracts, Decision_Scope, Model_Router, Role_Router, Creative_Intent, Migration_Registry, Enforcement_Policy.
- MEMORY hiện hữu: schema/index, project state, decision/preference/experience/failure/learning/competency records, checkpoints; một DB canonical cho từng loại state.
- KNOWLEDGE hiện hữu: source records (Pinterest-first), glossary, principles, methods, practical labs, transfer benchmarks, tool capability, creative experiments, cross-role lessons.
- RUNTIME hiện hữu: approval state machine, context resolver, memory broker, scope validator, task dispatcher, permission broker, diff validator, evidence collector, recovery; tái sử dụng/replace có kiểm thử, không nhân đôi.
- QC/TEST hiện hữu: contract checks, negative tests, media/timeline validators, creative benchmarks, regression fixtures. PROJECT: brief, shared intent, task contract, baseline refs, candidate/staging, evidence, review; giữ artifact routes theo registry. BACKUP: legacy archive inert, manifest, migration rollback; ngoài active load scope và worker write scope.

Đây là chức năng logic, không phải tên folder bắt buộc. Resolve các tên thực và các cập nhật mới của OWNER trước khi tạo folder; lazy initialization, stable IDs, canonical registry, không tự phát mkdir; nếu thiếu route, đề xuất thay đổi registry. Không áp đặt thêm cấu trúc trùng với file OWNER đã sửa.


| ID | Capability cấp studio | Nguồn canonical / điểm tích hợp |
|---|---|---|
| SI01 | Autonomous Professional Discovery | 5.4, role registry, gap detection |
| SI02 | Professional Academy | 5.4, role dossiers/curriculum |
| SI03 | Knowledge Gap Detection | 5.5, failure/QC events |
| SI04 | Professional Competency Matrix | 5.5, verified competency records |
| SI05 | Adaptive Curriculum Development | 5.5, prerequisite DAG/backlog |
| SI06 | Cross-Role Knowledge Graph | 5.6, existing memory/knowledge broker |
| SI07 | Cognitive Intelligence | 5.3/5.6, decision methods |
| SI08 | Artistic Intelligence | 5.6/6, art direction and critique |
| SI09 | Creative Intelligence | 4/5.6/6, approved exploration |
| SI10 | Emotional & Narrative Intelligence | 6, shared creative intent |
| SI11 | Tool Mastery Intelligence | 5.6, capability probe/engine registry |
| SI12 | Resource Intelligence | 5.6/6, asset registry/rights |
| SI13 | Dynamic Role Activation | 6.1, role router and task contracts |
| SI14 | Cross-Role Collaboration | 6.1, handoff/DAG/feedback |
| SI15 | Professional Research Intelligence | 5.3/5.6, Pinterest-first evidence |
| SI16 | Creative Research & Development | 5.7, approved R&D staging |
| SI17 | Practical Experimentation & Benchmarking | 5.5/5.7, labs/fixtures |
| SI18 | Persistent Contextual Memory | 5.1/5.2, scoped retrieval/recovery |
| SI19 | Professional Quality Intelligence | 6/6.2, existing QC/gates |
| SI20 | Continuous Competency Improvement | 5.4/5.5/5.7, feedback/revalidation |

**Runtime binding:** map từng capability vào component hiện hữu, record owner/controller, schema/interface, input/output, trigger, validation/evidence, permission, status, dependencies và test IDs; không dùng bảng này làm 20 dịch vụ độc lập.

- Academy/gaps/competency/graph nằm ở KNOWLEDGE/MEMORY canonical; curriculum/role dossier trong ROLES; R&D lab dùng fixture/staging routes đã đăng ký; CONTROL giữ role activation/curriculum policy/approval refs; QC/TEST giữ rubric/benchmarks; font engine/resource routes map vào ENGINES/LIBRARY/PROJECT theo registry thật.
- Không tạo folder mới chỉ vì module có tên mới.
- Font role registry phải bổ sung role/path/activation/skill/artifact routes, quyền và handoff; resolve ID trước khi ghi.
- Font originals và accepted assets read-only; generated font candidate trong attempt, publish bởi controller sau QA/approval.
- Không sửa timeline trực tiếp ngoài permit R23.
- Nếu thiếu cấu trúc cần thiết, đưa vào migration proposal cùng các thư mục OWNER đã cập nhật.

<!-- VPM:/SRC -->

<!-- VPM:SRC L665-L816 -->
## 11. Báo cáo đầu tiên và cách triển khai

Bắt đầu bằng audit read-only.

- Phản hồi tiếng Việt, cụ thể: cấu hình đang active, các file cũ gây xung đột, các yêu cầu/thư mục OWNER bổ sung, những gì chưa xác minh, model/effort support, capabilities, role inventory gồm Font Designer và bổ sung OWNER, baseline competency/gap dashboard (UNASSESSED nếu chưa test), SI01–20 mapping, R&D envelope đề xuất, curriculum ưu tiên theo job, proposed new architecture mapping, kế hoạch migration, phạm vi file thay đổi, phương án backup/rollback, acceptance tests và những câu hỏi thật sự cần chốt.
- Bổ sung kết quả kiểm toán mở toàn bộ role, bản đồ nguồn/tri thức/tài nguyên, chiến lược context và prototype, kế hoạch acceptance bổ sung mục 19 và 23; kiểm toán thiên lệch nghiên cứu, coverage liên thể loại, kế hoạch hiểu footage và raw restoration theo mục 20–22.
- **Dừng tại WAITING_FOR_APPROVAL.** Không tự sửa file trong bước này.
- Sau khi OWNER duyệt, triển khai theo từng phase trong contract (tri thức, prototype, production dùng permit riêng; mọi cấu hình mẫu ở mục 18 phải map vào host thực): (1) isolate legacy và bootstrap core runtime/memory/approval, (2) role registry + academy + competency/gaps + knowledge graph, (3) Font Designer/caption labs và các lab ưu tiên theo dự án, (4) dynamic handoffs + R&D + review/promotion, (5) acceptance fixture và pilot đã duyệt.
- Thứ tự có thể điều chỉnh theo dependencies và plan; không bỏ điều kiện an toàn/approval.
- Báo actual results và giới hạn; không chỉ xuất tài liệu rồi gọi là runtime đã hoạt động.

Tài liệu kỹ thuật tham khảo để xác minh host đang dùng (không giả định mọi tính năng được hỗ trợ): https://code.claude.com/docs/en/settings ; https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/hooks ; https://code.claude.com/docs/en/sub-agents . Kiểm phiên bản thực tế trước khi chọn cú pháp/công cụ.

---

## 12. Sơ đồ kiến trúc tổng thể và bản đồ cấu hình

**Quy ước:** tất cả sơ đồ Mermaid, bảng mapping, YAML, pseudocode và ví dụ dưới đây là đặc tả triển khai, không phải chứng cứ runtime đang hoạt động.

- Tên component/route là tên logic, resolve theo workspace thực và Folder Architecture Lock.
- Không tạo folder, service, DB, agent hay pipeline mới chỉ vì thấy tên trong sơ đồ.
- ID nhóm năng lực là seed mở, không là danh mục kiến thức đóng.
- Chỉ một nguồn sự thật canonical cho mỗi loại dữ liệu; các index, cache và context packet là dữ liệu dẫn xuất có thể rebuild.
- Đồ thị tri thức có thể có chu trình; DAG thực thi của một attempt phải không chu trình.
- Phản hồi lặp tạo attempt/handoff mới, không mở quyền tự động.

### 12.1. Sơ đồ tổ chức và kiểm soát quyền

```mermaid
flowchart TD
    O[OWNER: mục tiêu, quyền, duyệt mẫu, nghiệm thu] <--> P[Opus: CEO, Creative Director, Product Lead]
    O -->|Receipt xác thực| C[Trusted Controller và Permission Broker]
    P -->|Đề xuất contract| C
    P --> S[Sonnet: production và engineering]
    P --> H[Haiku: review độc lập]
    P --> R[Registry các chuyên môn, kích hoạt theo job]
    R --> A[Creative, Story, Art, Cinematography]
    R --> B[Footage, Edit, Graph, Motion, Effects, VFX]
    R --> T[Text, Typography, Font, Color]
    R --> U[Music, Sound, Dialogue, Mix, Master]
    R --> V[Technical, Timeline, Render, Reference, QA]
    C -->|Permit đúng phạm vi| E[Tool adapter và staging]
    S -->|Yêu cầu thao tác| C
    P -->|Yêu cầu thao tác| C
    E --> Q[Candidate và Evidence]
    Q --> H
    H -->|Review không tự cấp quyền| P
    Q --> C
    C -->|Đủ điều kiện review| O
```

Opus chịu trách nhiệm phát triển năng lực mọi role, nhưng không cần triệu tập mọi role vào một job.

- Một lead chịu trách nhiệm từng deliverable; role hỗ trợ được quyền đề xuất, phản biện và gửi handoff, không tự ghi phần không được giao.
- Haiku kiểm trên snapshot độc lập; nếu task vượt năng lực reviewer, Opus route thêm reviewer đủ chuyên môn và kiểm định deterministic, không đổi effort/model ngầm.
- Controller không được xem lời model là receipt của OWNER.
- Giới hạn thao tác phải bao phủ cả child process, tool bên ngoài và GUI nếu được dùng.

### 12.2. Sơ đồ kiến trúc dữ liệu và luồng vận hành

```mermaid
flowchart LR
    I[Brief, footage, resources, phản hồi] --> D[Discovery và Task Contract]
    D --> X[Context Resolver và Role Router]
    X --> K[Knowledge và Memory Broker]
    K --> L[(Canonical SQLite hoặc state store đã audit)]
    K --> F[Asset và Evidence registry]
    K --> X
    X --> P[Role Context Packets]
    P --> W[Opus và chuyên gia được kích hoạt]
    W --> B[Controller và scoped tool broker]
    B --> S[Staging, lab, candidate]
    S --> Q[QC, diff, independent review]
    Q -->|Review và mẫu| O[OWNER]
    O -->|Receipt| B
    Q -->|Bài học có evidence| K
    L --> J[Checkpoint, journal, backup và recovery]
    J --> X
```

### 12.3. Bản đồ cấu trúc logic (không áp đặt tên folder)

```text
WORKSPACE THỰC TẾ — resolve theo registry và Folder Architecture Lock
  ENTRYPOINT     CLAUDE.md ngắn, link canonical, bootstrap, diagnostics
  CONTROL        policy, role/model router, approvals, task/intent, migration
  ROLES          dossier, competency refs, collaboration, activation, skills refs
  KNOWLEDGE      concepts, terms, methods, sources, prerequisites, curriculum, labs
  MEMORY         decisions, preferences, task state, lessons, failures, checkpoints
  LIBRARY        resource manifests, rights, probes, searchable indexes, originals
  ENGINES        adapter/capability registry, render/analysis tools đã kiểm chứng
  RUNTIME        broker, resolver, context compiler, validation, journal, recovery
  QC/TEST        fixtures, benchmark, rubrics, scope/media/knowledge validators
  PROJECT        brief, footage refs, baseline, attempts, preview, candidate, evidence
  BACKUP         immutable manifest, snapshots, legacy archive ngoài active load
```

| Route logic | Ghi bởi | Đọc bởi | Điều kiện |
|---|---|---|---|
| CONTROL | Controller/OWNER theo permit; proposal riêng của Opus | Mọi role theo scope | Worker không sửa policy/receipt; chặn ghi raw trái quyền |
| ROLES / KNOWLEDGE | Knowledge maintainer được cấp quyền | Role theo task | Draft/quarantine tách active; promote có evidence/reviewer |
| MEMORY | Broker có transaction | Resolver/role được phép | Decision receipt không đến từ text tự khai; không lưu secret |
| LIBRARY originals | Intake được phép | Role theo rights | Read-only cho production worker; derivative tách attempt |
| ENGINES | Technical Director theo system-change permit | Tool broker | Probe backend, path, quyền, output; không tự cài |
| PROJECT staging | Worker đúng contract | Lead/reviewer | ID attempt, range, allowlist, baseline hash |
| PROJECT accepted | Controller theo receipt | Role được phép | Không ghi đè; atomic promotion, rollback theo quyền |
| QC/TEST | Reviewer/lab runner | Opus/controller | Evidence thật, fixture không phá production |
| BACKUP | Trusted backup/recovery | Controller hạn chế | Không auto-load legacy; kiểm hash, restore test |

### 12.4. Sơ đồ bản đồ tri thức mở

```mermaid
flowchart TD
    K[Canonical Knowledge Graph] --> R[Role và competency]
    K --> C[Concept, scientific và artistic principles]
    K --> M[Method, technique, parameters]
    K --> T[Tool capability và backend]
    K --> A[Resource và rights]
    K --> N[Footage context và narrative function]
    K --> E[Source, lab, evidence, benchmark]
    K --> F[Failure, limitation, invalidation]
    R -->|REQUIRES| C
    R -->|USES| M
    M -->|IMPLEMENTED_BY| T
    M -->|USES| A
    A -->|SUITABLE_WHEN| N
    M -->|VALIDATED_BY| E
    M -->|FAILS_WHEN| F
    E -->|SUPPORTS_OR_REFUTES| C
    F -->|AFFECTS| R
    C -->|RELATED_TO| C
```

Bản đồ knowledge không chỉ liệt kê chủ đề: mỗi node phải có mô tả, điều kiện, nguồn và trạng thái; mỗi edge phải có ý nghĩa, provenance, phạm vi và evidence.

- `RELATED_TO` không tạo nghĩa vụ dùng; `REQUIRES` phải có lý do tiên quyết, kiểm vòng phụ thuộc khi compile curriculum.
- `SUITABLE_WHEN` chỉ là điều kiện gợi ý; không ép ánh xạ tài nguyên sang cảm xúc.
- Phân biệt fact, kỹ thuật, phương pháp, giả thuyết, quan sát, quyết định và sở thích.
- Một record có thể phục vụ nhiều role, dùng liên kết thay vì sao chép.

### 12.5. Cấu hình định tuyến cấp cao

| Job mode | Context bắt buộc | Artifact/permit | Gate kết thúc |
|---|---|---|---|
| QUESTION / PROPOSAL / READ_ONLY_ANALYSIS | Brief, policy, nguồn đọc được phép | Không mutation; concept/reference có nhãn | Báo cáo, proposal |
| AUTHORIZED_PROTOTYPE | Intent, footage ID, mục tiêu mẫu, quyền thử | Prototype permit, staging, style frame/preview | Chờ OWNER duyệt production |
| NEW_PRODUCTION | Brief, contract, creative approval khi có quyết định sáng tạo, competence/evidence | Production permit, candidate, diff, render | READY_FOR_OWNER_REVIEW |
| TARGETED_REVISION | Baseline, exact targets, protected elements, mẫu nếu creative | Revision permit, isolated patch | Scope validator + regression |
| SYSTEM_CHANGE | Audit, migration map, impact, rollback | System-change permit, fixture | Kiểm thử enforcement, OWNER cutover |
| KNOWLEDGE_MAINTENANCE | Gap, source, rights, knowledge scope | R&D/maintenance permit | Review/promote hoặc quarantine |
| CONTEXT_MAINTENANCE | Task state, active approvals, checkpoint policy | Maintenance permit; không media mutation | Restore verification |

<!-- VPM:/SRC -->

<!-- VPM:SRC L1737-L2155 -->
## 18. Cấu hình bản đồ và hợp đồng runtime chi tiết

**Cấu hình sau là schema logic và template mapping, không phải `.claude/settings.json` hợp lệ để copy trực tiếp.** Opus phải audit actual registry, feature support, host model/effort, permissions và schema trước khi sinh config native.

- Không tự phát minh model ID, hook matcher, event payload, permission, CLI command hoặc đường dẫn.
- Giữ technical version/revision metadata cho tương thích và truy xuất; tên tài liệu không đổi.
- Tất cả defaults có tính minh họa trừ mandatory controls, phải resolve trước dispatch.

### 18.1. Studio configuration map

```yaml
studio:
  canonical_instruction: VIDEO_PRODUCTION_MASTER_PROFESSIONAL_STUDIO_INTELLIGENCE.md
  language: vi
  role_registry: RESOLVE_EXISTING_CANONICAL
  storage_registry: RESOLVE_EXISTING_CANONICAL
  folder_registry: RESOLVE_EXISTING_CANONICAL
  default_mode: READ_ONLY_ANALYSIS
  owner_authority: EXPLICIT_SCOPED_RECEIPT
  preserve_originals: true
  deny_unapproved_mutation: true
  no_silent_fallback: true
  models:
    opus:
      requested_family: Opus 5.5
      requested_effort: xhigh
      responsibilities: [strategy, planning, difficult_execution, creative_direction, review]
    sonnet:
      requested_family: Sonnet 5.5
      minimum_effort: medium
      responsibilities: [production, coding, engineering, editing]
    haiku:
      requested_family: Haiku 5.5
      minimum_effort: medium
      responsibilities: [independent_review, evidence_audit]
    effective_model_ids: RESOLVE_AND_VERIFY
    effective_efforts: RESOLVE_AND_VERIFY
    unsupported: BLOCK_AND_PROPOSE
  controls:
    gate_authority: TRUSTED_CONTROLLER
    permit_kinds: [prototype, production, revision, system_change, research, knowledge_maintenance, context_maintenance]
    require_creative_visual_approval: true
    require_production_receipt: true
    require_scope_diff: true
    require_actual_evidence: true
    require_independent_review: true
    prevent_self_approval: true
    require_current_knowledge_guard: true
    require_fresh_context: true
    preserve_accepted_artifacts: true
    allow_unapproved_publish: false
  knowledge:
    academy_dimensions: AC01-AC24
    competency_scale: L1-L7
    studio_capabilities: SI01-SI20
    taxonomy_seeds: [FD01-FD16, CT01-CT20, RS01-RS20, FA01-FA16, TX01-TX20, CR01-CR30, VC01-VC25, RF01-RF46, TL01-TL30, PP01-PP25, ED01-ED20]
    timeline_intelligence_ref: SECTION_24
    postproduction_intelligence_ref: SECTION_25_AND_26
    open_domain_discovery_ref: SECTION_20_AND_23
    default_general_research_domain: NONE
    validated_cross_context_transfer_required: true
    extensible_taxonomy: true
    visual_research_primary: Pinterest
    visual_research_fallback: OTHER_AUTHORIZED_VISUAL_SOURCES_14_7_WITH_BLOCKER_RECORD
    independent_professional_audit: true
    mandatory_horizontal_gap_audit: true
    require_source_provenance: true
    require_practical_validation: true
    active_states: [VERIFIED, CONDITIONAL]
    conditional_predicate_required: true
    negative_guards_mandatory: true
    promotion_authority: SCOPED_MAINTENANCE_AND_INDEPENDENT_REVIEW
  retrieval:
    canonical_store: RESOLVE_EXISTING_SQLITE_OR_APPROVED_STORE
    methods: [exact_id, metadata, full_text, graph, optional_semantic]
    scope_filter_before_ranking: true
    mandatory_guards_outside_top_k: true
    invalidate_stale_packets: true
    progressive_disclosure: [D0, D1, D2, D3, D4, D5]
    context_budget: MEASURE_AND_RESOLVE_PER_JOB
    missing_required_context: SPLIT_OR_BLOCK
  recovery:
    checkpoint_before_mutation: true
    checkpoint_before_compaction: true
    reconcile_actual_state: true
    deny_stale_permit_replay: true
    preserve_pending_approval: true
    safe_cleanup_preserves_canonical_knowledge: true
    periodic_background_work: DISABLED_UNLESS_AUTHORIZED_AND_SUPPORTED
  review:
    quality_regression: REJECT_OR_OWNER_TRADEOFF_APPROVAL
    no_fake_evidence: true
    preserve_scope: true
    artifact_routes: RESOLVE_EXISTING_CANONICAL
```

`active_states` là default truy xuất production; ngoại lệ DEPRECATED chỉ khi có revalidation đúng điều kiện và approval cần thiết; không cho worker tự override.

- `checkpoint_before_mutation` là durable intent/operation journal và state checkpoint thích hợp trước mutation, không bắt snapshot toàn bộ media trước mỗi frame; bảo toàn original và baseline.
- Model names là mục tiêu của OWNER, không khẳng định effective host.
- Hook/broker enforce policy bằng actual permission và test; không coi YAML là hàng rào thật.

### 18.2. Canonical data relationships

```mermaid
erDiagram
    ROLE ||--o{ COMPETENCY : owns
    KNOWLEDGE ||--o{ COMPETENCY : assesses
    KNOWLEDGE ||--o{ KNOWLEDGE_EDGE : source_node
    KNOWLEDGE ||--o{ KNOWLEDGE_EDGE : target_node
    KNOWLEDGE ||--o{ VALIDATION : validated_by
    SOURCE ||--o{ VALIDATION : provenance
    VALIDATION ||--o{ EVIDENCE : references
    PROJECT ||--o{ TASK : contains
    TASK ||--o{ ATTEMPT : executes
    TASK ||--o{ APPROVAL : requires
    ATTEMPT ||--o{ CONTEXT_PACKET : uses
    ATTEMPT ||--o{ CHECKPOINT : saves
    ATTEMPT ||--o{ EVIDENCE : produces
    RESOURCE ||--o{ PLACEMENT : selected
    TASK ||--o{ PLACEMENT : plans
    KNOWLEDGE ||--o{ FAILURE_GUARD : constrains
    PROJECT ||--o{ DECISION : scopes
```

Cardinality minh họa quan hệ chính, không phải DDL hoàn chỉnh.

- Thực tế EVIDENCE, SOURCE, ROLE, RESOURCE, KNOWLEDGE và task có quan hệ nhiều-nhiều qua join tables.
- Không ép mỗi evidence phải gắn cả validation và attempt; evidence có origin type + valid foreign keys hoặc association table.
- Global decision có scope toàn cục explicit, không bắt buộc project FK.
- Không dùng polymorphic ref không kiểm tra tồn tại/ACL.
- Dùng migration transactional, unique stable IDs, referential checks, receipt và revision append-only; rebuild index từ canonical.
- Dữ liệu review độc lập không cho producer sửa.

| Logical record | Key / fields tối thiểu | Index và invariants |
|---|---|---|
| policy/decision/preference | ID, type, exact source, authority, scope, explicit global, receipt, effective/expiry, revision, state | scope+target, current active uniqueness; decision không cấp tool permission |
| knowledge | ID, claim, type, term, condition, status, source/evidence, backend, verified_at, review trigger, successor | status+scope+backend; FTS text, graph and negative guards |
| source/evidence | ID, URI or path, hash, provenance, accessed_at, observation/inference, rights, limitations | dedup hash, immutable original evidence refs |
| graph edge | ID, from/to IDs, type, scope, proof, status, applicability | from/type, to/type; require existing endpoints |
| competency/gap/lab | role, skill, actual/target L, evidence, evaluator, prerequisites, fixture, priority, status | role+skill+applicability; no level promotion without evidence |
| resource/placement | asset ID/hash, rights, properties, capability, narrative fit, shot/anchor, params, alternatives, risk | asset/category/rights; placement joins task, resource, shot |
| project/shot/intent | project/shot stable IDs, actual files, timebase, protected facts, source handles, intent, anchor IDs | project+shot, range/lineage checks |
| task/attempt/approval | mode, scope, baseline, contract hash, permit kind, OWNER receipt, expiry, worker, lease, state | one active lease per protected target unless disjoint allowlist proven |
| context packet | ID, task/role, selected records, mandatory guards, policy/knowledge generations, expiry, hashes | task+role+generation, cache invalidation on changed dependency |
| checkpoint/journal | ID, attempt, operation idempotency key, pending/committed status, file hash, receipt refs, next step | transactional unique op key; reconcile before retry |
| failure guard | technique/backend/predicate, expected/actual, root cause status, regression fixture, severity | condition/technique/backend, mandatory negative lookup |
| review/promotion | snapshot, independent reviewer, findings, actual tests, evidence, approval ref | reviewer cannot be producer for same verification lane; only broker promotes |

### 18.3. Task contract, approval, packet and checkpoint templates — mẫu task contract, approval, packet và checkpoint

```yaml
task_contract:
  request_id: REQUIRED
  raw_request_ref: REQUIRED
  mode: REQUIRED
  project_id: REQUIRED_IF_PROJECT
  deliverable_id: REQUIRED_IF_DELIVERABLE
  task_id: REQUIRED
  attempt_id: REQUIRED
  baseline_ref: REQUIRED_IF_MUTATION
  baseline_hash: REQUIRED_IF_MUTATION
  intent_ref: REQUIRED_IF_CREATIVE
  requested_changes: []
  allowed_targets: []
  allowed_ranges: []
  allowed_properties: []
  allowed_paths: []
  allowed_tools: []
  protected_elements: []
  proposed_not_authorized: []
  dependency_impacts: []
  plan_ref: REQUIRED_FOR_WRITES
  acceptance_criteria: []
  prototype_permit_ref: null
  approved_preview_refs: []
  creative_approval_ref: null
  permit_kind: REQUIRED_FOR_WRITES
  permit_ref: null
  policy_generation: REQUIRED
  knowledge_generation: REQUIRED
  required_knowledge_ids: []
  required_failure_guards: []
  context_packet_ids: []
  requested_model_effort: {}
  effective_model_effort: {}
  required_evidence: []
  budget_and_expiry: {}
  side_effect_policy: DENY_UNLESS_ALLOWED
  state: DISCOVERY_READ_ONLY
approval_receipt:
  receipt_id: REQUIRED
  authenticated_owner_action_ref: REQUIRED
  contract_hash: REQUIRED
  baseline_hash: REQUIRED_IF_MUTATION
  permit_kind: REQUIRED
  approved_preview_hashes: []
  allowed_scope: REQUIRED
  method_envelope: REQUIRED
  criteria_ref: REQUIRED
  effective_from: REQUIRED
  expires_at: REQUIRED_OR_EXPLICIT_LIFETIME
  revoked: false
context_packet:
  packet_id: REQUIRED
  role_id: REQUIRED
  task_id: REQUIRED
  attempt_id: REQUIRED
  original_request_ref: REQUIRED
  policy_refs: []
  decision_refs: []
  approval_refs: []
  intent_ref: null
  protected_refs: []
  selected_knowledge_refs: []
  mandatory_negative_refs: []
  dependency_refs: []
  resource_refs: []
  evidence_refs: []
  conflicts_and_unknowns: []
  next_action: REQUIRED
  policy_generation: REQUIRED
  knowledge_generation: REQUIRED
  baseline_hash: REQUIRED_IF_MUTATION
  token_budget: RESOLVE
checkpoint:
  checkpoint_id: REQUIRED
  project_id: REQUIRED_IF_PROJECT
  task_id: REQUIRED
  attempt_id: REQUIRED
  state: REQUIRED
  baseline_candidate_hashes: []
  original_request_ref: REQUIRED
  intent_ref: null
  approval_refs: []
  approved_preview_refs: []
  protected_scope_ref: REQUIRED
  context_packet_refs: []
  knowledge_and_failure_refs: []
  active_roles_and_dependencies: []
  pending_questions: []
  completed_and_pending_operations: []
  unresolved_errors: []
  evidence_refs: []
  next_safe_action: REQUIRED
  lease_state: REQUIRED
  integrity_check: REQUIRED
```

Receipt phải đến từ OWNER qua đường xác thực của host/controller, không phải YAML do model tự ghi.

- Các trường REQUIRED là schema placeholders; không chạy với placeholder.
- Approval creative binds approved preview; nếu một contract không cần prototype phải có rationale kỹ thuật được xác minh.
- Không lưu toàn bộ raw chat nếu không cần; original request và receipt đủ exact evidence.
- Guard không cấp quyền ghi.

### 18.4. Pseudocode cho retrieval, invalidation và preflight

```text
compile_context(task, role, actor):
    state = load_authoritative_task(task.id)
    assert_acl(actor, state.scope)
    mandatory = fetch_policy_decisions_approvals_by_exact_scope(state)
    negatives = fetch_failure_guards_by_method_backend_predicate(state)
    required = resolve_prerequisites(state.required_knowledge, role)
    candidates = scoped_search(state, role, exact_id + metadata + FTS + optional_semantic)
    candidates = filter_status_applicability_rights_freshness(candidates)
    candidates = graph_expand_scoped(candidates, required)
    candidates = filter_status_applicability_rights_freshness(candidates)
    conflicts = find_conflicts(mandatory, required, candidates)
    if unresolved_critical(conflicts) or missing_required(required, negatives):
        return BLOCKED_WITH_REASON
    packet = fit_budget(mandatory, negatives, required, rank_dedup(candidates))
    if missing_mandatory(packet): return SPLIT_OR_BLOCK
    return seal_with_generation_hash_scope(packet)

before_mutation(actor, operation, task, packet):
    state = read_authoritative_state_in_transaction()
    verify_identity_permissions_and_tool_capability(actor, operation)
    verify_live_permit_kind_scope_expiry_and_baseline(state, operation)
    verify_prototype_or_production_gate(state, operation)
    verify_packet_generation_and_applicable_knowledge_guards(packet, state)
    verify_dependencies_lease_and_operation_idempotency_key(operation)
    journal_pending_operation(operation)
    execute_only_through_scoped_broker(operation)
    record_actual_outcome_and_hashes_or_reconcile_pending()
    return receipt

invalidate_claim(claim, evidence, affected_predicate):
    verify_maintenance_authority_and_record_evidence()
    transaction:
        mark_affected_claim_scope_quarantined_or_invalid()
        traverse_dependency_edges_with_visited_set_and_scope()
        mark_dependent_methods_skills_packets_stale_as_needed()
        advance_generation_and_write_outbox_event()
    broker_stops_affected_writes_and_revokes_stale_permits()
    revalidate_or_select_successor_in_authorized_lab()
    rebuild_indexes_and_recompile_context()
```

Không giữ DB write transaction mở xuyên render dài; verify/lease/journal trong transaction, release, thực thi bằng broker có scoped isolation và kiểm lại khi commit/promotion.

- External operation có thể hoàn tất sau crash; reconcile hash/output/receipt trước retry.
- Không dùng pseudocode thay security test.
- Nếu invalidation xảy ra trong lệnh dài, cancel an toàn nếu adapter hỗ trợ, quarantine output và deny promotion; không hứa preempt tức thì.

### 18.5. Host hook mapping và lệnh quản trị

| Hook hoặc trigger | Logic target | Điều kiện kiểm |
|---|---|---|
| SessionStart / resume | Resolve active config, policy, task, checkpoint, context | Actual state/hash/permissions; no auto-approval |
| UserPromptSubmit hoặc input adapter | Classify mode and scope, route safe context | Probe support; no mutation from proposal |
| SubagentStart | Deliver minimal scoped packet; verify role/model | Effective effort/identity and freshness; no full chat dump |
| PreToolUse | Preflight and broker gate | Actual supported denial mechanism; non-hook paths also protected |
| PostToolUse / failure | Journal actual outcome, evidence, errors | Reconcile unknown outcome; never fabricate receipt |
| PreCompact | Atomic checkpoint, pending approvals and refs | Probe whether failure can block compact; safe periodic fallback |
| PostCompact | Reconcile external state and refresh packet if supported | Do not assume hook injects/removes all context |
| SubagentStop / Stop | Review completeness and checkpoint | No infinite forced loops, no self-promotion |
| Config change / external source change | Re-probe capability and knowledge, invalidate stale packets | Actual event or controlled polling within permit |
| Crash/restart | Journal + snapshot recovery | No duplicate effect/publish; fail closed on uncertain state |

Các lệnh dưới đây là tên logic tùy chỉnh dự kiến, không phải native commands đã cài.

- Resolve native skills/command namespace và tránh collision; nếu host không hỗ trợ syntax thì dùng skill/CLI wrapper tương đương và báo OWNER tên thực.
- `/studio:context` diagnostics; `/studio:clean` checkpoint + compact/cleanup; `/studio:reset` checkpoint + fresh session; `/studio:recover` reconcile; `/studio:knowledge-audit` coverage và gap; `/studio:knowledge-review` revalidation; `/studio:memory-audit` integrity/scope; `/studio:competency` role evidence; `/studio:health` runtime/permissions/legacy.
- Không cho lệnh maintenance tự mở production.
- Các lệnh native `/context`, `/compact`, `/clear` chỉ sử dụng khi đã probe đúng môi trường.
- Nếu user nói tiếng Việt “dọn dẹp context”, route đúng ý nghĩa, không yêu cầu nhớ syntax.

Tham chiếu xác minh kỹ thuật: [Claude Code hooks](https://code.claude.com/docs/en/hooks), [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [settings](https://code.claude.com/docs/en/settings), [sub-agents](https://code.claude.com/docs/en/sub-agents), [SQLite FTS5](https://www.sqlite.org/fts5.html), [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html), [SQLite WAL](https://www.sqlite.org/wal.html).

- Docs upstream chỉ xác minh thiết kế/candidate capability; host thực tế vẫn cần probe, schema check, fixtures và actual enforcement.
- Không copy schema logic vào native config.

### 18.6. Cấu hình Knowledge Map, Role Map và liên kết thực tế

```yaml
knowledge_map:
  canonical_nodes: RESOLVE_EXISTING_STORE
  node_types: [role, skill, concept, term, method, resource, tool_capability, source, lesson, failure, lab, evidence, competency, context_pattern]
  edge_types:
    REQUIRES: prerequisite
    RELATED_TO: association_only
    USED_BY: method_or_concept_to_role
    USES: role_or_method_to_resource_or_method
    IMPLEMENTED_BY: method_to_tool_capability
    VALIDATED_BY: claim_or_skill_to_lab_or_evidence
    SUPPORTS_OR_REFUTES: evidence_to_claim
    SUITABLE_WHEN: resource_to_context_pattern
    FAILS_WHEN: method_to_failure_or_context_pattern
    TRANSFERS_TO: verified_skill_to_context_pattern_or_skill
    AFFECTS: dependency_impact
    CONFLICTS_WITH: evidence_based_conflict
    SUPERSEDES: validated_successor_to_old_record
  required_node_fields: [id, type, title, scope, applicability, status, source_refs, evidence_refs, verified_at, recheck_triggers, access_policy]
  required_edge_fields: [id, from_id, to_id, type, scope, applicability, provenance, status, confidence, evidence_refs]
  traversal:
    acl_and_scope_before_expand: true
    require_applicability: true
    visited_set: true
    bounded_optional_expansion: true
    mandatory_prerequisite_closure: true
    missing_prerequisite: BLOCK_OR_SPLIT
    related_to_implies_requirement: false
  storage:
    canonical_records: RESOLVE
    full_text_index: DERIVED_IF_SUPPORTED
    optional_semantic_index: DERIVED_IF_APPROVED_AND_SUPPORTED
    negative_guard_index: DERIVED_MANDATORY_LOOKUP
role_map:
  source: EXISTING_ROLE_REGISTRY
  dossier_ref_required: true
  activation_requires: [task_need, competency_or_authorized_lab, permitted_scope, supported_tools]
  lanes: [accountable_lead, producer, contributor, consulted, independent_reviewer]
  one_accountable_lead_per_deliverable: true
  auto_activate_every_role: false
  model_route: VERIFY_EFFECTIVE_MODEL_AND_EFFORT
  context_profiles:
    lead: [brief, shared_intent, deliverable, dependencies, decisions, relevant_evidence]
    producer: [contract, allowed_scope, method, preconditions, resource_refs, guards, tests]
    contributor: [scoped_input, expected_output, dependencies, relevant_knowledge]
    reviewer: [snapshot, baseline, approved_preview, rubric, scope, evidence, negative_guards]
  handoff_fields: [from_role, to_role, artifact_ref, hash, timebase, contract_ref, intent_ref, preconditions, dependencies, checks, conflicts, evidence_refs]
  conflict_route: OPUS_THEN_OWNER_IF_OUTSIDE_APPROVED_SCOPE
```

`SUPERSEDES` ở cấu hình trên hướng từ successor đến record cũ; reverse lookup để chuyển từ record cũ đến successor. Schema thực tế có thể dùng hướng khác nếu migration mapping và test nhất quán. Không trộn `RELATED_TO` với `REQUIRES`; không cấp quyền từ bất kỳ edge nào. Tất cả node/edge minh họa phải khởi tạo UNVERIFIED/PROPOSED nếu chưa có evidence thật.

Ví dụ đồ thị liên ngành cho chữ nằm sau chủ thể, chỉ là seed chưa kiểm định:

```mermaid
flowchart LR
    A[TX14 Spatial typography] -->|REQUIRES| B[VC11 Masking]
    A -->|REQUIRES| C[VC09 Alpha compositing]
    A -->|REQUIRES| D[TX08 Typography composition]
    A -->|RELATED_TO| E[VC19 Tracking]
    A -->|USED_BY| F[R14 Typography]
    B -->|USED_BY| G[R12 VFX]
    E -->|USED_BY| H[R09 Motion]
    C -->|FAILS_WHEN| I[Wrong alpha or visible halo]
    A -->|VALIDATED_BY| J[Actual footage style frame and motion lab]
    J -->|AFFECTS| K[R23 Integration and R24 Render QC]
```

| Event | Route bắt buộc | Điều kiện hoàn tất |
|---|---|---|
| New role hoặc audit phát hiện unknown | R28 → R25/role lead → curriculum gap → reviewer | Dossier, nguồn đối chiếu, prerequisite, gap có owner |
| New resource | Intake/registry → relevant specialists → capability/rights/usage analysis | Resource card có observed properties, limitations, tested route hoặc gap |
| New job | Resolver → role router → knowledge/negative guards → plan/preview gate | Đúng role và tri thức; thiếu bắt buộc thì block/split |
| Knowledge correction/backend change | Knowledge maintainer → dependency traversal → controller invalidation | Stale packets và permit bị ảnh hưởng chặn; successor hoặc blocker |
| Prototype approved | Controller → verify receipt/preview hash → production dispatch | Scope/preview/model/effort/rights đúng, không tự promote |
| Review failure | Reviewer → Opus → root cause → scoped correction or proposal | Evidence, candidate isolation, regression and owner decision nếu cần |
| Context cleanup/crash | Controller → broker checkpoint → host resume → resolver | State, policy, exact intent và approval restored; no replay |

Workflow bổ sung: **WF04** kiểm toán/đào tạo (13.2), **WF05** thu nạp và khai thác tài nguyên (14.3–14.6), **WF06** invalidation/revalidation (17.1–17.3), **WF07** context compiler (17.5), **WF08** handoff/review (16.5), **WF09** migration/cutover (8, 11, 19.5), **WF10** intake/verify/promotion tri thức (5.5, 5.7, 17.1).

- Các workflow dùng cùng state store, role registry, permission broker và QC; không nhân bản engine.
- WF11–14 được định nghĩa tại mục 23.2, WF15–18 tại mục 24.13, WF19–23 tại mục 26.7, tích hợp vào WF01–10 theo intent, không tạo controller mới.

<!-- VPM:/SRC -->

<!-- VPM:SRC L2655-L2784 -->
## 23. Runtime mapping, configuration and verification — mở rộng thực thi không nhân bản kiến trúc

### 23.1. Bản đồ dữ liệu và phối hợp

```mermaid
flowchart LR
    A[Research query and verified source] --> B[Canonical method and resource record]
    B --> C[Context patterns and negative guards]
    C --> D[Cross-context lab and evidence]
    D --> B
    F[Actual footage and media probe] --> G[Shot observations and defect records]
    G --> H[Intent hypotheses and repair options]
    B --> I[Existing context compiler]
    C --> I
    H --> I
    I --> J[Opus and scoped role packets]
    J --> K[Plan and actual footage prototypes]
    K --> L[Existing approval controller]
    L --> M[Scoped execution and independent QC]
    M --> N[Lessons, transfer results and failures]
    N --> B
```

Tái sử dụng existing context_pattern nodes, skill/method/resource/failure/lesson/lab/evidence, role dossiers, source registry, task contract, shared intent, shot/scene packet, approval ledger, context packet và checkpoint.

- Research intent, query coverage, context hypotheses, transfer lab và defect records là schema extension hoặc typed records trong store hiện hữu, không tạo thêm DB/search engine/role/gate độc lập.
- Resolve ID và folder thật; các field dưới là đặc tả logic không phải native Claude config.
- Migration mapping phải giữ nguyên các record hiện có, kiểm constraint, derived index, recovery và rollback.
- Không tự tạo module số phiên bản vào tên tài liệu.
- Backend/schema revision kỹ thuật vẫn bắt buộc cho validity.

```yaml
open_domain_discovery:
  research_intents: [GENERAL_RESEARCH, PROJECT_RESEARCH]
  default_general_domain: NONE
  prior_project_history_as_global_default: false
  taxonomy: OPEN_EXTENSIBLE_WITH_EVIDENCE
  keyword_strategy: DYNAMIC_FROM_INTENT_GAPS_MECHANISMS_AND_COUNTEREXAMPLES
  visual_discovery_primary: PINTEREST
  visual_discovery_fallback: OTHER_AUTHORIZED_VISUAL_SOURCES_14_7_WITH_BLOCKER_RECORD
  technical_validation: VERIFIED_RELEVANT_SOURCES_AND_ACTUAL_CAPABILITY
  coverage_axes: [domain, format, objective, narrative_function, emotion, footage_properties, editorial_language, artistic_language, mechanism, resource_class, constraints, failures, role, source_type]
  coverage_policy: ADAPT_TO_APPROVED_INTENT_RISK_AND_BUDGET
  fixed_genre_quota: false
  detect_unjustified_concentration: true
  bias_gap_status: RESEARCH_BIAS_GAP
  general_project_knowledge_store: SAME_CANONICAL_STORE
  source_record_fields: [query, research_intent, context_axes, role_refs, source_ref, access_status, actual_evidence_refs, uniqueness_ref, claims, limitations, relevance, discovery_gap_refs]
  stop_conditions: [APPROVED_COVERAGE_MET, BUDGET_EXHAUSTED, ACCESS_LIMIT, NO_NEW_USEFUL_EVIDENCE, BLOCKER]
  on_incomplete_coverage: REPORT_GAPS_AND_BACKLOG
transfer_record:
  source_context_ref: REQUIRED
  target_context_ref: REQUIRED
  method_ref: REQUIRED
  shared_mechanism_and_features: REQUIRED
  differing_conditions: REQUIRED
  preconditions_and_negative_guards: REQUIRED
  adaptation_plan: REQUIRED
  resource_and_role_dependencies: []
  baseline_and_fixture_refs: []
  actual_backend_and_params: {}
  evidence_refs: []
  independent_review_ref: null
  validity_status: PROPOSED
  activate_transfer_edge_only_after_validation: true
  auto_copy_competency_or_project_decision: false
footage_understanding:
  required_analysis_refs: [media_inventory, shot_map, observation_records, context_hypotheses, defect_records, edit_feasibility]
  claim_types: [OBSERVED, INFERRED, PROPOSED]
  allow_multiple_or_unknown_contexts: true
  filename_or_history_as_fact: false
  require_timecode_or_observation_for_claims: true
  unresolved_material_intent: DISCUSS_WITH_OWNER
  project_plan_refs: [shared_intent, scene_packets, shot_selection, narrative_map, resource_placement, restoration_plan, role_activation, method_envelope, delivery_spec, acceptance_criteria]
  production_requires_approved_actual_preview: true
raw_defect_record:
  defect_id: REQUIRED
  source_clip_ref_and_hash: REQUIRED
  source_time_range_and_timebase: REQUIRED
  affected_properties: []
  defect_taxonomy_ref: REQUIRED_OR_NEW_PROPOSED_TYPE
  observed_symptoms: []
  evidence_refs: []
  root_cause_status: UNASSESSED
  severity: UNKNOWN
  recoverability: UNASSESSED
  intentional_or_acceptable: UNKNOWN
  candidate_methods_and_prerequisites: []
  selected_route: null
  protected_elements: []
  risks_and_residual_limits: []
  test_criteria_and_baseline: REQUIRED_BEFORE_PROTOTYPE
  actual_output_and_evidence_refs: []
  approval_refs: []
  status: PROPOSED
raw_processing_policy:
  originals: READ_ONLY
  auto_global_repair: false
  preserve_source_time_mapping_and_lineage: true
  distinguish_restoration_editorial_rescue_creative_enhancement: true
  require_scoped_prototype_permit: true
  require_production_receipt: true
  disclose_irrecoverable_information: true
  synthetic_detail_as_original_evidence: false
  cloud_or_external_transfer_without_permission: false
  verify_actual_backend_and_decode: true
```

### 23.2. Workflow extension và dispatch conditions

| ID | Workflow | Route / completion evidence |
|---|---|---|
| WF11 | General/project research, diversity audit | 20.1–20.3; query coverage, source/evidence, blind spots, gaps, review |
| WF12 | Footage understanding and adaptive edit plan | 21; inventory, observations/inference/intent, shot map, defect records, plan, prototype and creative approval |
| WF13 | Cross-context knowledge transfer | 20.4; shared mechanism, differences, source/target lab, baseline, reviewer, scoped edge or failure |
| WF14 | Raw footage diagnosis and restoration | 22; defect report, recoverability, repair plan, authorized A/B, actual production QC and lineage |

WF11 liên kết WF04/WF05/WF10; WF13 liên kết WF04/WF06/WF10; WF12 và WF14 là route discovery và route làm việc có scope của WF01/WF02, dùng cùng prototype/production gate ở 16.1, không phải các approval ledger độc lập bổ sung.

- Bảo trì knowledge record dùng maintenance/R&D permit đã duyệt; phân tích chỉ đọc không phải là quyền ghi record, trừ khi có route riêng được phép.
- Context compiler chỉ đưa vào observation liên quan, shared mechanism đã kiểm chứng, negative guard bắt buộc, defect range, giả thuyết chưa giải quyết, intent/approval và protected scope; không nạp mọi thể loại, mọi lỗi, mọi nguồn hay mọi curriculum của role mỗi lần.
- Lưu tham chiếu trong checkpoint; sau cleanup khôi phục state và các câu hỏi chưa giải quyết, không auto-approve.
- Nếu record về research bias, defect hoặc transfer bị invalidate, đánh dấu stale các packet bị ảnh hưởng theo 17.3, không động tới dự án không liên quan.

Preflight trước production: xác nhận evidence media thực tế và intent/approval hiện hành, capability của role liên quan, chẩn đoán defect và các range được phép sửa, tính hợp lệ và applicability của transfer cần dùng, quyền nguồn, preview hash và output dự kiến, các fact được bảo vệ và tính toàn vẹn của bản gốc.

- Nếu record bắt buộc thiếu hoặc stale, chuyển sang research/lab/clarification hoặc báo blocker.
- Không cấp quyền dùng tool chỉ dựa trên nhãn thể loại hay một knowledge record.
- Trước khi báo cáo nghiên cứu tổng quát, audit thiên lệch và các gap chưa có căn cứ; không ép tìm kiếm vô hạn và không giả coverage.

<!-- VPM:/SRC -->

> **[Chuyển vị trí]** 23.3 Acceptance bổ sung (A81–A104, giữ nguyên A01–A80): giữ nguyên văn tại [`03_ACCEPTANCE.md`](03_ACCEPTANCE.md).

<!-- VPM:SRC L2820-L2829 -->
### 23.4. Báo cáo OWNER và chỉ thị kết nối

Khi nhận footage mới: trình những gì quan sát được, chủ đề/nội dung có thể nhận diện, thông điệp và cảm xúc Opus đề xuất (không khẳng định là ý định thật), phương án kể chuyện, lỗi/giới hạn phục hồi và trade-off, khung mẫu/preview từ footage sau permit, câu hỏi thiết yếu và đề xuất chốt.

- Không giao nhiệm vụ đào tạo kỹ thuật cho OWNER.
- Khi research chung: trình phạm vi đã nghiên cứu thực tế, đa dạng bối cảnh, gap chưa biết, transfer evidence, role competency và next priorities, không chỉ list URL.
- Khi bàn giao: actual footage output, scope diff, restore evidence, approved style alignment và limitations.
- Tất cả yêu cầu ở mục 0–19 tiếp tục hiệu lực; phần 20–23 cụ thể hóa nghĩa vụ nghiên cứu mở, hiểu footage, chuyển giao kỹ thuật và xử lý lỗi, không mở quyền mới hoặc thay thế approval.
- Không biến real estate, Talking Head, ví dụ hay lịch sử thành quy tắc sáng tạo cố định.

<!-- VPM:/SRC -->

> **[Ngữ cảnh]** Các tiểu mục dưới đây thuộc **mục 24 — Timeline Editing & Orchestration Intelligence — chuyên môn dựng và điều phối timeline**; phần còn lại của mục 24 nằm tại [`domains/D05_TIMELINE.md`](domains/D05_TIMELINE.md).

<!-- VPM:SRC L3203-L3303 -->
### 24.12. Cấu hình bản đồ timeline và schema logic

Map field vào task contract, knowledge graph, timeline representation, QC, registry và checkpoint đã có. Không tạo DB hoặc folder mới chỉ vì có tên schema. `REQUIRED`/`RESOLVE` là sentinel đặc tả, không phải giá trị runtime hợp lệ. Mọi ID/range/hash phải resolve; unknown giữ rõ, missing required => block hoặc split. YAML không phải native config của NLE.

```yaml
timeline_intelligence:
  skill_seed: TL01-TL30
  taxonomy_extensible: true
  role_registry: RESOLVE_EXISTING_CANONICAL
  route: EXISTING_EDITOR_INTEGRATOR_AND_CONTROLLER
  no_fixed_genre_track_count_or_edit_formula: true
  sequence_spec:
    sequence_id: REQUIRED
    baseline_hash: REQUIRED
    timebase_rational: REQUIRED
    frame_rate_rational_or_timing_policy: REQUIRED
    start_timecode_and_display_convention: RESOLVE
    raster_aspect_orientation: REQUIRED
    input_working_output_color_refs: REQUIRED
    audio_sample_rate_channel_layout: REQUIRED
    delivery_spec_ref: REQUIRED
    track_and_bus_refs: []
  timeline_item:
    item_id: REQUIRED
    parent_sequence_or_composition_id: REQUIRED
    track_layer_or_node_id: REQUIRED
    item_kind: REQUIRED
    source_ref_and_hash: REQUIRED_OR_GENERATED_ASSET_REF
    source_range_and_timebase: REQUIRED_WHEN_APPLICABLE
    sequence_range_and_timebase: REQUIRED
    source_to_sequence_mapping_ref: REQUIRED_WHEN_APPLICABLE
    sync_group_ref: null
    anchor_refs: []
    effect_mask_graph_property_refs: []
    dependency_refs: []
    resource_rights_refs: []
    intent_ref: REQUIRED
    protected_scope_ref: REQUIRED
    evidence_refs: []
  cue_anchor:
    cue_id: REQUIRED
    item_id: REQUIRED
    anchor_kind: RESOLVE_SOURCE_SEQUENCE_CLIP_ACTION_WORD_OR_MUSICAL
    anchor_ref: REQUIRED
    domain_and_timebase: REQUIRED
    onset_peak_end_ticks_or_samples: RESOLVE_WHEN_APPLICABLE
    lead_lag_tolerance: RESOLVE
    meaning_emotion_and_hierarchy: REQUIRED
    competing_cues_and_dependency_refs: []
    re_resolve_on_parent_change: true
  edit_operation:
    operation_id: REQUIRED
    attempt_id_and_idempotency_key: REQUIRED
    task_contract_ref: REQUIRED
    baseline_ref_and_hash: REQUIRED
    method_and_capability_refs: []
    target_ids_ranges_properties: REQUIRED
    expected_old_values_or_hashes: REQUIRED
    predicted_patch_ref: REQUIRED
    impact_closure_ref: REQUIRED
    approved_scope_ref: REQUIRED
    protected_elements_ref: REQUIRED
    permit_ref: REQUIRED
    approved_prototype_ref: REQUIRED_WHEN_CREATIVE
    staged_output_ref: null
    actual_structured_diff_ref: null
    qc_evidence_refs: []
    status: PROPOSED
  runtime_controls:
    original_media: READ_ONLY
    sequence_edit_default: STAGING_ONLY_WITH_VALID_PERMIT
    no_implicit_ripple_or_retime: true
    closure_is_not_permission: true
    verify_scope_before_and_after: true
    locks_leases_and_stale_patch_checks: true
    approved_preview_alignment_required: true
    allow_unapproved_publish: false
    partial_or_flattened_editor_support: REPORT_LIMITATION_OR_BLOCK
    checkpoint_on_edit_and_before_context_reset: true
    final_decode_qc_required: true
  evidence:
    types: [timeline_snapshot, source_mapping, structured_diff, style_frame, actual_motion_preview, actual_audio_preview, graph_preview, mask_preview, metadata, decoded_output, reviewer_report]
    preserve_refs_across_compact: true
    static_frame_as_timing_proof: false
    sample_fixture_as_actual_owner_footage: false
```

```mermaid
flowchart LR
    A[TL skill and method records] --> B[Existing knowledge graph and resolver]
    C[Media, source IDs and time maps] --> D[Timeline items and anchors]
    B --> E[Task context packet]
    D --> E
    F[Shared intent, approvals and protected scope] --> E
    E --> G[Role task and semantic edit proposal]
    G --> H[Existing controller and staging adapter]
    H --> I[Diff, actual render and independent review]
    I --> J[Checkpoint and evidence refs]
    J --> B
```

<!-- VPM:/SRC -->

> **[Ngữ cảnh]** Các tiểu mục dưới đây thuộc **mục 26 — Speech & Performance Editing, Pause Management và Cut Rhythm — xử lý lời nói và nhịp dựng từ footage thô**; phần còn lại của mục 26 nằm tại [`domains/D07_SPEECH_EDITING.md`](domains/D07_SPEECH_EDITING.md).

<!-- VPM:SRC L3735-L3789 -->
### 26.6. Cấu hình logic chung — PP/ED, không phải native config

```yaml
postproduction_intelligence:
  skill_seeds: [PP01-PP25, ED01-ED20]
  route: EXISTING_CONTROLLER_AND_REGISTRY
  taxonomy_extensible: true
  require_current_scope_and_actual_av_evidence: true
  fixed_genre_duration_cut_rate_or_loudness: false
  speech_editorial:
    analyze_when_speech_present: true
    analyze_action_rhythm_when_no_speech: true
    detect_sources: [waveform, vad_if_supported, aligned_transcript_if_supported, diarization_if_needed, audition, visual_action, semantic_context]
    thresholds: CALIBRATE_PER_SOURCE_AND_INTENT
    detector_output_is_candidate_only: true
    preserve_intentional_pauses_breaths_and_meaning: true
    require_audio_visual_boundary_review: true
    low_confidence_or_material_uncertainty: KEEP_OR_REVIEW_OR_BLOCK
    audio_only_silence_removal_on_linked_av: DENY_UNLESS_VERIFIED_MAPPING_AND_PERMIT
    candidate_fields: [id, source_id, source_hash, source_range, timebase, sequence_mapping_ref, speaker_ref_if_known, transcript_context_ref, observed_signals, editorial_category, action, rationale, uncertainty, protected_claims, alternatives, dependencies, evidence_refs]
    actions: [KEEP, SHORTEN, REMOVE, REPLACE, DEFER]
    approved_edit_fields: [candidate_ref, contract_ref, permit_ref, baseline_hash, approved_preview_ref, mapping_ref, patch_ref, expected_duration, protected_scope_ref, evidence_refs]
    long_form_chunking:
      semantic_boundaries_and_overlap: true
      canonical_source_anchors_and_dedup: true
      whole_program_review: true
  conform:
    identity_and_source_mapping_required: true
    verify_adapter_feature_support: true
    unsupported_features: REPORT_AND_RESOLVE_WITHIN_SCOPE_OR_BLOCK
    turnover_fields: [snapshot_hash, source_mapping_ref, timebase, color_ref, handles, dependency_refs, reference_render_ref, exception_refs, scope_ref]
  color:
    input_working_output_chain: REQUIRED_WHEN_APPLICABLE
    prevent_double_transform: true
    delivery_color_spec: RESOLVE_AND_VERIFY
  audio:
    delivery_loudness_and_channel_spec: RESOLVE_AND_VERIFY
    decoded_measurement_and_listen: true
  delivery:
    approved_candidate_ref: REQUIRED
    target_spec_ref: REQUIRED
    actual_decoded_qc: REQUIRED
    archive_manifest_ref: REQUIRED_WHEN_IN_SCOPE
    owner_acceptance_required: true
    unauthorized_publish_or_purge: DENY
```

Ánh xạ field vào record schema, Task Contract, cue map, dependency graph, operation journal, checkpoint, evidence collector, permission broker và retrieval đã có.

- Sentinel `REQUIRED`/`RESOLVE` không phải giá trị runtime.
- Không tạo store/controller riêng; query PP/ED qua Context Compiler khi cần, hard guards không bị mất khi top-k, cleanup hoặc compact.
- Tất cả hồ sơ mới chưa kiểm chứng = UNVERIFIED/PROPOSED; metadata đo thật không được thay bằng suy đoán.
- Production approval không được tạo từ edit list hoặc ASR output.
- Nếu knowledge bị invalidated, cập nhật stale plan/packet theo mục 17.

<!-- VPM:/SRC -->
