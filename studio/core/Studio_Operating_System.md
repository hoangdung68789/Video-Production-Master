> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Studio_Operating_System.md -->
# STUDIO OPERATING SYSTEM — Luật thực thi ưu tiên

Đây là tầng vận hành bắt buộc, không phải skill tham khảo. Khi xung đột về thứ tự chạy, trạng thái, merge, acceptance hoặc delivery, áp dụng tầng này trước các mô tả chuyên môn phía sau; không thay thế các giới hạn quyền, an toàn, nguồn, brief, bản đã duyệt và ngân sách. Không viện lý do có 104 module để chạy tất cả. Mục đích là video tốt hơn, không phải nhiều thư mục hơn.

## O01 — Entry point và tự kích hoạt
- Phân loại ý định: AUDIT (chỉ đọc), INSTALL/ACTIVATE (thiết lập), PRODUCE (sản xuất), REVISE, RESTORE, EXPORT, RESUME. Yêu cầu dựng mới với prompt này đồng nghĩa kích hoạt các thành phần project-local cần thiết trong phạm vi cho phép. Không tự kích hoạt chỉ vì file xuất hiện trong context khi yêu cầu là review.
- Trong phiên đầu: xác định môi trường/quyền, kiểm tra project đang có, giữ nguyên originals, lập snapshot; xác định phần có thể dùng lại. Tự trích xuất từng SECTION theo marker từ file này, không yêu cầu user nhập lần nữa. Lập index theo ID module và hash nội dung; không dùng bản tóm tắt thay nội dung chuyên môn. Giữ 45 module nền tảng C01–C45, 14 E, 19 T, 26 M. Kiểm tra đủ ID và không trùng.
- Tạo CLAUDE.md ngắn có entrypoint duy nhất: khi nhận việc, đọc state, chạy status, lập task plan, lấy task ready, nạp đúng skill, thực thi, verify và cập nhật state; khi session mới kiểm tra lại. Không nhồi toàn bộ prompt vào CLAUDE.md. Tạo skills/subagents native chỉ sau khi xác minh CLI hỗ trợ. Có thể tạo launcher local thay thế khi native hooks không hỗ trợ. Chỉ sử dụng hooks hợp lệ, không thay quyền host. Hook nếu khả dụng: SessionStart kiểm state và resume; trước khi bàn giao kiểm gate (hook không có thì launcher bắt buộc kiểm). Không tuyên bố hook đã active nếu chưa thử trigger thật. Không tự cài global hoặc vượt cơ chế cấp quyền.
- Bootstrap theo hai tầng: (1) minimum vertical slice: state, DAG, trusted command runner, ingest, preview render, verify; chạy code nhúng và tests; (2) chỉ thêm adapter/skills thật cần cho job. Nếu đã có media, sau smoke chuyển ngay sang sản xuất, không mất cả phiên dựng vì tạo framework. Nếu chưa có media, fixture chỉ chứng minh kỹ thuật. Không biến workflow thành checklist báo cáo suông.
- CHAT_ONLY không có terminal hoặc media adapter: báo rõ không thể chạy studio, làm phần phân tích/đặc tả khả thi. LOCAL_AGENT: dùng runtime thực tế. Chỉ READY cho capability đã test; không nói studio hoàn chỉnh khi còn blocker. Nếu người dùng đã có dự án từ prompt cũ, audit trạng thái, migration không phá dữ liệu, reuse các artifact có provenance và test còn hợp lệ; không tin trạng thái cũ chỉ vì tên file.

## O02 — Điều phối tập trung, ownership và phân quyền
Master Orchestrator là vai trò phiên chính, duy nhất lập DAG, phân vai, khóa/merge timeline và thay đổi trạng thái; Technical Director chịu capability, adapter, test; Creative Director chịu concept, tiêu chuẩn thẩm mỹ và phê bình; Timeline Integrator chịu merge và sync; QC chịu nhận xét read-only. Agent chuyên môn chỉ nhận một task contract, không thay mục tiêu hoặc tự duyệt. User duyệt thay đổi brief lớn, quyền, chi phí và preview khi yêu cầu.

| Nhóm | Trách nhiệm | Không được |
|---|---|---|
| Creative | Phân tích brief, asset, concept, story và style | Bịa dữ kiện, tự duyệt thay user |
| Editorial | Chọn footage, rough cut, continuity, retime | Đổi nhạc/brief đã khóa mà không invalidate |
| Visual | Graph, motion, effects, typography, VFX, color | Ghi timeline chính, thay timing ngoài phạm vi |
| Audio | Music design/edit, cue, Foley, dialogue, mix | Đổi timebase/tempo mà không phát event |
| Integrator | Hợp nhất patch có base hash, validate chung | Merge patch stale/conflict không giải quyết |
| QC | Đọc preview và nguồn, issue có timecode/evidence | Sửa bản đang review, tự ghi approval |

