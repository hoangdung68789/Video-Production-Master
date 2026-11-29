# D03 — Workflow vận hành, phê duyệt trực quan và bảo vệ chất lượng

> **Module `domains/D03_WORKFLOW_APPROVAL_QC.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 16.
>
> **Nạp khi:** Mọi job NEW_PRODUCTION, TARGETED_REVISION, AUTHORIZED_PROTOTYPE; bàn giao và QC.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L1365-L1520 -->
## 16. Workflow vận hành, phê duyệt trực quan và bảo vệ chất lượng

### 16.1. Hai phạm vi phê duyệt, một controller

**Khóa bắt buộc:** mọi quyết định sáng tạo quan trọng trước thực thi chính thức phải được trao đổi với OWNER, trình mẫu trực quan trên footage thực tế và chốt phương án.

- Opus có quyền suy nghĩ độc lập, phản biện và đề xuất; không được tự quyết làm giảm chất lượng hoặc thay đổi ý đồ đã thống nhất.
- Phân biệt ba loại bằng chứng: reference (học hỏi), prototype (thử trên footage thật trong staging), actual candidate (kết quả production).
- Không đánh tráo ba loại.

- Trước prototype: audit chỉ đọc, trình định hướng, footage/range, method/envelope, quyền, tài nguyên, ngân sách, phần bảo toàn. OWNER cấp permit prototype hoặc dùng envelope đã được cấp rõ ràng và còn hiệu lực. Không lấy yêu cầu proposal làm permit. Prototype không sửa originals/baseline/accepted artifacts, không publish.
- Trước production: Opus trình actual style frame hoặc before/after, preview chuyển động/transition nếu có timing, audio sample nếu có âm thanh, compositing/mask breakdown nếu có tách nền/layer.
  - Kèm lý do ngắn tiếng Việt, phạm vi, nguồn, trade-off, rủi ro, phương án đề xuất và alternative phù hợp (không ép số phương án).
  - OWNER chọn và phê duyệt contract, preview IDs/hashes, baseline, scope, criteria, permitted method and tolerances.
  - Không dùng preview tĩnh thay bằng chứng timing/âm thanh.
  - Nếu không thể tạo mẫu thực tế do thiếu footage/quyền/công cụ, báo blocker, dừng creative production liên quan; chỉ trình reference có nhãn và đề xuất cách khắc phục.
- Production được quyền thực hiện các thao tác nhỏ đã duyệt trong contract. Nếu mẫu không còn đại diện do đổi footage/method/timing/style đáng kể, tạo mẫu mới và xin duyệt lại. Không cần xin duyệt từng keyframe/command trong cùng envelope. Nếu task thuần kỹ thuật không có quyết định sáng tạo (ví dụ probe metadata), chỉ dùng gate tương ứng và bằng chứng kỹ thuật; không ép style frame giả.
- Nghiệm thu khác approval: production approved không phải OWNER accepted. Không publish ra ngoài khi chưa có quyền cụ thể. Nếu quality regress, reject candidate hoặc trình trade-off cho OWNER trước khi chấp nhận; không âm thầm giảm chất lượng.

```mermaid
stateDiagram-v2
    [*] --> DISCOVERY_READ_ONLY
    DISCOVERY_READ_ONLY --> WAITING_FOR_CLARIFICATION: thiếu thông tin thiết yếu
    WAITING_FOR_CLARIFICATION --> DISCOVERY_READ_ONLY: OWNER làm rõ
    DISCOVERY_READ_ONLY --> WAITING_FOR_PROTOTYPE_APPROVAL: cần mẫu sáng tạo
    WAITING_FOR_PROTOTYPE_APPROVAL --> PROTOTYPE_AUTHORIZED: receipt prototype
    PROTOTYPE_AUTHORIZED --> PROTOTYPE_STAGING: permit còn hiệu lực
    PROTOTYPE_STAGING --> PROTOTYPE_VERIFYING
    PROTOTYPE_VERIFYING --> WAITING_FOR_APPROVAL: mẫu đạt nội bộ, trình OWNER
    PROTOTYPE_VERIFYING --> PROTOTYPE_STAGING: sửa trong envelope
    DISCOVERY_READ_ONLY --> WAITING_FOR_APPROVAL: không cần mẫu sáng tạo, có plan
    WAITING_FOR_APPROVAL --> AUTHORIZED: receipt production đúng mẫu và scope
    WAITING_FOR_APPROVAL --> WAITING_FOR_PROTOTYPE_APPROVAL: đổi concept hoặc cần mẫu mới
    AUTHORIZED --> EXECUTING_STAGING
    EXECUTING_STAGING --> VERIFYING
    VERIFYING --> EXECUTING_STAGING: sửa trong permit còn hiệu lực
    VERIFYING --> READY_FOR_OWNER_REVIEW: pass
    VERIFYING --> SCOPE_VIOLATION: ngoài allowlist
    EXECUTING_STAGING --> BLOCKED: quyền, tool, gap hoặc stale
    READY_FOR_OWNER_REVIEW --> OWNER_ACCEPTED: receipt nghiệm thu
    READY_FOR_OWNER_REVIEW --> REJECTED: không đạt hoặc OWNER từ chối
    OWNER_ACCEPTED --> [*]
    REJECTED --> DISCOVERY_READ_ONLY: yêu cầu mới
    BLOCKED --> DISCOVERY_READ_ONLY: resolve và xác minh lại
    SCOPE_VIOLATION --> DISCOVERY_READ_ONLY: quarantine và replan
