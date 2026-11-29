> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Runtime_Implementation.md -->
# RUNTIME IMPLEMENTATION — lớp thực thi bổ sung bắt buộc

## A. Quy tắc chuyển đổi, không xây lại studio từ đầu

Giữ nguyên P00–P12, 28 role cards, O01–O11, C01–C45, E01–E14, T01–T19, M01–M26. Phần này cụ thể hóa cách hiện thực P, không cấp quyền mới, không thay thế các gate và không nới tiêu chuẩn. Ưu tiên quyền, bảo mật, license, nguồn gốc và phê duyệt thật → P + Runtime Implementation → O → chuyên môn. Mọi câu cũ cho phép single-agent, hạ effort, bỏ gate, dùng QC giả hoặc chạy lệnh trực tiếp đều không áp dụng ở chế độ strict. Không coi file này là runtime đã cài. Không tự tạo tên model hoặc tuyên bố hỗ trợ model; probe đúng provider và CLI. Không chuyển sang model khác khi chưa được owner cho phép rõ ràng. Không tự gọi API trả phí, không gửi media ra ngoài.

### A1. Trình tự kích hoạt có điều kiện nghiệm thu

| Phase | Công việc bắt buộc | Exit condition |
|---|---|---|
| A0 | Audit read-only, xác định host, nguồn, quyền, phiên bản, repo, cấu hình thực tế | inventory + hash + blockers |
| A1 | Backup, trích SECTION và mười Python blocks vào namespace riêng; tạo index, merge CLAUDE.md tối thiểu | diff, manifest và kiểm thử idempotence |
| A2 | Chạy cả năm test suites; probe backend, thử encode/decode fixture | actual stdout, fixture, báo cáo capability riêng |
| A3 | Tích hợp controller, SQLite, approval transport, permission broker, model metadata; khóa quyền writer | negative tests trên host thật, không chỉ mock |
| A4 | Chọn profile công việc; test năng lực các vai trò cần dùng; chuẩn hóa method đã thử | competency + method registry theo backend/version |
| A5 | Chạy job đại diện với G01–G15; dừng đúng approval gate | preview thật, evidence, dependency receipts, user decision |
| A6 | Benchmark so với bản trước nếu có cùng input/brief; cập nhật knowledge đã kiểm chứng | kết luận có bằng chứng, giới hạn, không tự tuyên bố thắng |

Nếu job thực có sẵn, không chờ xây mọi plugin hoặc 28 chứng nhận mới bắt đầu discovery. Chỉ triển khai vertical slice cần cho job. Mỗi phase báo READY/BLOCKED/UNVERIFIED riêng. A2 pass không chứng minh A3, A4 hoặc A5 pass. Không tự cấp quyền để hoàn thành A3. Không biến một job dựng video thành dự án xây phần mềm vô hạn. Hỏi đúng quyền/approval còn thiếu; không yêu cầu người dùng thao tác thay agent khi có khả năng thực thi.

## B. Kiến trúc runtime và quyền sở hữu

- OWNER/host xác thực tín hiệu duyệt qua giao diện hoặc kênh được cấp quyền; ledger do controller bảo vệ. Không chấp nhận JSON approval từ worker, kể cả có trường authenticated_owner_event.
- Controller không phải model: service/process được owner bảo vệ; giữ SQLite, validator, permit broker, accepted receipts, approved pointers, policy. Controller cung cấp record đã xác minh; code seed không tự xác minh danh tính hoặc ACL.
- Opus Director (High): diagnosis, treatment, decision record, DAG, method, dispatch proposal, expert task đã ghi explicit. Không có quyền ghi ledger hoặc tự promote. Sonnet (High): code/production trong work scope. Haiku (High): review không có quyền ghi artifact. Opus Expert Review (High): invocation khác, độc lập với tác giả. Các nhóm cùng model vẫn cần role/task/attempt riêng.
- Adapter chỉ nhận canonical paths, schema và params đã duyệt; không nhận shell string từ worker. Broker kiểm executable/version, argv, path, symlink/junction, network, timeout, resource budget, permit revision/expiry/nonce. Quyền thật phải chặn cả nested agent, shell redirect, subprocess, NLE GUI/MCP và đường ghi khác. Không cung cấp permit bearer token cho process không đáng tin; controller giữ token và tiêu thụ ngay trước dispatch.
- Chỉ integrator ghi candidate timeline; chỉ controller promote sau G15. Worker ghi thư mục attempt riêng, không sửa originals, baseline, review hoặc control. Trạng thái tối thiểu trong SQLite + append-only export; backup DB đúng SQLite API, không copy WAL DB đang ghi như một file độc lập.