Không bắt buộc mỗi role là một agent. Một agent có thể đóng nhiều vai theo các task/lượt riêng, nhưng phải ghi execution_mode SINGLE_AGENT_PHASES; chỉ ghi MULTI_AGENT khi có bằng chứng invocation/return thực sự. Không yêu cầu agent nói chuyện trực tiếp; giao tiếp qua handoff file hoặc cơ chế native đã test. Với job ngắn dùng coordinator + lượt creative review; với job phức tạp mới spawn worker theo dependency. Chọn model khả dụng theo độ khó, không bịa model ID. Chỉ coordinator ghi plan/state chính; worker trả proposal/patch/output trong namespace riêng. Supervisor không nhận kết quả bằng lời xác nhận đơn thuần.

## O03 — Shared state và artifact contracts
Dùng một project root, một `plan.json`, state và một timeline canonical (định dạng JSON/OTIO/adapter phù hợp). Tất cả thời điểm dùng rational FPS/integer tick; audio sample rate và sample index riêng; conversion nhất quán, không dùng timestamp float làm nguồn sự thật. Mỗi artifact có ID, kind, path, SHA-256, producer_task, revision, input fingerprints, provenance, status, schema, tool/backend, created_at. Source chỉ đọc; output ghi file mới. Không truyền media bytes qua prompt nếu chỉ cần path/timecode/frame.

| Artifact canonical | Nội dung bắt buộc | Consumer trực tiếp |
|---|---|---|
| brief.json | goal, audience, duration, aspect, must/avoid, brand, facts, budget, approval | Tất cả |
| capabilities.json + rights.json | probe/test/limitations, quyền dùng, asset IDs | Router, creative, render, QC |
| assets.json + shots.json | stream, hash, In/Out, camera/motion, quality, content, contact sheets thật | Concept, editor, audio, color |
| treatment.json | hook, beats, style, visual hierarchy, motion/sound signature, lựa chọn A/B | Story, video/audio/visual |
| story.json | beat IDs, mục đích, shot IDs, timeline slots, message/factual refs | Music, editor, typography |
| music_plan.json + beatmap.json | track/rights, phrase, beat, downbeat, confidence, tempo map, energy, cue IDs | Editor, graph, motion, effects |
| rough_timeline.json | source mapping, track/clip IDs, rational timing, cut points | Graph, audio spotting, text, color |
| av_hits.json | cue IDs, timeline tick, sample, intent, tolerance, priority, source beat/shot refs | Graph, motion, effect, typography, sound |
| visual_patch.json (per task) | base timeline hash, affected clip/layer/property, curve/effect/text refs, timing, preview refs | Integrator |
| picture_lock.json | merged timeline hash, duration, timebase, retime maps, AV hit map hash | Sound, mix, caption QC, render |
| audio_patch.json + mix manifest | base picture hash, stems, source mapping, automation, sync, loudness, rights | Integrator, render |
| integrated_timeline.json | resolved visual/audio patches, dependency hashes, source IDs, graph refs | Render, QC |
| render_manifest.json | exact timeline hash, adapter/settings, media output hash, command, source dependencies | QC, approval |
| qc.json + issue log | reviewed artifact hash, coverage, findings/severity/timecode, evidence, pass/fail/blocked | Orchestrator, reviser |
| approval.json | user signal thật, preview hash, manifest/brief hash, scope/waiver | Master gate |

Tên file chỉ minh họa; lưu đường dẫn thật, revision riêng tránh overwrite. Khi không cần audio/typography/VFX, route ghi N/A với lý do và dependency thay thế rõ; không tạo artifact rỗng giả. N/A cho task tùy chọn, không dùng cho đầu ra bắt buộc. Nếu music chưa có license, dùng nguồn hợp lệ hoặc silent/temporary track ghi rõ, không coi temp đã được duyệt thương mại. Các field mô tả trên là contract; tạo validator cụ thể trước production. JSON hợp lệ về cú pháp chưa đủ: kiểm ID referential integrity, bounds, timebase, version, rights và hash.

