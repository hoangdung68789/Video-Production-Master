# D05 — Timeline Editing & Orchestration Intelligence

> **Module `domains/D05_TIMELINE.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 24 (mở đầu), 24.1, 24.2, 24.3, 24.4, 24.5, 24.6, 24.7, 24.8, 24.9, 24.10, 24.11, 24.13, 24.15.
>
> **Nạp khi:** Dựng, cắt, chỉnh timeline, keyframe/graph, cue map, quản trị và QC timeline.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L2830-L3202 -->
## 24. Timeline Editing & Orchestration Intelligence — chuyên môn dựng và điều phối timeline

### 24.1. Chỉ thị chuyên môn bắt buộc và ranh giới

Opus chịu trách nhiệm trực tiếp biến footage, tri thức, tài nguyên và ý đồ chung thành sản phẩm nghe nhìn thống nhất; R07 chịu trách nhiệm editorial, R23 chịu trách nhiệm tích hợp timeline, R08 chịu trách nhiệm động học, R03/R24 chịu trách nhiệm khả năng thực thi/đầu ra.

- Các role khác tham gia theo 6.1, không tạo chức danh/agent trùng.
- Timeline là mô hình phối hợp thời gian và phụ thuộc, không chỉ là nơi xếp clip.
- Nắm cả thao tác NLE, ý nghĩa nghệ thuật, điều kiện lựa chọn, thông số, dependencies, giới hạn, cách kiểm định và phương án thay thế.
- Tự khám phá kỹ thuật ngoài bản đồ TL01–30 theo mục 13, 20; không giới hạn thể loại, công cụ, từ khóa hoặc mặc định real estate/Talking Head.

Mỗi thao tác có mục đích, phạm vi, đối tượng, source/sequence time, kết quả mong muốn, tác động liên ngành, bằng chứng và phương pháp kiểm.

- Cắt dựng, retime, crop, thêm text/nhạc/effect hay repair không phải nghĩa vụ phải thực hiện trên mọi clip.
- Tận dụng giá trị nguồn và tài nguyên, tránh over-editing; không tối đa hóa số track, effect hoặc số lần cắt.
- Phân tích đủ sâu để hiểu toàn bộ timeline nhưng chỉ nạp record liên quan vào context.
- Không coi một timeline đẹp về hình thức là sản phẩm đẹp.

**Quyền thực thi:** mọi rough cut, assembly, proxy/intermediate, render thử hoặc thay đổi project đều cần route/permit ghi tương ứng; trước mẫu chỉ phân tích đọc.

- Prototype có permit riêng, production cần approval mẫu thật theo 16.1.
- Không tự ý ripple, retime hoặc chỉnh clip khác, kể cả khi cần sửa lỗi phát sinh; đưa dependency closure vào contract hoặc dừng báo OWNER.
- Không tự mở rộng quyền vì đã có tri thức, vì đang dùng NLE hay vì tác vụ được gọi là sửa nhỏ.
- Không ghi đè originals, baseline, accepted artifacts.
- Các route logic dưới đây map vào R07/R23, controller, store, folder và adapters thực tế; không dựng pipeline/DB/gate thứ hai.

### 24.2. Kiến trúc timeline, track, layer, node và bus

```mermaid
flowchart TD
    A[Source media inventory and source time] --> B[Sequence and time mapping]
    B --> C[Editorial spine: main footage and story beats]
    C --> D[Supporting images and cutaways]
    C --> E[Visual composition: background, subject, graphics, text, effects]
    C --> F[Audio editorial: dialogue, Foley, ambience, SFX, music]
    D --> G[Visual composition and adjustment scope]
    E --> G
    F --> H[Audio routing and mix buses]
    G --> I[Master sequence]
    H --> I
    I --> J[Render, decode, compare and review]
    K[Task contract, dependency graph and controller] --> B
    K --> I
    J --> L[Approved candidate or reject]