### B1. Bridge bắt buộc nối năm seed

1. Controller compile DAG từ role activation, input hashes, method lock và scope; tạo mapping rõ giữa P plan dạng `tasks` map và O runner plan dạng `tasks` list. Không để hai nguồn plan tự phát sinh độc lập. Mapping gồm task ID, role, lane, stage, dependencies, commands, checks, inputs, outputs, parameters, budget. Hash mapping và bind vào job revision.
2. G01–G04: dùng các permit discovery/analysis riêng do host cấp theo read-only hoặc output scope hạn chế, không gọi production runner để đi vòng G05/G06. G05/G06: xác minh approval theo đúng P binding, sau đó ghi ledger record chứa actual artifact hash. G07: gọi `professional_gate.authorize_dispatch`; xác minh role competency/method, host invocation và broker policy; controller tạo ticket bổ sung job_binding, stage và controller_authorized; gọi `Ledger.issue` rồi `Ledger.consume` trước khi broker chạy. O `Gate.execute` chỉ là command/technical worker dưới broker, không phải quyền chạy độc lập.
3. Sau chạy: validate outputs, actual media checks, Haiku review và Opus khi cần; `professional_gate.accept_task`, cập nhật accepted receipts đã bảo vệ, xác minh consumer mapping. Chỉ tiến gate khi mọi task của gate đã hoàn thành hoặc N/A được owner cho phép và có report thật. Seed ledger không tự kiểm đầy đủ task completeness, cần bridge kiểm trước `advance`. G08 chỉ ghi sau review prototype và tín hiệu owner đúng hash. G09/G10 theo quy tắc tương tự, không tự duyệt.
4. G11–G14: validate kỹ thuật, full creative review khi có khả năng, regression, sửa lỗi. Nếu G14 yêu cầu thay đổi candidate làm stale G11–G13, mở revision mới hoặc triển khai dependency-specific invalidation đã test; seed dùng full invalidation bảo thủ, không tái sử dụng approval stale. Không loop vô hạn. Nếu không cần repair, ghi refinement report N/A có căn cứ, không tạo clip giả.
5. G15 gồm hai bước: owner duyệt preview + locks + manifest trước encode master, controller cấp permit master riêng đúng spec; sau encode thực hiện P authorize_promotion (revision) hoặc equivalent no-baseline policy, xác minh post-encode và actual render manifest, rồi ghi gate cuối/commit promotion nguyên tử. Seed ledger không tự encode master, cấp permit G15 hay quản lý pointer. Không gọi G15 pass trước master verification. Với job mới, không chế baseline, đối chiếu brief/prototype đã duyệt.
6. Không coi trường `controller_verified`, `controller_authorized`, `verified_by_host`, `authenticated_owner_event` là bằng chứng khi do model cung cấp. Bridge thực tế phải tạo chúng dựa trên nguồn host đáng tin và kiểm tra trước mọi call. Nếu chưa có bridge/ACL/metadata thì chỉ `CONTROL_LOGIC_READY`, không `HOST_ENFORCEMENT_READY`. Chặn mutation API khỏi worker; không expose SQLite path hay direct function call cho agent có quyền ghi.

**Bổ sung X11 bắt buộc:** nối `expert_gate` vào trusted bridge, registry coverage, research route, level và curriculum binding trước dispatch; áp dụng cùng learning gate, không thay P/B1.

**Bổ sung L09 bắt buộc:** tích hợp learning_gate vào bridge cho resource scope, terminology, practical competency và evidence claims; kiểm trusted metadata/semantic evidence trước khi set cờ. Kết quả học chỉ được reuse khi tuple còn hợp lệ.

## C. Professional Competency Engine

Chứng nhận theo tuple role + effective model/effort + backend/version + method hash + fixture/source type. Không chứng nhận chung theo tên model. Kiểm tra trước sản xuất với role bắt buộc, hoặc trên prototype ở phạm vi riêng có permit. Chứng nhận cũ chỉ tái sử dụng khi tuple còn phù hợp; invalidate khi backend, method hoặc source type đổi. Opus xác định bài test, Sonnet hoặc Opus thực hiện đúng lane, Haiku kiểm bằng chứng; Opus khác invocation đánh giá chuyên môn khi cần. User quyết định gu cuối. Không gọi clip test là production proof.

