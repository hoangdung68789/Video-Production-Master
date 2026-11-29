> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Elite_Module_Integration.md -->
# 104 MODULE UPGRADES + 11 OPERATING MODULE INTEGRATION
Không thay nội dung C/E/T/M/O gốc. Đây là overlay chuyên sâu riêng từng ID, bắt buộc route vào task/method/lab nếu module đó active. Mỗi dòng bổ sung focus nâng cao và test/đầu ra chuyên biệt; dùng X02–X10 để triển khai curriculum, decision, proof, negative cases và review. Role trong bảng là chuyên gia hỗ trợ/chủ trì theo task thực tế, không đổi owner/lane/trigger P. Không nhận overlay là toàn bộ khóa học hoặc đã thực hành.

| Module | Role liên quan | Nâng cấp chuyên môn & kiểm chứng |
|---|---|---|
| C01 | R28 | phân biệt studio identity với quyền thật; kiểm role owner và lane từ receipt, reject generic agent. |
| C02 | R03 R28 | bootstrap idempotent theo capability; thử re-extract, restore backup và không đổi originals. |
| C03 | R28 | namespace immutable theo task/attempt, manifest hash và path traversal negative test. |
| C04 | R03 | benchmark backend trên cùng fixture, so fidelity, latency, memory; verify API/version trước chọn. |
| C05 | R01 R06 | audience/goal/facts/source coverage thành decision matrix; thử brief mâu thuẫn hoặc thiếu facts. |
| C06 | R01 R02 | xây creative treatment có visual grammar khác nhau; style frame A/B theo brief. |
| C07 | R06 | beat-to-shot coverage, time budget và gap map; kiểm payoff thiếu cảnh hoặc claim. |
| C08 | R04 | semantic shot logging có time range, confidence và sample coverage; test đoạn blur/cut. |
| C09 | R07 R23 | edit theo beat và source handles; two rough variants, EDL và playback. |
| C10 | R15 | targeted restoration, temporal consistency; kiểm texture detail và artifact thay vì chỉ sharpness. |
| C11 | R15 R03 | explicit color transforms từ source tới delivery, scopes, mixed-lighting shot matching. |
| C12 | R08 | source-time mapping, cadence/occlusion, playback; thử ramp vs giữ tốc độ. |
| C13 | R09 | pose-phase choreography, visual hierarchy, stable anchors; thử alternative motion. |
| C14 | R08 | derive actual value/velocity/acceleration curves và endpoint tolerances, sample render. |
| C15 | R02 R09 R14 | grid/type/motion/transition coherence, subject exclusion qua shot; actual overlay A/B. |
| C16 | R12 | tracking residual, matte edge và occlusion; inspect moving plate. |
| C17 | R16 R19 R21 | audio hierarchy, sound spotting, gain-matched auditions; test silence alternative. |
| C18 | R05 R07 | adaptive crop theo subject trajectory, safe zone; frame sequence kiểm không gian. |
| C19 | R03 R04 | asset integrity, codec/proxy/conform và license; hash/relink/peak resource test. |
| C20 | R28 | checkpoint có revision, lease/idempotence theo host; crash/restore và stale permit negative tests. |
| C21 | R26 R27 | visual QC sampling coverage vs full playback, timecoded issues; seeded defects. |
| C22 | R27 | phân tích nguyên nhân gốc, single-variable experiment, protected axes, giữ baseline. |
| C23 | R28 | compile DAG theo triggers, contracts và approvals, test missing dependency/lock. |
| C24 | R24 R22 | verified delivery spec, full post-encode decode và color/audio/frame mapping. |
| C25 | R26 | claim-to-evidence coverage, verify hash/actual paths; reject schematic thay proof. |
| C26 | R28 R25 | prompt tạo task có role, method, constraints, DoD; thử ambiguity/injection từ reference. |
| C27 | R28 | phân biệt audit/explain/revision/production intent; test scope không tự kích hoạt render. |
| C28 | R01 R06 | ví dụ profile là giả định, không biến mẫu cafe/nhà thành facts; test new brief. |
| C29 | R01 R28 | decision record alternatives, trade-off, uncertainty, stop conditions; replan đúng approval. |
| C30 | R04 R05 | multi-frame semantics và motion/scene change, coverage map; test continuity inference. |
| C31 | R28 | bounded autonomy, retry theo hypothesis, blocked/accepted states; test recovery không bypass. |
| C32 | R28 R26 | separate role invocations, least privilege và consumer receipts; wrong lane negative test. |
| C33 | R25 R28 | Pinterest-first research, verified lesson scope, failure memory, invalidate khi version đổi. |
| C34 | R08 R26 | analytic/numeric curve consistency, units, tolerance, endpoint/cadence negative fixtures. |
| C35 | R05 | screen direction/eyeline/depth/motivated movement; annotated frame và moving-shot test. |
| C36 | R12 R15 | linear/working space, premultiplied alpha, layer order, temporal grain match. |
| C37 | R25 R04 | reference vs authorized asset, scope/license provenance; reject unlicensed production input. |
| C38 | R20 R13 | transcript accuracy, Vietnamese semantic groups và sample timing; fact lock. |
| C39 | R02 R01 | brand tokens, tone, protected logo/claims; mobile and cross-shot consistency. |
| C40 | R03 R28 | vertical slice tool adapter, negative tests, capability-specific readiness, no scaffold-only. |
| C41 | R26 R27 | separate technical/creative QC, blind review, reject unsupported playback. |
| C42 | R23 R03 | roundtrip IDs, timebase, transforms and relink; report unsupported features explicitly. |
| C43 | R26 R27 | prelocked acceptance thresholds, deliberate regressions, representative fixture and actual output distinct. |
| C44 | R23 R28 | handoff consumption map, ownership, dependency-specific invalidation and conflict test. |
| C45 | R27 R28 | bind expert certification to actual task scope, evidence and reviewer; no self-awarded Master. |
| E01 | R10 | effect brief specifies intention, focal point and no-effect alternative; approval by role boundaries. |
| E02 | R10 | classify effects by perceptual function; compare at least clean alternative when major. |
| E03 | R25 R10 | Pinterest-first observable breakdown; separate inferred technique and hidden settings; reproduce independently. |
| E04 | R11 | derive effect graph with unit/type/range constraints and CPU reference; edge cases. |
| E05 | R11 | shader precision, color/alpha and sampler boundary test; GPU/CPU tolerance and performance. |
| E06 | R11 R12 | node ordering, DAG cycle checks, premult and color conversions; bypass comparison. |
| E07 | R09 R11 | expression inputs/timebase, seeded randomness, determinism, error bounds and motion preview. |
| E08 | R08 R10 | transition motivation, velocity continuity, source handles and optical flow artifact test. |
| E09 | R11 R12 | particle lifetime, temporal integration, lighting/material intent, seeded fixture and stability. |
| E10 | R11 R03 | preset schema version, dependency/license, roundtrip parameter fidelity and missing plugin behavior. |
| E11 | R11 R03 | bootstrap minimum effect vertical slice; compile/render/decode actual test, no unsupported claim. |
| E12 | R11 R23 | parameter types/units, dependency and input-output hashes; stale graph and invalid ranges rejected. |
| E13 | R11 R27 | edge/alpha/noise/temporal artifacts, performance budget; actual bypass A/B and playback. |
| E14 | R10 R11 R12 | intent-to-graph-to-composite mapping, cross-role issue resolution and acceptance receipt. |
| T01 | R13 R14 | separate copy intent vs type system; role agreement on semantic groups and protected facts. |
| T02 | R14 | visual weight, hierarchy, optical alignment and grid; compare same-copy layouts at mobile scale. |
| T03 | R14 | font coverage, shaping, variable axes, license and fallback; glyph specimen incl Vietnamese. |
| T04 | R14 R02 | lettering/material/layout responsive rules, subject exclusion; test multiple aspect ratios when needed. |
| T05 | R14 R09 | kinetic typography by semantic emphasis; phases/hold, actual clip not still alone. |
| T06 | R09 R14 | selector units/grapheme clusters, layout stability, motion endpoints; collision fixture. |
| T07 | R14 R11 | text effect with intact glyphs, contrast, alpha and temporal review; clean bypass. |
| T08 | R14 R12 | 3D type geometry, camera, lighting, occlusion and legibility; actual moving sample. |
| T09 | R11 R14 | GPU text sampling/edges/color/premult; validate raster at target sizes. |
| T10 | R08 R14 | multi-property graph, anchor, phase and readable hold; actual curve data and playback. |
| T11 | R14 R11 | parameterized type scale, constraints and long/short copy fixtures; no overflow. |
| T12 | R13 R14 | title sequence, brand reveal, end card and information pacing; facts and readability. |
| T13 | R13 R14 R20 | Dynamic Caption semantic grouping, verified word alignment, emphasis/animation/hold and phone-scale review. |
| T14 | R12 R14 | spatial type, track residual, perspective, occlusion and subject exclusion through shot. |
| T15 | R25 R14 | Pinterest-first type breakdown, derive independent layout; no inferred exact font/preset without evidence. |
| T16 | R14 R03 | versioned text presets, editable semantics, fallback and roundtrip; rights scope verified. |
| T17 | R14 R13 | NFC/NFD, grapheme shaping, marks, currency/units and line breaks; actual glyph and motion test. |
| T18 | R14 R27 | legibility/readability/accessibility, target UI mask, contrast over time and performance review. |
| T19 | R14 R23 | font/text/graph/cue contracts, consumption map, backend capability and stale dependencies. |
| M01 | R16 | audio treatment with emotional arc, dialogue space, picture/brand constraints and role scope. |
| M02 | R16 | psychoacoustic intent, contrast, silence and energy; gain-matched cue comparison. |
| M03 | R17 | meter, rhythm, harmony, motif and phrase analysis from heard/score evidence; uncertainty tracked. |
| M04 | R17 | track provenance, commercial/platform/territory scope; reference-only cue never final. |
| M05 | R17 | original motif, development and resolution; actual playable demo and source when backend permits. |
| M06 | R17 | arrangement density, instrumentation, stems and headroom; A/B context with picture. |
| M07 | R18 | onset/downbeat confidence, tempo drift and manual verification through listening. |
| M08 | R18 | phrase-based edits, splice/crossfade/tail/phase test; actual audio A/B. |
| M09 | R18 | stretch/pitch separation, transient and artifact checks, preserve musical intention. |
| M10 | R18 R07 | frame/sample AVHitMap, intentional offsets and phrase boundaries; synced playback. |
| M11 | R21 R08 | automation value/units, attack/release/endpoint, interpolation and actual audio plot. |
| M12 | R19 | diegetic layers, contrast, sonic perspective and quiet alternatives; context audition. |
| M13 | R19 | action/material cue IDs, transient sync and room tone; isolate/context actual listening. |
| M14 | R20 | dialogue edit preserves meaning/cadence, facts and caption timing; transcript check. |
| M15 | R20 | spectral repair per defect, gain-matched comparison and intelligibility; no invented lost speech. |
| M16 | R20 R21 | stem separation bleeding/artifacts/rights, A/B listening; fallback original if worse. |
| M17 | R21 | DSP transfer, impulse/sine/silence and stability, actual effect graph and headroom. |
| M18 | R19 R21 | acoustic perspective, stereo/mono compatibility and phase; context listening. |
| M19 | R16 R17 | sonic identity motif/variation consistent with brand; distinct original or licensed assets. |
| M20 | R21 | bus gain staging, dialogue masking, dynamic automation, mono/phase and listening. |
| M21 | R22 | delivery-specific loudness/true peak/sample rate, post-encode verification and dynamics preservation. |
| M22 | R25 R16 | Pinterest-first audio theory diagrams and source tracing; actual listening needed for claims. |
| M23 | R21 R03 | audio preset parameter units/version/license, DSP roundtrip and missing dependencies. |
| M24 | R26 R27 | technical measurements vs independent listening coverage; deliberate clipping/sync regressions. |
| M25 | R03 R21 | audio capability probe, playable fixture, actual encode/decode and backend limitations. |
| M26 | R23 R21 | sample-accurate stems/cues/automation handoff, hashes, picture lock and consumer proof. |

| Operating module | Role | Tích hợp mới |
|---|---|---|
| O01 | R28 | entrypoint X/P/L, role/module index; reject activation chỉ scaffold |
| O02 | R28 R26 | role/lane/permission verified, independent review; negative wrong role |
| O03 | R23 R28 | curriculum/research/level hashes trong shared state, protected registry và schema |
| O04 | R28 R23 | task contract bind expert scope, receiver consumption, failure ticket |
| O05 | R28 | learning gap/research/prototype tasks trong DAG theo dependency; không thêm gate |
| O06 | R28 R03 | route active role/module và lab đúng profile, không nạp 28 dossier mọi job |
| O07 | R23 | invalidation khi source/method/curriculum/retime đổi, reject stale patches |
| O08 | R28 | recover verified research/lab receipts, bounded retry, không replay stale permits |
| O09 | R26 R27 | Anti-Amateur checks G04/G07/G12/G13, technical vs creative review |
| O10 | R27 | same-source benchmark, protected axes, actual playback và user taste |
| O11 | R03 R28 | 5 suite extraction, registry checks, access/host/media/capstone smoke phân biệt |


---