```

| Nhóm logic | Ví dụ thành phần | Phạm vi, phụ thuộc và kiểm soát |
|---|---|---|
| Main footage / editorial spine | A-roll, primary montage, main dialogue-linked images | Clip/take IDs, selects, source/sequence in/out, narrative anchor, sync group |
| Supporting footage | B-roll, cutaway, insert, reaction, stock | Bổ sung ngữ nghĩa hoặc coverage; không che mất bằng chứng; quyền nguồn và continuity |
| Background / frame | Nền thật, gradient, frame, PIP, split screen, collage | Reframe, aspect, compositing order; giữ facts, safe areas |
| Subject / matte | Cutout, alpha/luma matte, roto, tracking | Parent/source/time map, edges, occlusion, alpha convention |
| Motion / graphic | Shapes, lower thirds, icons, callouts, 2D/3D | Keyframe time domain, graph, anchor, readability, tracking |
| Text / caption | Hook, title, CTA, subtitle, accessibility caption | Transcript anchor, semantic timing, font/shaping, style scope; tách accessibility khi phù hợp |
| VFX / overlays | Light, particle, texture, lens effects, transitions | Effect stack, blend/color/alpha, input/output, temporal handles, bounded scope |
| Adjustments / look | Local/global correction, grading, masks, LUT | Source/clip/group/sequence scope, avoid double transform, verified shot matching |
| Dialogue / VO | Original dialogue, external mic, narration, ADR có phép | Source integrity, audio sync, intelligibility, edit semantics, room tone |
| Foley / SFX | Action detail, riser, hit, whoosh, stinger | Semantic anchor, actual transient, timing lead/lag, spectrum, gain |
| Ambience | Room tone, environment, sound bridge | Continuity, acoustic perspective, transitions, avoid looping artifacts |
| Music | Score, cues, stems, rhythmic elements | Phrase map, tension/release, rights, cue anchor, mix and dialogue masking |
| Audio buses / master | Dialogue/music/SFX groups, sends, master | Routing, channel layout, latency compensation, metering, true peak/loudness per delivery |

Không khóa V1–V8/A1–A5 hay số track cố định.

- Ví dụ stack logic từ dưới lên: nền/footage → graphics phía sau subject → subject/matte → graphics phía trước → foreground effects; adjustment chỉ tác động phần được chỉ định.
- Track NLE có thể là layer, node graph, composition, compound clip hoặc nested sequence.
- Audio bus không nhất thiết là track media.
- Không ép mọi xử lý nằm trực tiếp trên timeline; source-level, clip instance, track, group, nested composition, node, bus và output là các scope khác nhau.
- Phải biết scope của preset/effect/adjustment trước thao tác.
- Naming theo chức năng và stable ID, track labels/markers chỉ là trợ giúp, không thay thế controller và semantic diff.

### 24.3. Bản đồ năng lực mở TL01–TL30

Các ID sau là seed skill trong Academy AC01–24, đánh giá L1–L7, liên kết dossier hiện hữu; không tạo 30 dịch vụ, không mặc định skill đã thành thạo. Mỗi nhánh mở rộng prerequisite, tài nguyên, thuật ngữ, backend, tham số/đơn vị, thời điểm dùng/không dùng, fixture, transfer, failures và evidence. Rxx resolve từ registry thật.

| ID | Chuyên môn | Kỹ thuật/kiến thức trọng tâm | Lead / phối hợp / evidence tối thiểu khi kiểm định |
|---|---|---|---|
| TL01 | Timeline Architecture | Sequence, track/layer/node/bus, nesting, effect scope | R23/R03; graph và project snapshot |
| TL02 | Media Preparation | Ingest, metadata, logging, proxy/relink, scene detection | R04/R03/R24; manifest, source hashes, decode |
| TL03 | Sequence Configuration | Timebase, FPS, PTS, aspect, color, sample rate/channel layout | R03/R23/R24/R21; sequence probe và mapping |
| TL04 | Shot Selection | Selects/rejects, handles, coverage, best take, usability | R04/R07/R06; contact sheet, source ranges |
| TL05 | Cutting & Trimming | Razor, ripple, roll, slip, slide, lift/extract, insert/overwrite, split edit | R07/R23; before/after range diff |
| TL06 | Editorial Grammar | Montage, match cut, cut on action, eyeline, crosscut, insert/cutaway | R07/R06/R01; playback in context |
| TL07 | Continuity Editing | Screen direction, eye trace, spatial/temporal continuity, sound bridge | R07/R05/R19; adjacent shot and audio comparison |
| TL08 | Narrative Editing | Setup/payoff, evidence, causality, structure, ellipsis | R06/R07/R01; beat map and rough cut |
| TL09 | Emotional Editing | Tension/release, contrast, silence, emotional progression | R01/R07/R16/R19; sequence critique |
| TL10 | Rhythmic Editing | Pacing, phrase/beat map, semantic/action anchors | R07/R18/R08; timing map, preview |
| TL11 | Footage Restoration | RF01–46, triage, repair, rescue, correction vs enhancement | R04/R15/R20/R03; raw A/B and residuals |
| TL12 | Transform & Reframing | Crop, position, scale, rotation, anchor, pan/tilt, PIP, perspective | R07/R09/R12/R02; crop/readability QC |
| TL13 | Time Manipulation | Speed, ramps, reverse, freeze, loop, interpolation, pitch/sync | R07/R08/R21/R24; time mapping and motion/audio preview |
| TL14 | Keyframe Engineering | Keyframes, property units, temporal/spatial interpolation, time domain | R08/R09/R11; curve and sampled output |
| TL15 | Graph Editing | Value/speed graphs, derivatives, Bézier, spring, continuity | R08/R09; graph + actual motion playback |
| TL16 | Motion Choreography | Anticipation, staging, follow-through, stagger, secondary motion | R09/R08/R19; intent and motion/SFX preview |
| TL17 | Effect Orchestration | Effect stack/order, scope, blending, procedural/shader/preset | R10/R11/R12; capability probe, A/B |
| TL18 | Layering & Compositing | VC01–25, masks, mattes, roto, tracking, depth, alpha | R12/R11/R02; matte preview, temporal QC |
| TL19 | Transition Design | Hard cut, optical, motion, matte, texture, spatial, sound-led | R07/R09/R10/R19; boundary preview and handles |
| TL20 | Typography Integration | TX/CT/FD, transcript, timing, layout, material, motion | R13/R14/font role/R08; actual Vietnamese render |
| TL21 | Color & Look Integration | Input transform, shot matching, correction, grade, scopes, LUT | R15/R03/R12; scopes and sequence A/B |
| TL22 | Dialogue Editing | Sync, select take, semantic edits, pauses, breaths, crossfade, repair | R20/R07/R21; transcript/ear review |
| TL23 | Music Editing | Spotting, phrase map, stems, cue cutting, ending, silence | R16/R17/R18; cue sheet and audible preview |
| TL24 | Sound Design Integration | Foley, ambience, SFX, actual transients, perspective, bridge | R19/R18/R09; audition and AV playback |
| TL25 | Audio Mixing | Gain, EQ, dynamics, routing, ducking, automation, mastering | R21/R22/R20; meters and audition |
| TL26 | Audio-Visual Synchronization | PTS/sample alignment, drift, speech/action/cue anchors, latency | R23/R21/R24; start/middle/end sync checks |
| TL27 | Audience Attention Design | Saliency, eye trace, information load, pattern contrast, breathing room | R01/R06/R07/R14; playback/critique or actual audience test |
| TL28 | Multi-track Dependency Management | Lock/target, sync groups, semantic patches, ripple closure, concurrency | R23/R03/R28; allowlist diff, conflict fixture |
| TL29 | Timeline Quality Control | Structural, visual, audio, factual, editorial and scope QC | R26/R27/R24; independent review and decoded outputs |
| TL30 | Timeline Optimization & Recovery | Proxy, cache, render, checkpoints, relink, rollback, context | R03/R23/R24/R28; recovery and original integrity test |

### 24.4. Ingest, sequence configuration và chuẩn bị media

| Tác vụ | Phương pháp và điều kiện kiểm định |
|---|---|
| Ingest / logging | Xem/nghe footage thật; inventory, source hash, stream tags, duration, camera/take, markers, shot/action map và defect RF; không nhận định từ tên file |
| Scene detection / selects | Auto detection chỉ là candidate; kiểm boundary, dissolve/flash false positive, duplicate takes, handles và continuity; rejects là tag không xóa source |
| Source/sequence setup | Resolve FPS rational, timebase/PTS, start TC/drop-frame display nếu có, raster/aspect/SAR, orientation, input/output color/range, sample rate/channel map; delivery quyết định sequence phù hợp, không mặc định 9:16/30 fps/4K |
| Mixed frame rates / VFR | Phân biệt interpretation, conform, retime, proxy và interpolation; preserve source PTS and mapping, kiểm cadence/sync; tránh silent fps coercion |
| Audio synchronization | Timecode, clap, waveform/marker alignment hoặc manual verify; kiểm drift đầu/giữa/cuối, không đồng nhất offset với clock drift |
| Proxy / relink | Source ID/hash, original path resolver, source range/PTS/color/audio correspondence; decode proxy và relink original trước final QC; không chỉnh original |
| Track / marker organization | Naming, color labels, scene/word/action/beat/defect markers; annotation là metadata, không bắt buộc dùng mọi marker làm điểm cắt |
| Restoration planning | WF14, xác định defect, usable handles, recoverability, alternate take và output quality; không batch áp tất cả repair |

### 24.5. Cutting & Trimming, editorial operations và rủi ro phụ thuộc

Ký hiệu timeline [in,out) loại trừ frame cuối, integer ticks/rational time; ví dụ A/B/C là clip liên tiếp, không có transition, không phải lệnh native. Trước thao tác xác định source handles, linked A/V, track lock, track targeting/sync lock, anchors, gaps, affected range và downstream closure. Không giả định NLE tự bảo vệ toàn bộ thành phần phụ thuộc.

| Thao tác | Tác dụng | Điều kiện / kiểm sau thao tác |
|---|---|---|
| Cut / Razor | Chia clip tại điểm cắt, không nhất thiết thay duration | Mapping source liên tục, linked tracks và keyframe ownership đúng |
| Trim In/Out | Thay ranh giới sử dụng source | Source handles, gap/overlap, transition và caption anchors |
| Ripple Edit / Ripple Delete | Thay độ dài hoặc bỏ đoạn, dịch các item thuộc scope | Tính delta và affected tracks, không ripple ngoài permit; sync và duration |
| Rolling Edit | Dời ranh giới A/B, giữ tổng duration nếu đủ handles | Kiểm source handle hai phía, dialogue/action continuity |
| Slip Edit | Thay source in/out bên trong cùng sequence interval | Duration/position giữ nguyên; mask, cue, word/action anchors có thể đổi |
| Slide Edit | Dịch B, trim A/C để giữ tổng interval nếu đủ handles | Kiểm ba clip, boundaries và downstream effects |
| Lift / Extract | Lift giữ gap, extract đóng gap theo scope | Gap có chủ đích; track targeting và linked AV |
| Insert / Overwrite | Insert dịch vùng bị ảnh hưởng; overwrite thay vùng đích | Delta, split/trim impact, protected layers/track IDs |
| Three / Four-point Editing | Dùng source/sequence in/out xác định edit | Kiểm duration mismatch; không tự retime để fit nếu chưa được duyệt |
| Match Frame / Replace Edit | Tìm source frame hoặc thay take tương ứng | Source identity, framing, time/retime, sync, effects compatibility |
| Split Edit (J/L cut) | Ranh giới hình và tiếng khác nhau | Audio handles, acoustic continuity, không cắt sai nghĩa |
| Multicam Editing | Chọn góc giữa các nguồn đã sync | Angle/time mapping, audio-follow policy, continuity, drift |
| Rate Stretch | Thay duration qua tốc độ | Retime map, pitch, interpolation, dependencies và consent scope |

```mermaid
flowchart LR
    A[Before: A 40f, B 30f, C 30f] --> B[Ripple: A 30f, B 30f, C 30f]
    A --> C[Roll: A 30f, B 40f, C 30f]
    A --> D[Slip: A 40f, B 30f new source range, C 30f]
    A --> E[Slide: A 50f, B 30f, C 20f]
    B --> F[Check affected anchors and total duration]
    C --> F
    D --> F
    E --> F