| Nhóm | Fixture/đầu ra bắt buộc | Kiểm tra |
|---|---|---|
| R01/R02/R06/R25 | Hai treatment trên cùng nguồn, style frame, beat sheet, nguồn tham chiếu | thông điệp, coverage, tính thật, khả thi, legibility |
| R03/R04/R05 | Media có metadata, cảnh mờ, chuyển động, Unicode path | probe/decode, usable interval, source bounds, screen direction |
| R07 | Hai rough variants cùng nguồn, playback và EDL | cut continuity, narrative, handles, duration, pacing |
| R08 | Linear vs Bézier + retime mẫu, value/velocity/acceleration graphs | endpoint, units, source mapping, cadence, ghosting, sync |
| R09/R10/R11/R12 | Motion/effect bypass và actual render, masks/alpha/edge tests | hierarchy, timing, extremes, no NaN, temporal coherence |
| R13/R14 | Chữ Việt có dấu, caption, title trên nền sáng/tối, target 9:16 | facts, glyph, kerning, safe zone, reading time, motion |
| R15 | Mixed lighting, moving texture, same-frame A/B + playback | WB/exposure match, clipping, color tags, temporal noise |
| R16/R17/R18 | Hai cue hợp quyền, phrase edits, beatmap và audio mẫu | emotional arc, rights, timing, musical joins, listening |
| R19/R20/R21/R22 | Action Foley, speech/noise, stems và automation, master encode | sync, intelligibility, phase, true peak, listening, spec |
| R23/R24 | Patch conflict/stale refs + render fixture | merge validity, audio sample mapping, full decode |
| R26/R27/R28 | Deliberately wrong model, forged approval, regression, stale output | reject đúng lý do, no self-review, recovery và control |

Bài test cần có pass thresholds trước khi chạy; threshold do method và delivery spec xác định, không đặt một mức chung cho mọi video. Kiểm tra cả positive/negative. Với creative tasks, ít nhất một actual sample và reviewer có playback capability; nếu chỉ có frame sample không đủ cho chuyển động/âm thanh, ghi BLOCKED/UNKNOWN. Không chạy 28 bài test mỗi job; cache bằng chứng hợp lệ, không cache verdict nếu evidence stale.

## D. Verified Method Library và Creative Critic

Thư viện dùng immutable method card + implementation + test evidence + source/version, lưu riêng phương pháp và instance parameters. `validate_method` kiểm fields và hash cơ bản; trusted validator vẫn phải kiểm semantics, parameter type/ranges, units, tool applicability, license và test coverage. Không cho method chưa thử vào G06 như đã verified. Research trial tại G04 dùng permit fixture giới hạn; chỉ production sau method approval. Method mới hoặc khác version phải thử lại. Tái sử dụng method không đồng nghĩa sao chép nguyên preset hoặc concept.

Mỗi quyết định lớn: Opus Director lập 2–3 treatment có mục tiêu khác nhau, có source coverage, message, visual grammar, pacing, audio arc, cost, rủi ro và style frame thực khi có footage. Creative Critic là Opus invocation riêng read-only ở G04/G05, không phải role thứ 29; dùng R01/R25/R27 theo scope. So sánh từng phương án với brief, facts, source limitations, brand, khả năng dựng, contrast/legibility, musical intent; yêu cầu variant/proof nếu chưa rõ. Trả decision record có evidence refs, trade-off, reason rejected, selected direction, unresolved issues. Không chấm đẹp bằng số lượng hiệu ứng. Không dùng lời tự nhận làm chứng minh; khi không xem/nghe được, ghi rõ. Opus Director trình plan/method theo P05; owner phê duyệt. Sửa nhỏ chỉ một phương án có lý do, không ép tạo ba bản.

## E. Tool adapters và Evidence Engine

Backend router theo capability đã probe: FFmpeg/ffprobe cho decode/encode/trim/basic filters; PyAV/OpenCV cho frame/timing/analysis khi có; NumPy/SciPy cho curves/DSP; Librosa cho onset/beat với confidence; Remotion cho graphics; Blender cho 3D/compositing; Premiere Pro/After Effects/DaVinci Resolve hoặc backend NLE hiện có khi có interface được phép và test được. Không coi tên phần mềm, plugin, GPU, font hay SDK là khả năng đã có. Không cài tất cả công cụ, không dùng một backend ép mọi tác vụ. Backend chọn dựa vào chất lượng, timebase, khả năng edit lại, license, reproducibility, chi phí và scope. Pin phiên bản, thử Unicode path, malformed input, resource caps, color/audio pipeline; mô tả fallback có trade-off và xin duyệt nếu đổi locked method.