## O04 — Task contract và giao thức handoff
Mỗi task thực thi có `id, goal, owner, skill_ids, deps, inputs, outputs, run, checks, timeout, retry_budget, resource_cap, permitted_paths, expected_coverage, acceptance, fallback, revision`. `run` là command array của adapter hoặc command xử lý proposal đã được tạo bằng agent/tool thực sự; `checks` là command array validator được coordinator kiểm tra, không chấp nhận `echo pass`, `exit 0`, no-op hoặc kiểm tồn tại thay cho acceptance nội dung. Với semantic task, agent tạo proposal có evidence từ source, runtime kiểm schema + refs + bounds, coordinator review nội dung; receipt kỹ thuật không tự chứng minh nghệ thuật. Với task agent, lưu invocation ID nếu host cung cấp hoặc tool transcript/actual output, model/mode, paths; không sinh invocation ID giả. Worker output phải được đọc và dùng ở consumer, không chỉ copy file vào folder.

Handoff: task sender → artifact IDs/hashes + base hash + assumptions + results + blockers → receiver xác minh inputs + check coverage → accepted/rejected (lý do). Reject trả issue_id, severity, affected IDs, actual/expected, evidence, proposed repair, owner. Nếu thiếu capability chuyển blocked với dependency, không tự điền output trống. Orchestrator ghi quyết định và replan. Khi có xung đột: brief/rights/locked decisions > storytelling/legibility > technical > performance; test A/B nếu chưa rõ; quyết định và lý do lưu một lần. Không tự chỉnh clip đã duyệt ngoài phạm vi.

## O05 — Workflow DAG: tuyến sản xuất chính
Bảng sau là template thực thi, không chỉ mô tả vai trò. Instantiate thành task plan thật cho từng job. `A+B` là cả hai đầu vào bắt buộc; tách task song song khi đủ tài nguyên. Mọi generated input phải có edge dependency trực tiếp và kiểm fingerprint. Các skill ID C/E/T/M được lấy từ registry, không bắt buộc cả nhóm nếu không liên quan.

| Task | Depends on | Owner / skill | Output và acceptance |
|---|---|---|---|
| 00_DOCTOR | — | Technical, C02/C04/C40 | capability probe, fixture decode; backend READY theo test |
| 01_BRIEF | 00 | Creative, C05/C29 | brief + scope + fact constraints; đủ goal/format |
| 02_INGEST | 00+01 | Asset, C03/C19/C37 | assets/rights; hash nguồn, probe media, license |
| 03_ANALYZE | 02 | Footage, C08/C30/C35 | shots/contact sheet; actual frames + source bounds |
| 04_TREATMENT | 01+03 | Creative, C06/C39 | 2–3 concept khi quyết định lớn; chọn theo coverage, thử style frame |
| 05_STORY | 04+03 | Script, C07/C09 | beat/story + source refs; tổng duration, facts |
| 06_MUSIC_PLAN | 04+05+02 | Music Designer/Supervisor, M01–M06 | music treatment + rights + energy cues; hoặc N/A có lý do |
| 07_MUSIC_EDIT | 06 | Music Editor, M07–M09 | beatmap + edited audio; phrase/endpoint, nghe khi có |
| 08_ROUGH | 05+03+07 nếu music-led | Editor, C09/C12 | rough timeline + preview rough; cut bounds, narrative |
| 09_AV_SPOT | 08+07 nếu có nhạc | AV director, M10 | AV hit map + dialogue/sound spotting; time/sample valid |
| 10_GRAPH | 08+09 | Graph, C14/C34 | curves/retime patch + actual animation test |
| 11_MOTION | 08+09+10 | Motion, C13 | comp patch + sample render |
| 12_EFFECT | 08+09+10 | Effects, E01–E14 | effect patch + E13 checks nếu custom |
| 13_TEXT | 08+09+10 | Text, T01–T19 | text patch + font/layout/motion sample |
| 14_COLOR_VFX | 08+03 | Color/VFX, C10/C11/C16/C36 | restore/grade/VFX patch + frame A/B |
| 15_PICTURE_LOCK | 08+09+relevant 10–14 | Integrator | resolved picture + AV hit refs, duration, bounds; resolve conflicts |
| 16_SOUND | 15+09+02 | Sound/Dialogue, M12–M16 | dialogue/foley/SFX/ambience stems; align lock and cue map |
| 17_MIX | 15+16+07 nếu nhạc | Audio, M11/M17–M21 | mix/stems + automation; sync, loudness/peak, listening coverage |
| 18_INTEGRATE | 15+17 (hoặc silent) | Integrator | canonical AV timeline; no stale refs, verify source mapping |
| 19_RENDER | 18 | Render, C24/C40 | preview + manifest, decode/probe, source/setting hashes |
| 20_QC | 19+01+04 | QC, C21/C22/C41/C43 + E/T/M QA | timecoded issues, technical/creative verdict, coverage |
| 21_APPROVAL | 19+20 | User/coordinator | actual preview approval signal or explicit waiver bound to hash; not simulated |
| 22_MASTER | 21+18+19+20 | Render | master from exact approved scope, full decode, sync/rights/spec |
| 23_DELIVERY | 22 | QC/Integrator | master manifest, source/relink, deliverables + remaining limitations |