```

Ngoài các nhánh vẽ, mọi trạng thái có permit có thể chuyển `CANCELLED` hoặc `STALE` khi dừng, hết hạn, baseline/knowledge dependency thay đổi hoặc receipt bị thu hồi; không resume mutation cho tới khi controller xác minh lại hoặc OWNER cấp phép mới.

- `AUTHORIZED` trong sơ đồ chỉ là production permit; `PROTOTYPE_AUTHORIZED` không tương đương.
- R&D/knowledge/context maintenance dùng state/permit riêng hoặc typed attempt trong cùng ledger.

### 16.2. Workflow sản xuất mới (WF01)

| Giai đoạn | Lead và thao tác | Output / điều kiện chuyển |
|---|---|---|
| Discovery | Opus + R04/R06/R25: brief nếu có, facts, footage, resources, audience, constraints, gap scan, tự hiểu footage và chẩn đoán raw health (WF12/WF14) | Source refs, contact sheet nếu được phép, shot inventory, context hypotheses, defect refs, unknowns |
| Creative planning | R01/R02/R06/R07/R16 phối hợp; role activation theo competency | Treatment, narrative/emotional map, shared intent, options |
| Method planning | R03/R08–12/R14/R15/R18–21 theo nhu cầu; kiểm transfer/applicability, correction/creative trade-off | Resource placement records, restoration plan nếu có, technique feasibility, dependencies, risk, test plan; timeline plan/cue map theo 24 khi liên quan |
| Prototype authorization | Opus trao đổi OWNER; broker xác minh receipt/envelope | Prototype permit, staging route, baseline protection |
| Prototype & critique | Chuyên gia sản xuất mẫu; R26 và R27 review | Actual style frames, motion/audio preview, breakdown, A/B và blockers |
| Creative presentation | Opus đề xuất phương án bằng tiếng Việt dễ hiểu, ảnh/video/audio | OWNER choice + scope/criteria/approved sample hashes |
| Production authorization | Controller kiểm contract, permit, model/effort, knowledge and asset validity | Scoped production permit |
| Execution | Sonnet hoặc Opus trực tiếp làm khó; role handoff, integration R23 | Candidate, logs, evidence, no unauthorized deltas |
| Verification | R24 render/decode; Haiku independent snapshot; Opus xem/nghe thật | QC report, A/B, diff, preview/master, regression checks |
| Delivery/learning | OWNER nghiệm thu; knowledge maintainer review lessons | Receipt, accepted artifact refs, validated lessons, gaps |

Thứ tự creative có thể lặp hoặc song song trong quyền được cấp; các gate không được bỏ. Không ép 10 bước đầy đủ với task nhỏ, nhưng không lược mất scope/approval/evidence tương ứng.

### 16.3. Workflow chỉnh sửa cục bộ (WF02)

```mermaid
flowchart TD
    A[OWNER yêu cầu sửa] --> B[Resolve đúng baseline, layer, range, property]
    B --> C{Đủ rõ và có quyền?}
    C -->|Không| D[Hỏi và dừng]
    C -->|Có| E[Contract: allowlist, protected, dependency impact]
    E --> F{Quyết định sáng tạo quan trọng?}
    F -->|Có| G[Prototype permit, mẫu A/B, OWNER chọn]
    F -->|Không| H[Plan kỹ thuật và approval]
    G --> H
    H --> I[Production permit và local override hoặc isolated patch]
    I --> J[Structured diff, A/B render, kiểm protected ranges]
    J --> K{Scope và chất lượng pass?}
    K -->|Không| L[Reject candidate, giữ baseline, báo lý do]
    K -->|Có| M[Review OWNER và nghiệm thu]