```

Ví dụ có đủ handles, cùng timebase, ripple giảm 10 frame, roll/slide giữ tổng 100 frame, slip giữ toàn bộ sequence intervals nhưng đổi source range của B.

- Không áp con số mẫu vào production.
- Cut on action, graphic match, eyeline match, jump cut, montage, reaction shot, establishing shot, parallel editing/crosscut, elliptical editing, continuity, reveal và rhythmic editing là vocabulary mở.
- Phân tích eye trace, screen direction, 180-degree/30-degree conventions như hướng dẫn nghề có thể phá cách có chủ đích; không khóa luật nghệ thuật.
- Giữ chronology và factual claims; loại bỏ filler hoặc ngắt lời chỉ khi không làm lệch nghĩa.
- Bắt buộc áp dụng chẩn đoán và cut plan WF19/mục 26 khi có lời nói hoặc nhịp hành động cần biên tập; không cắt tự động theo ngưỡng âm lượng.

### 24.6. Editorial development — selects, assembly, rough, fine, picture lock, finishing

```mermaid
flowchart TD
    A[WF12 discovery and WF14 diagnosis] --> B[Selects and editorial treatment: read-only plan]
    B --> C{Prototype permit valid?}
    C -->|No| D[Discuss and wait]
    C -->|Yes| E[Staging assembly or representative rough cut]
    E --> F[Style frames, motion and audio previews]
    F --> G[Opus and independent critique]
    G --> H{OWNER approves production contract and sample?}
    H -->|No| D
    H -->|Yes| I[Scoped fine cut and production]
    I --> J[Picture lock when useful]
    J --> K[Finishing and integrated QC]
    K --> L{Quality, scope and approved intent pass?}
    L -->|No| M[Scoped correction or reapproval]
    M --> I
    L -->|Yes| N[Ready for OWNER review]