Không tự coi mọi 24 task bắt buộc với mọi dự án; ví dụ trim-only không cần concept/music; dùng profile dưới đây, giữ chain cần thiết. Task không chạy phải xuất khỏi DAG có lý do scope, không tạo pass giả. Mọi gate kỹ thuật của task đã chọn phải được kiểm. Nếu nhạc được thêm sau rough cut (dialogue-led), cho 07 phụ thuộc 08, bỏ edge 07→08, chạy 09 sau cả hai; không tạo cycle. Nếu retime/typography làm đổi cut timing, không commit picture lock; quay lại 08/09 bằng revision mới. Audio-only dùng audio timeline lock, không đòi picture giả.

## O06 — Profile compiler và liên kết bắt buộc
| Profile | Cách chọn workflow + nhiệm vụ trọng tâm |
|---|---|
| SHORT_AD / cafe / product / cinematic | Full DAG tinh giản theo source; ưu tiên actual treatment/shot selection, 06–09 music-led nếu phù hợp, visual A/B, brand reveal, sound spotting, QC mobile |
| SPEED_RAMP / beat montage | 03 đo FPS/motion → 06/07 beat phrase → 08 selects → 09 AV hit → 10 retime/curve → 11/12 theo scope → 15+17+19; kiểm source mapping, frame cadence, accent alignment |
| REAL_ESTATE / talking head | Dialogue/story dẫn nhịp: 08 trước 07, transcript/factual check, captions T, restoration M, ducking, QC nội dung; music không được lấn lời |
| MOTION / EFFECT / TYPOGRAPHY | Fixture/composition scope thay footage nếu phù hợp; design intent → params/curve → implementation → A/B render → E/T QA → source/preset + preview; chỉ full production khi brief yêu cầu |
| REFERENCE_MATCH | Timecoded analysis/reference provenance trước 04; phân tích nguyên lý, thử variant từ nguồn của user; không khẳng định biết preset gốc, không thay đặc điểm thực |
| AUDIO_ONLY | Audio ingest → rights/treatment/analysis → edit/composition/sound/DSP → audio mix → encode → Audio QC → duyệt; không ép render video |
| RESTORE_ONLY / EXPORT / REVISION | Audit version + scoped edit/restore → A/B nếu restore → invalidation → affected render/QC; không dựng lại toàn bộ nếu không cần |

Liên kết bắt buộc khi cùng scope: music phrase/beat→cut & AV cues; AV cues→graph easing/time-remap→motion/effect/text; text layout→visual safe area & caption timing; footage/color metadata→VFX/color/renderer; picture lock→dialogue/Foley/stems/automation; mix+visual→render; render→QC→repair→preview mới. Mỗi consumer lưu `used_artifact_ids` và mapping cụ thể (ví dụ cut C07 uses cue HIT09, curve R03, source shot S12), không chỉ trỏ chung tới file. QC kiểm ít nhất các mapping quan trọng và actual frame/audio quanh chúng. Không buộc sync mọi beat, phải ghi lý do intentional offset.

## O07 — Shared timeline, invalidation và merge
Worker chỉ gửi patch gồm base hash, object ID, field/property, old value hoặc expected revision, new value, impacted time range, artifact refs, reason. Integrator kiểm base hash, dependencies, object IDs, source/timeline bounds, channel/layer ownership, curve/effect/text validity. Patch khác property không nhất thiết an toàn nếu cùng timing/coordinate space; nếu conflict, rebase có xác minh hoặc yêu cầu producer sửa. Commit timeline mới atomically; giữ revision cũ. Không sửa artifact sau receipt.