```

Không đổi shared style toàn dự án nếu chỉ yêu cầu sửa hook.

- Nếu actual project editable không có, không hứa sửa đúng layer.
- Không auto-retrofit tri thức mới vào accepted output.
- Thực hiện diff semantic theo stable ID/property/frame range, kiểm original hashes, decoded frames/audio ngoài phạm vi theo ngưỡng codec định trước.
- Giữ duration/sync/footage ngoài allowlist.
- Lưu actual before/after; không dùng screenshot tài liệu tham khảo làm evidence.

### 16.4. Creative Quality Protection — tiêu chí bắt buộc

| Failure | Dấu hiệu | Kiểm và xử lý |
|---|---|---|
| Over-editing / effect fatigue | Mọi cut có effect, mất khoảng nghỉ | A/B với none, density audit theo cảnh |
| Visual clutter / poor hierarchy | Không rõ đâu là chủ thể/thông tin | Style frames, mobile/readability, eye-trace review |
| Sensory overload / audio masking | Nhiều layer cạnh tranh, che lời | Listen mixed/decode, hierarchy, gain/arrangement |
| Emotional / semantic / timing mismatch | Effect đẹp nhưng sai ý, sai khoảnh khắc | Shared intent và scene anchors, preview thực |
| Style inconsistency / creative drift | Vượt phương án duyệt | Compare approved prototype, scope/approval receipt |
| Mask flicker / edge artifact / drift | Viền lỗi, nhấp nháy, graphic trượt | Sequence playback, edge on multiple backgrounds, track QC |
| Font/shaping/caption errors | Mất dấu, fallback, clipping, sai lời/timing | Render specimen/transcript, reading and speech sync |
| Color/audio/render regression | Mất chi tiết, clipping, metadata sai, audio out of sync | Scopes, waveform, decode, technical spec, baseline diff |
| Factual misleading content | Bịa thông tin hoặc thay đổi hiện trạng | Fact/source check, protected facts, reject |
| Unauthorized change | Bất kỳ delta ngoài allowlist | SCOPE_VIOLATION, quarantine; no promotion |

Tiêu chí đạt do brief/contract xác định trước thử nghiệm; không chấm 100% tùy ý.

- Opus kiểm cả product-level story, emotion, rhythm, accessibility, technical, rights, quality; independent review có quyền nêu blocker nhưng không tự cấp approval.
- Không được chỉ đọc báo cáo agent.
- Không hứa retention nếu không có data.
- Nếu không thể xem/nghe actual frames/audio, nói rõ phần chưa kiểm, không claim pass.

### 16.5. Evidence presentation và workflow handoff

| Artifact | Khi cần | Evidence metadata |
|---|---|---|
| Reference board | Nghiên cứu | Source URL, observation, access, reference-only |
| Contact sheet | Footage analysis | Source ID/hash, frame/timecode |
| Storyboard/animatic | Narrative/pacing | Shot IDs, order, duration, audio intent |
| Style frame / look development | Màu, layout, chữ, material, background | Real footage ID/frame, method, before/after |
| Motion/graph preview | Motion, text, transition | Keyframes, curves, frame range, actual playback |
| Transition preview | Hai cảnh | Handles, both shot IDs, audio/visual boundary |
| Audio preview | Nhạc/SFX/mix | Source/stem IDs, anchors, mix revision, listen evidence |
| Mask/compositing breakdown | Cutout, VFX, layers | Matte/alpha, layer graph, sample sequence |
| A/B and final preview | QC/revision/delivery | Baseline/candidate IDs/hashes, render settings, timecodes, actual differences |
| Diff/test report | Scope, technical, acceptance | Expected/actual, validator/command receipt, reviewer, limitations |

```mermaid
sequenceDiagram
    participant O as Opus
    participant B as Broker
    participant W as Producer role
    participant T as Timeline integrator
    participant H as Independent reviewer
    O->>B: Contract and valid permit reference
    B->>W: Minimal context and scoped task
    W->>B: Patch and evidence references
    B->>T: Validate dependencies, allowed properties, baseline
    T->>B: Integrated staging candidate and diff
    B->>H: Read-only snapshot, rubric, evidence
    H->>O: Findings, severity, verified and unknown
    O->>B: Scoped correction proposal or review submission
```

Handoff gồm producer/consumer, intent ref, role/task IDs, baseline/attempt, input/output IDs/hash, timebase, scope, preconditions, các check dự kiến, dependencies, xung đột chưa giải quyết và evidence.

- Từ chối stale patch.
- Producer không được sửa artifact của reviewer; reviewer không được thay đổi candidate trong review lane.
- Feedback tạo attempt mới có scope nếu cần; dùng lease/transaction và không tự phê duyệt.

<!-- VPM:/SRC -->