```

| Giai đoạn | Việc phải đạt, không phải pipeline cứng |
|---|---|
| Selects | Chọn take/range có chất lượng và chức năng câu chuyện, mark alternatives và thiếu coverage |
| Assembly | Thử cấu trúc, giữ source mapping; chỉ staging trong permit |
| Rough Cut | Kiểm ý nghĩa, chronology, pacing, emotion, continuity; placeholder có nhãn, không coi là final |
| Fine Cut | Tinh chỉnh edit points, J/L cuts, audio transitions, resource anchors và durations; kiểm khác biệt từ mẫu duyệt |
| Picture Lock | Chốt cấu trúc hình khi có lợi cho downstream; thay đổi sau lock cần impact analysis, mở lại đúng scope và reapproval nếu ảnh hưởng đã duyệt |
| Finishing | Correction/grade, compositing, motion, text, audio mix/master, deliverable validation; có thể song song với editorial khi dependencies được quản lý |

Các project nhỏ có thể gộp giai đoạn. Audio/music spotting, look development, restoration, typography/VFX labs có thể bắt đầu song song trên snapshot được phép; không đợi picture lock cứng nếu cần tạo mẫu. Không triển khai toàn bộ project trước khi OWNER duyệt mẫu. Nếu rough cut không đủ đại diện cho motion/audio/grade quan trọng, trình prototype bổ sung.

### 24.7. Transform, time manipulation, keyframes và graph

| Nhóm | Kỹ thuật ứng viên và cách vận dụng |
|---|---|
| Geometry | Position, scale, rotation, anchor, crop, reframe, digital pan/tilt, perspective/corner pin, PIP, split screen; kiểm coordinate space, orientation, aspect, safe area, crop subject và độ phân giải thực |
| Punch-in/out | Nhấn nội dung hoặc đổi framing; kiểm source room, eye line, cut continuity, detail loss; không tạo trường nhìn vượt nguồn nếu không có phương án được phép |
| Stabilization / lens | Liên kết RF, kiểm crop/warp và rolling shutter; thứ tự xử lý tùy method, tránh double stabilization |
| Retime | Constant speed, variable speed/ramp, reverse, freeze, loop/boomerang, rate stretch, time echo; định nghĩa mapping sequence→source từng đoạn, handles, audio policy, semantic integrity |
| Interpolation | Frame sampling, blending, optical flow; test cadence, occlusion, ghosting, edge warping, texture; không mặc định optical flow tốt nhất; kiểm actual rendered frames |
| Keyframe | Position, scale, rotation, opacity, effect/mask/audio params; property unit, domain, interpolation, anchor, relative/absolute timing, extrapolation |
| Graph | Value graph, speed graph, spatial path, velocity, acceleration, jerk khi liên quan, easing, Bézier handles, overshoot, bounce, spring/damping, stagger, secondary motion |
| Motion blur | Shutter/phase/sample conventions theo backend; retime, transparency và render cost; phân biệt blur ghi khi quay và blur tổng hợp |

```mermaid
flowchart LR
    A[Story and action anchor] --> B[Sequence time interval]
    B --> C[Time mapping to source PTS]
    B --> D[Property keys in declared time domain]
    D --> E[Value, speed and spatial curves]
    C --> F[Decode and interpolation]
    E --> G[Transform, mask, motion and audio automation]
    F --> H[Actual render]
    G --> H
    H --> I[Timing, sync, curve and artifact QC]