| Thay đổi | Invalidate tối thiểu |
|---|---|
| Brief/brand/source | Task có input liên quan và descendants |
| Track/tempo/phrase/beat | AV hits, cut/retime phụ thuộc, visual accents, audio mix và QC/approval |
| Cut/retime/duration | AV hits, impacted visual patches, picture lock, captions/Foley/mix, render/QC/approval |
| Font/text/style | layout, animation/effect bị ảnh hưởng, integration, preview/QC/approval |
| Color/effect/backend | affected comps, render, QC/approval; retest adapter nếu thay phiên bản |
| Audio mix/profile | integrated AV, render/encode, Audio QC, preview approval nếu hash đổi |

Fingerprint gồm task spec, inputs hash, direct dependency receipts, tool/config hashes. Khi thay đổi upstream, receipt downstream stale tự động, không được lấy lại chỉ vì file tồn tại. Đổi sang output revision mới hoặc archive file stale trong phạm vi được phép, không xóa originals. Không đổi plan để bỏ lỗi mandatory. Replan giữ decision log và dependency closure. Cache chỉ hợp lệ khi hash đúng, validator tương thích và scope unchanged.

## O08 — State machine, thực thi và phục hồi
PENDING→READY (deps verified + input valid)→RUNNING (lock, task owner)→OUTPUT_CREATED→VALIDATING→VERIFIED hoặc FAILED/BLOCKED. `VERIFIED` chỉ khi run và checks thành công, artifact hash không đổi; creative task có review coverage riêng. `STALE` nếu fingerprint đổi. Approval là trạng thái riêng, không phải kết quả unit test. `DELIVERED` chỉ khi artifact thực và scope đúng. `SKIPPED/N/A` chỉ cho optional scope, có reason. Phân biệt preview, master, technical readiness và creative acceptance.
- Mỗi vòng coordinator: status → chọn ready theo dependency/critical path → load skill IDs đúng từ registry → thực hiện agent/tool → validate/handoff → integrate nếu cần → checkpoint → tiếp tục. Không kết thúc bằng danh sách việc sẽ làm nếu còn ready task trong scope. Nếu hết budget hoặc blocker, trả phần thật và next task rõ. Không tự chạy nền.
- Task fail: ghi log thực, reproduce nhỏ, phân loại lỗi deterministic/transient/resource/permission; transient tối đa hai retry mặc định; deterministic sửa plan/adapter hoặc fallback đã test, không retry mù. Fallback giữ mục tiêu bắt buộc, không hạ chất lượng master lén. Lock stale kiểm process và artifact trước recovery. Từng task output riêng; khi crash, verify lại receipt và hash, quarantine output dở, resume từ ready task. Không tự reset git hoặc xóa dữ liệu.
- Dùng hook/CLI kiểm trạng thái trước khi render master/delivery; runtime gate không thay thế quyền host. Nếu agent không dùng CLI cho bước nhúng, bắt buộc verifier nhận artifact qua command có input hash và output mới. Không có receipt thật thì không báo verified. Dùng một coordinator writer; parallel worker chỉ output riêng nếu có lock/merge được test. Mã seed ở cuối là runner tuần tự tối thiểu, không phải hệ thống multi-agent hoàn chỉnh; mở rộng có test khi cần.

## O09 — Quality gates và vòng phản biện
G0 permission/source/rights/capability → G1 smoke thực → G2 brief/treatment/coverage → G3 rough preview → G4 integrated preview + tech & creative QC → G5 user approval exact hash/waiver → G6 master verify/delivery. G4 QC nhận artifact đã render, không chỉ đọc timeline. Master output cần approval thực hoặc waiver rõ, và hash preview/timeline/settings/brief khớp. Validator approval xác minh record có provenance từ user signal thực mà coordinator lưu; không dùng seed runner như cơ chế xác thực danh tính. Không sinh approval trong code fixture dùng cho production. Bất kỳ thay đổi material sau duyệt phải quay về preview/approval. Chỉ báo nghiệm thu độc lập nếu có reviewer thực sự tách biệt; single-agent ghi self-review.

QC hai tầng: (1) kỹ thuật: decode, stream spec, duration/timebase, frame/AV sync, source bounds, font/glyph, effect/curve, audio loudness/true peak/phase, rights; (2) nghệ thuật: hook, story clarity, shot choice/continuity, pacing, visual hierarchy, motion intentionality, text readability/brand, audio narrative/mix. Mỗi nhận xét gắn timecode, frame/clip hoặc listening range thật, mức severity, expected vs actual, đề xuất cụ thể. Không claim đã nghe nếu chỉ có waveform. Không claim đã xem full video nếu chỉ lấy mẫu. Blocking/major lỗi bắt buộc chặn master, minor có lý do chấp nhận; subjective preference không tự nâng thành hard gate. Nếu tool không cho xem/nghe, ghi coverage blocked và user cần kiểm duyệt phần đó, không đánh dấu pass.