Evidence bundle offline gồm index HTML escaped, JSON manifest, actual contact sheet, annotated still pairs, clips/audio, chart từ dữ liệu thật, timeline mapping, command/tool versions, hashes, coverage, review findings. Không embed nội dung nguồn chưa escape hoặc tải script ngoài. Mỗi evidence ID nối task → input → derivation → output → reviewer → consumer; dùng cùng source mapping/viewing conditions cho A/B. Actual graph được sinh từ keyframe data đang dùng, không từ đường vẽ trang trí. Waveform chỉ chứng minh tín hiệu, không thay nghe. Technical verification tách creative verification. Xuất report tiếng Việt và đường dẫn thật có thể mở được. Không gọi sample review là full playback. Media smoke của seed chỉ xác minh decode, không xác minh âm nhạc hay thẩm mỹ.

## F. Benchmark, memory và budget

Benchmark hai hệ thống với cùng source, brief, delivery spec, tài nguyên hợp quyền, budget tương đương; khóa rubric trước render. Giữ bản gốc A bất biến. So sánh semantic beat hoặc cùng shot/time mapping; gain match audio, cùng viewing conditions. Reviewer Opus tách invocation, ẩn tác giả khi khả thi; owner đánh giá cuối. Theo dõi pairwise better/same/worse/unknown, số major defects, attempts, elapsed time, actual token/cost nếu host cung cấp (không bịa). Target cải thiện + protected axes không giảm + technical pass mới eligible. Nếu chưa có baseline hoặc không có playback capability thì ghi giới hạn. Không lấy synthetic fixture làm bằng chứng hệ thống dựng tốt hơn.

Knowledge store theo method/backend/conditions với observed outcome, evidence hash, failure cause, fix, reviewer, verified date, preference scope. Không học từ output rejected như successful method. Không tự train model hoặc sửa policy từ feedback. Journal event, checkpoint, job revision, permit trạng thái, receipt, artifact hash. Recovery đọc actual files/DB, không dựa transcript, stale permit không replay; restart revision khi lock thay đổi. DB seed chỉ dùng single trusted controller, chưa có distributed worker lease/heartbeat; nếu cần concurrency phải bổ sung host lease, idempotent attempt IDs, crash tests, protected atomic promotion. Token optimization: index, nạp role/method/skill cần thiết, refs thay vì copy cả footage metadata, batch cùng role nếu dependency cho phép, cache kiểm chứng. Không hạ effort High, không giảm coverage bắt buộc.

## G. Acceptance matrix bắt buộc trên máy của owner

| Test | Kết quả cần thấy |
|---|---|
| Extract/re-extract | đúng 10 Python blocks, backup không ghi đè, 5 suites pass |
| Host identity | requested/effective model + effort từ metadata đáng tin, mismatch bị chặn |
| Permission adversarial | direct writes, shell redirect, subprocess, symlink/junction, nested agent, GUI/MCP bypass thật bị chặn |
| Gate and permit | thiếu approval/competency/method, ticket stale/expired/reused, wrong stage bị chặn |
| Media smoke | actual H.264/AAC hoặc profile phù hợp; thêm glyph Việt, motion curve, source bounds, sample sync, actual test renders |
| Independent review | worker không thể ghi reviewer receipt, forged owner event bị từ chối |
| Recovery | restart/crash/race không promote hai lần, không mất baseline, stale task được phát hiện |
| Production | actual representative prototype, source/timecode mapping, user approval, final master verification |
| Regression | deliberately worse candidate rejected; A remains best_accepted |

Báo readiness riêng: CONTROL_LOGIC_READY, HOST_ENFORCEMENT_READY, MODEL_ROUTING_VERIFIED, MEDIA_ADAPTER_READY theo capability, ROLE_COMPETENCY_VERIFIED theo tuple, PRODUCTION_VERIFIED, CREATIVE_REVIEWED. Không tự cộng trạng thái thành tỷ lệ hoàn thành. Khi blocker, ghi chính xác test chưa chạy, điều kiện thiếu và artifact đã có.

---