```

Retime làm thay đổi ánh xạ source và sequence; phân biệt keyframe gắn source/action với keyframe gắn clip local/absolute timeline.

- Kiểm keyframe, transcript, word timing, mask/roto, tracking, transition handles, audio stretch/pitch, cue, marker và nested sequence.
- Reverse/freeze có thể không song ánh; không suy ngược một thời điểm duy nhất nếu mapping ambiguous.
- Dùng timebase chính xác thay vì float seconds làm authoritative; quy tắc làm tròn video/audio riêng, xác minh actual decoded PTS.
- Graph tốc độ không đồng nhất graph giá trị; khi dùng tốc độ tức thời phải biết đơn vị, đạo hàm/integration, direction, duration constraint.
- Không dùng đường cong đẹp trên đồ thị thay bằng chứng playback.

### 24.8. Creative finishing và cách bố trí tài nguyên trên timeline

| Chuyên môn / route | Việc thực hiện, thời điểm và phối hợp |
|---|---|
| Motion / VFX / graph | Chọn chuyển động phục vụ action, staging, nghĩa và attention; animate shape/text/transform, effect stack, particles/light, procedural expressions; R08/R09/R10/R11 kiểm graph, render và timing |
| Mask / compositing | Tách nền, matte, roto, tracking/planar/camera, parallax, blend, alpha, adjustment, frame/background/overlay; R12 phối hợp R15/R14/R09; kiểm mask edge, temporality, order và scope theo VC |
| Text / font / caption | Transcript, segmentation, hook/title/lower third/callout/CTA nếu phù hợp, font selection/pairing, semantic highlight, layout/color/material/effect, character/word/reveal/kinetic/spatial typography; căn timing theo ý nghĩa và độ đọc, không tranh chủ thể/lời thoại; kiểm dấu Việt |
| Color / look | Input transform xác minh tags, primary/secondary, exposure/WB, contrast, selective color, power windows/masks, skin tones, shot match, LUT/film emulation/grade; phân biệt sửa lỗi và look, tránh double LUT; scope, sequence continuity, waveform/vectorscope khi có |
| Transitions | Hard cut, match, J/L, dissolve/fade, blur/flare, whip/zoom/rotate, mask/object wipe, graphic/texture/ink, parallax/3D, retime/morph/displacement, sound-led; chọn theo 2 shot và ý nghĩa, kiểm handles và boundary audio/visual; không bắt buộc preset |
| Dialogue / restoration | Sync, chọn mic/take, speech edit, pauses/breaths có ý đồ, crossfade/room tone, repair RF; không đổi nghĩa, không tự bịa lời hoặc ADR, preserve original |
| SFX / Foley / ambience | Spot theo action/transition/narrative anchor, audition thật, transient offset, tail, perspective, spectrum, gain; sound bridge và continuity; không gắn SFX mọi chữ/cut |
| Music | Selection/spotting, beat/downbeat/phrase/tempo map, cue edit, stems/loops, buildup/drop/release/ending, silence; cân lời thoại, emotional arc, quyền, không cắt theo mọi beat |
| Mixing / mastering | Clip gain, automation, EQ, dynamics, de-esser, ducking, channel/pan/stereo, bus/send, latency, loudness/true peak, translation; delivery-specific, không dùng một target chung cho mọi nền tảng |

Với mọi tài nguyên, sử dụng resource card mục 14, anchor/mapping mục 24.9 và negative guards; chỉ dùng khi đã audition/view/probe đủ, có quyền, được duyệt và có giá trị nghệ thuật hoặc kỹ thuật. Nếu không cần chữ, nhạc, chuyển cảnh hay motion, không tự thêm để đủ checklist.

### 24.9. Timeline Timing Intelligence, cue map và attention

Phân biệt narrative, editorial, emotional, motion, visual, text, speech, music, SFX, transition, attention và comedic timing.

- Mỗi quyết định có anchor, onset, intended peak/settle, tail/end, layer priority, lead/lag, rationale, tolerance và dependency.
- Không đồng nhất onset với transient hoặc peak.
- Source-locked, sequence-locked, clip-local, action/word-locked và beat/phrase-locked là các loại anchor; nếu parent đổi, re-resolve hoặc mark stale, không tự dịch tất cả theo beat.
- Đồng bộ cũng có thể lệch chủ đích (J-cut, anticipation, counterpoint) khi được giải thích và duyệt.

| Ví dụ giả định trên đoạn 6s | Interval (s, minh họa) | Ý đồ và dependency |
|---|---|---|
| Footage chính | 0–6 | Hành động hoặc phát biểu chính; anchor từ nguồn thật nếu production |
| Dialogue | 0.3–4.8 | Ưu tiên nội dung, không che bằng nhạc/SFX |
| Push-in | 1–3.2 | Dẫn ánh nhìn đến điểm nhấn; kiểm crop/curve |
| Riser | 1.5–3 | Chuẩn bị nếu ý đồ cần; sync peak/tail, không mặc định |
| Impact | 3–3.6 | Nhấn event ở 3s nếu không xung đột dialogue |
| Text | 3.2–5.8 | Xuất hiện sau khi nhận diện chủ thể; kiểm reading duration |
| Music / ambience | 0–6 | Duy trì liên kết và điều tiết năng lượng; mix theo speech |

```mermaid
flowchart LR
    A[0s: Footage, music and ambience] --> B[0.3s: Dialogue begins]
    B --> C[1s: Push-in begins]
    C --> D[1.5s: Riser begins if useful]
    D --> E[3s: Main event and optional impact]
    E --> F[3.2s: Text, push-in settles]
    F --> G[4.8s: Dialogue ends]
    G --> H[5.8s: Text ends]
    H --> I[6s: Scene boundary]