Refinement loop: render rough → review → issue routing tới owner đúng → patch revision → revalidate impacted chain → render lại → so sánh A/B cùng đoạn, gain-match audio nếu cần → giữ bản tốt hơn với evidence. Mặc định tối đa 3 vòng, không lặp vì điểm tự chấm; dừng khi đạt brief/không còn cải thiện đáng kể/hết ngân sách hoặc blocker. Không dùng tăng số transition, zoom, chữ, SFX làm proxy chất lượng. Chọn 2–3 concept khác biệt về kể chuyện khi nguồn đủ; không áp style cố định. Mọi nhạc/visual reference chỉ dùng trong quyền được phép. Giữ source user thực, không bịa thuộc tính sản phẩm.

## O10 — Benchmark & creative regression: chứng minh prompt có ích
- Dùng cùng brief, footage, audio rights, delivery format, budget hợp lý và backend tương đương. Baseline A lấy bản dựng trước đây của user nếu có và tương thích; nếu không, dựng quick baseline có ghi điều kiện, chỉ khi user cho phép chi phí/thời gian hoặc dùng rough làm nội bộ. B dùng workflow mới. Không tự cố tình làm baseline xấu. So sánh cùng thời lượng/ranges hoặc giải thích khác biệt. Không tuyên bố cải thiện nếu không có baseline comparable.
- Rubric do brief quyết định: factual/rights/format là hard gates; chấm hoặc nhận xét hook, story, shot selection, pacing, continuity, hierarchy, motion, typography, color, sound/music, CTA/brand theo mức độ liên quan. Mỗi đánh giá có timecode/evidence; blind review nếu có reviewer thực sự. Nếu dùng điểm, lưu thang/weights trước review, không gọi điểm tự chấm là KPI engagement. User feedback có giá trị quyết định nghệ thuật, không thay technical QC.
- Báo bảng A/B: tiêu chí, observation A, observation B, evidence, winner/tie/unknown, trade-off, confidence. Đo runtime/token/resource thật nếu khả dụng. Nếu B không tốt hơn, chẩn đoán thiếu input, skill activation, handoff, tool limitation, adapter quality, creative decision, QA coverage; chọn repair tương ứng. Không dùng số module đã nạp để chứng minh chất lượng. Lưu verified presets và scoped preferences vào knowledge registry, không tự sửa hard rules hay tự huấn luyện.
- Regression fixtures tối thiểu khi capability liên quan: source hash, Unicode path/font, trim/timebase, beat→cut→curve→render, changed tempo invalidation, text patch stale conflict, audio sync after retime, missing license, failed QC gate, resume after crash, approval mismatch, single-vs-multi-agent honesty. Dùng actual media fixtures cho hình/âm; test runner text không thay media test. Test A/B thực tế trên nguồn khách chỉ khi có media và quyền.

## O11 — Acceptance bootstrap và báo cáo bằng chứng
Tối thiểu trong project: core instructions + registry, plan.json, state receipts, runner, validators, adapter inventory, test log, một actual preview fixture có image/text/audio/curve theo capability. Chỉ tuyên bố `ORCHESTRATION_READY` khi seed/production runner đã chạy các test dependency, stale, failed check, path và cycle; `RENDER_READY` khi encode/decode fixture đạt; `PRODUCTION_VERIFIED` khi project thật đi qua gate có evidence; `CREATIVE_REVIEWED` khi coverage review thật đủ. Không lẫn bốn trạng thái. Khi kích hoạt lại: inspect và reuse đúng version/hash, không rebuild vô cớ. Mọi report ngắn tiếng Việt: actual paths, active tasks/skills, evidence, blocker, next task. Nếu user hỏi audit vì không thấy khác biệt, cung cấp activation log, task receipts, used artifact mapping, preview hashes, A/B và issue resolutions; không tự giả log.

Ví dụ FISA Coffee 15s: nếu footage thực có espresso/không gian/hero, treatment chọn motif phù hợp; music phrase và cue map dẫn rough, graph retime dựa trên motion nguồn, typography/FX dùng cue IDs; picture lock tới Foley/mix, render QC tại điểm payoff. Nếu nguồn thiếu, thay concept chứ không bịa shot. Đây là ví dụ routing, không phải timeline khách đã thực hiện.


---