```

Sơ đồ cue chỉ biểu diễn mốc theo thứ tự; bảng trên không phải số liệu footage thật, mapping production dùng ticks/sample chính xác.

- Attention audit xem visual saliency, eye trace, hierarchy, information pacing, pattern interrupt, anticipation/payoff, emotional contrast, visual rhythm, negative space, silence/breathing room.
- Không ép thay đổi hình sau số giây cố định hay hứa retention.
- Khi có audience evidence hợp lệ mới đo hiệu quả; trước đó dùng critique/rubric theo brief, kiểm watch-through đại diện và cả đoạn chuyển tiếp.

### 24.10. Quản trị timeline, handoff và dependency closure

| Vai trò | Input / công việc / output và phối hợp |
|---|---|
| R01 / Opus, R02 | Shared intent, treatment, style frame, hierarchy; phản biện tổng thể, chốt phương án với OWNER |
| R03 / R04 / R05 | Capability, source/take/shot health, optical/camera analysis; manifest, usable ranges, technical constraints |
| R06 / R07 | Script, story beats, selects, edit plan, cuts, continuity, pacing và picture lock; cue map cho các bộ phận |
| R08 / R09 | Graph/retime, motion choreography, property keys; timing/curve refs cho R19/R14/R23 |
| R10 / R11 / R12 | Effect purpose, implementation, stack, matte/tracking/layer dependencies; preview, alpha/temporal QC |
| R13 / R14 / Font Designer | Copy, transcript, emphasis, typography layout/style, caption timing, font coverage/specimen/rights; phối hợp R07/R08/R09/R15 |
| R15 | Restoration, color pipeline/look, shot match, scopes; review compositing và reframe impacts |
| R16 / R17 / R18 | Emotional score, rights, composition/selection, cue/phrase map, stems/music editing; handoff timing và mix |
| R19 / R20 / R21 / R22 | Sound/Foley, dialogue repair, mix and master; audition, routing, sync, delivery metrics; không che lời thoại |
| R23 | Semantic patches, protected IDs, dependency closure, locks, timeline diff, staging và rollback; không tự duyệt creative change |
| R24 | Render adapter, proxy/original relink, output decode, codec/color/audio/PTS validation, evidence hashes |
| R25 | Reference and open-domain research, method/transfer evidence, technical sources, provenance |
| R26 / Haiku | Snapshot riêng, independent review; scope, factual/technical/creative criteria, evidence; không tự sửa candidate |
| R27 / Opus | Holistic critique, approved preview alignment, regression/trade-off; chịu trách nhiệm sản phẩm, trực tiếp xử lý khó |
| R28 | Plan, DAG, route, checkpoints/leases; không tự cấp permit; broker/controller bảo vệ thao tác |

Handoff không nhất thiết mọi role tham gia; dùng đúng role, shared intent, competency refs và dependency.

- Một accountable lead cho mỗi task, reviewer độc lập.
- Naming, labeling, markers, groups, AV link, track locks, sync locks, track targeting, nesting/precomp/compound, parent/child, adjustment layers, effect order, mask/track matte, audio bus routing và shared preset đều cần quản trị.
- NLE UI lock không đủ bảo đảm scope.

```mermaid
flowchart TD
    A[Proposed edit operation] --> B[Resolve target IDs and source/sequence mapping]
    B --> C[Find direct and transitive dependents]
    C --> D[Predict patch and affected ranges/properties]
    D --> E{All impacts covered by valid permit?}
    E -->|No| F[Stop: propose expanded scope or local alternative]
    E -->|Yes| G[Lock baseline and apply staged semantic patch]
    G --> H[Recompute anchors and dependency validity]
    H --> I[Structured before/after diff plus actual AV QC]
    I --> J{Pass scope and quality?}
    J -->|No| K[Quarantine candidate; rollback or replan]
    J -->|Yes| L[Review candidate; no auto publish]
```

Dependency closure là tập đối tượng/properties/ranges bị ảnh hưởng trực tiếp/gián tiếp, không tự trở thành allowlist.

- Trim A-roll có thể dời B-roll/caption/music cue hoặc làm mất handle transition, sai tracking; slip không đổi duration nhưng đổi source và ngữ nghĩa.
- Nếu OWNER chỉ cho sửa text hook, không ripple timeline để làm đẹp.
- Shared style/node đổi nhiều clip thì local override hoặc xin duyệt.
- Nếu backend chỉ cho ghi file project thô, isolate candidate và kiểm semantic diff; nếu không kiểm được protected changes thì BLOCKED.
- File diff không đủ chứng minh semantic scope và GUI track lock không thay OS/adapter protection.

Concurrent work: cùng baseline snapshot, lock/lease trên affected scope + shared dependencies; patch có precondition hash và expected old values, attempt ID/idempotency key; deterministic merge chỉ khi disjoint và compatible; conflict/stale => reject/rebase under permit, không last-writer-wins.

- Checkpoint giữ timeline ref/hash, pending patch, anchor/lock/permit, last verified artifact, source mappings, approved sample và unresolved conflicts; resume reconcile actual project state và receipts trước mutation.
- Dọn context không xóa canonical records hoặc evidence.

### 24.11. QC timeline, benchmark và nguồn xác minh kỹ thuật

| Nhóm kiểm | Evidence và điều kiện đạt |
|---|---|
| Structure / media | Resolve referenced sources, clips, tracks, ranges, timebase, nested refs, missing/offline, invalid overlaps/gaps, cycles, unsupported effects/fonts; gap/black có chủ đích ghi rõ |
| Editorial | Watch-through actual candidate, compare approved story/timing, cut semantics, action/gaze/screen direction, pacing, duration, factual integrity, continuity, no unwanted flash/black frames |
| Geometry / retime | Crop, stabilization warp, motion blur, interpolation artifacts, anchor consistency, speed graph/output match, source mapping và protected detail |
| Motion / typography / VFX | Actual playback, keyframes, transitions, readable Vietnamese captions, no unintended clipping/overlap, masks/edges/tracking drift, layer order/alpha, preview alignment |
| Color / restoration | Original/repair/creative comparison, scopes when relevant, shot continuity, residual RF defects and new artifacts, preserve source information |
| Audio / music | Dialogue semantics, intelligibility, cuts/crossfades, cue/transient placement, perspective, sync start/middle/end, clipping, bus/phase/loudness/true peak and channel spec |
| Attention / emotion | Whole-video critique vs brief, hierarchy and density, silence/contrast; no unsupported retention claim |
| Scope / regression | Structured project diff including source mappings, protected IDs/ranges/properties, source hashes, AV comparison within predeclared tolerance, no unapproved global effects or ripple |
| Output / delivery | Actual render/decode, duration, orientation, codec, color tags/range, frame timing, audio, caption safe area, original relink and full-resolution QC |
| Efficiency | Measure actual runtime/cache/proxy/context cost where relevant; optimize without trading quality, accuracy, rollback or permission; no unnecessary transcode |

Critical failures per brief veto.

- Nếu candidate giảm chất lượng vs baseline hoặc mẫu duyệt, reject/rework trong permit; trade-off không tránh được trình OWNER, không self-approve.
- QC phải xem/nghe actual output khi hỗ trợ, không đếm checklist hoặc tự chấm confidence.
- Evidence gồm frames/Before-After, actual motion/audio preview, timeline view/export/diff, defect IDs, metadata, reviewer result, provenance/hash/timecode.
- Nếu chỉ có flattened export thì không claim editable timeline diff; nêu giới hạn, đề xuất route khả thi.
- Nếu không thể kiểm cần thiết, mark BLOCKED.

Nguồn technical seed đã đối chiếu khi lập đặc tả (không khẳng định backend trên máy OWNER có cùng capability):

- Adobe Premiere ripple: https://helpx.adobe.com/uk/premiere/desktop/edit-projects/trim-clips/perform-ripple-edits.html — trim, gap.
- Adobe Premiere rolling: https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-rolling-edits.html — edit point, split edit.
- Adobe Premiere track targeting: https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html — target track, match frame, sync lock.
- Adobe Premiere sync lock: https://helpx.adobe.com/uk/premiere/desktop/edit-projects/change-clip-sequence/sync-lock-to-prevent-changes.html — affected tracks trong insert/ripple.
- Adobe Premiere interpolation: https://helpx.adobe.com/sg/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html — sampling, blending, optical flow.
- Adobe Premiere time remapping: https://helpx.adobe.com/nz/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html — variable speed.

Kết hợp nguồn mục 14, 20, 22 và tài liệu backend thực tế.

- Pinterest-first cho visual reference, nghiên cứu đa chủ đề, transfer có kiểm chứng.
- Tự mở rộng nguồn, verify tool semantics/schema/version, thử fixture.
- Không khóa Adobe; không giả OTIO/XML/AAF/EDL/preset interchange lossless; nếu interchange cần probe features, units, timing, effects, captions, audio routing và roundtrip diff.
- Đây là đặc tả, không phải native config.

<!-- VPM:/SRC -->

> **[Chuyển vị trí]** 24.12 Cấu hình bản đồ timeline và schema logic: giữ nguyên văn tại [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](../04_ARCHITECTURE_CONFIG_DEPLOYMENT.md).

<!-- VPM:SRC L3304-L3321 -->
### 24.13. Workflows và runtime dispatch

| ID | Route / công việc | Điều kiện hoàn thành |
|---|---|---|
| WF15 | Timeline planning and editorial development: WF12/WF14 → 24.2–24.6 → 16.1/WF01 | Sequence/media spec, edit plan, selects, representative assembly/rough cut khi được phép, actual prototype, scope/method/approval; fine cut/picture lock khi hữu ích |
| WF16 | Timeline resource/cue and motion integration: WF05/WF08 → 24.7–24.9 → R23 integration | Actual resource analysis, graph/time maps, layer/anchor refs, interdisciplinary handoff, actual AV preview, dependency checks |
| WF17 | Scoped timeline mutation and conflict/recovery: WF02/WF03/WF07 → 24.10 → existing controller | Predicted patch/closure, valid permit, lock, staged diff, conflict handling, rollback/checkpoint and no unauthorized changes |
| WF18 | Timeline finishing, regression and delivery: 24.11 → WF01/WF08 and existing QC | Actual candidate watch/listen/decode, quality and scope checks, review evidence, READY_FOR_OWNER_REVIEW not self-accepted |

WF15–18 là route logic của workflow hiện hữu, không bắt mỗi job chạy đủ bốn route hay tạo thêm gate.

- Source health/repair dùng WF14, discovery WF12; nghiên cứu kỹ thuật/transfer WF04/11/13/10; knowledge invalidation WF06, context WF07/03.
- Trước dispatch kiểm TL capability/skill và negative guards liên quan, role competence, current intent, approved prototype (nếu creative), timebase và baseline, source mapping, rights, affected IDs, dependencies và permit.
- Nếu thiếu bắt buộc thì read-only investigate/lab/clarify trong quyền hoặc block.
- Controller không coi research/preview permission là production.
- Trước khi sửa: resolve closure/locks/preconditions; sau khi sửa: kiểm state thực tế và diff, chỉ refresh các anchor/packet stale trong scope.
- Không âm thầm sửa ngoài allowlist.

<!-- VPM:/SRC -->

> **[Chuyển vị trí]** 24.14 Acceptance bổ sung (A105–A130, giữ nguyên A01–A104): giữ nguyên văn tại [`03_ACCEPTANCE.md`](../03_ACCEPTANCE.md).

<!-- VPM:SRC L3360-L3370 -->
### 24.15. OWNER deliverable và chỉ thị cuối

Khi nhận footage thô, Opus báo cáo tiếng Việt: observed content, inferred topic/emotion/message và alternative nếu material, defect/usable ranges, recommended story/edit approach, sequence spec, resource/cue placement, role coordination, repair/creative trade-offs, preview scope request và essential unknowns.

- Trình actual contact sheet, style frames và representative rough cut/motion/audio preview sau prototype permit.
- Không yêu cầu OWNER chọn từng cut, keyframe, SFX, font hoặc technical setting.
- OWNER duyệt creative approach và scope, không duyệt từng routine operation trong envelope đã duyệt.
- Sau production trình candidate, AV evidence thật, timeline changes/diff, source integrity, protected scope, chất lượng/giới hạn còn lại, independent review và next safe action.
- Mọi mục 0–23 tiếp tục hiệu lực; finishing và speech editorial liên kết mục 25–26.
- Timeline intelligence mở rộng trách nhiệm chuyên môn, không mở rộng quyền thực thi hoặc khóa công thức sáng tạo.

<!-- VPM:/SRC -->
