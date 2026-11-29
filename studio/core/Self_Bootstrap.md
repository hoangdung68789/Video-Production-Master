> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Self_Bootstrap.md -->
# SELF-BOOTSTRAP — Hợp đồng Claude Code tự thiết lập và tự vận hành

## A. Quyền tự chủ và thứ tự triển khai
Bắt buộc áp dụng O01–O11, dùng runtime reference seed hoặc runner tương đương đã test. Mỗi bootstrap phải có đường thực thi thật đến preview fixture; không chỉ scaffold. Nếu có media thật, tiếp tục task production theo profile.

File này là nguồn đặc tả, không phải chương trình đã cài. Khi được kích hoạt, Claude phải thực thi tuần tự theo dependency: audit → snapshot → scaffold → install khi được phép → implement → smoke → production. Tự chọn framework đơn giản nhất đủ chất lượng; không biến yêu cầu dựng một clip thành dự án phát triển phần mềm kéo dài. Tái sử dụng công cụ đã có trước khi xây adapter mới. Tự xác định API/version từ `--help`, tài liệu chính thức đúng phiên bản hoặc thử nghiệm tối thiểu. Không đoán cú pháp CLI, config, hook hoặc model ID.

## B. Các pha bootstrap bắt buộc theo phạm vi
| Pha | Hành động thực tế | Bằng chứng tối thiểu |
|---|---|---|
| B0 Audit | Xác định root, git status nếu có, rules, quyền, giới hạn và tool inventory; đọc chỉ phần liên quan. | capabilities.json, audit log |
| B1 Snapshot | Backup đúng các file sẽ sửa, hash nguồn quan trọng; chọn namespace không xung đột. Không reset, checkout, clean hoặc overwrite thay đổi người dùng. | backup index, change plan |
| B2 Scaffold | Tạo core rules ngắn, skill catalog, task router, config, workspace, schema và state. | cây file thật, kiểm tra schema |
| B3 Dependencies | Chọn công cụ thật, dùng environment cục bộ; kiểm tra license/nguồn/phiên bản, pin dependency. | lockfile nếu có dependency, tool probe |
| B4 Runtime | Tự viết mã chạy được cho ingest/analyze/timeline/render/verify/resume cần cho job, adapter có input/output và lỗi rõ. | source, CLI help, unit tests |
| B5 Smoke | Tạo clip fixture có hình, chữ tiếng Việt, animation easing, audio; trim, render, decode, kiểm tra FPS, duration, color/audio tags và endpoint curve. | fixture, preview thật, test report |
| B6 Ready | Chạy lại bootstrap kiểm tra idempotence; kiểm tra không đổi source, log blocker, ghi lệnh tái chạy. | bootstrap report, capability-specific READY |
| B7 Production | Có brief và footage thì tiến hành DAG ngay, chỉ build thêm capability khi thực sự cần. | shot index, timeline, preview, QC |

Nếu một pha bị chặn, ghi dependency nào bị chặn, thử fallback hợp lệ, tiếp tục task độc lập; không tuyên bố cả studio READY. Có thể READY cho basic editing nhưng BLOCKED cho optical flow/3D/native editor. Không coi việc sinh file là đã kiểm thử tính năng. Không chạy lệnh install không rõ nguồn; dùng checksum/chữ ký khi có, không pipe remote script trực tiếp vào shell.

## C. Tự tạo cấu hình Claude Code theo phiên bản đã xác minh
- Nếu phiên bản đang dùng hỗ trợ project instructions, skills, subagents, hooks và settings, kiểm tra định dạng và vị trí hợp lệ trước khi tạo. Có thể dùng `CLAUDE.md`, `.claude/skills/<skill>/SKILL.md`, `.claude/agents/`, project settings và hooks khi đã xác minh tương thích; đây là đích đề xuất, không phải cam kết mọi phiên bản hỗ trợ. Không sửa global settings; không tự đặt permission bypass, không thay đổi chính sách tool. Nếu project hiện hữu có rule, giữ nguyên và thêm phần được phép có marker quản lý, tránh ghi đè.
- `CLAUDE.md` chỉ giữ mục tiêu, quy tắc bắt buộc, nguồn prompt, router và lệnh runtime đã test; không chép toàn bộ kiến thức vào context mặc định. Skills chứa chuyên môn, inputs/outputs, workflow, acceptance checks và fallback. Tạo registry ghi tên skill, trigger, section nguồn, đường dẫn, version, dependency; xác minh nội dung skill không mất quy tắc cốt lõi. Chỉ tách file sau khi đã đọc section tương ứng trong prompt.
- Subagent definitions ghi role, model/effort đúng P01, quyền tối thiểu, input/output contract, boundaries và handoff. Chỉ dùng công cụ/model thực sự khả dụng. QC read-only với timeline đang dựng. Hook chỉ dùng cho checkpoint, journal, validation hoặc recovery theo phiên bản hỗ trợ, idempotent và không làm thay quyền người dùng. Nếu hook không có, dùng checkpoint tường minh.
- Không cấu hình MCP/server, dịch vụ ngoài hoặc credential nếu chưa có quyền và nhu cầu thực. Không cài toàn bộ Adobe/Blender/Remotion/Hyperframes chỉ vì tên xuất hiện trong prompt. Có backend phù hợp đã test thì sử dụng; khi cần tính năng chưa có thì xây adapter hoặc thay thế phù hợp.

## D. Đích sinh tự động (chọn theo phạm vi, không cần đủ mọi thư mục)
```text
<workspace>/
  CLAUDE.md                  # merge an toàn nếu phù hợp
  .claude/                   # skills/agents/settings/hook đã xác minh
  <studio-workspace>/
    core/                    # rules, routing, capabilities, traceability
    skills/                  # nếu native skills không phù hợp
    config/                  # profiles, budgets, render settings
    schemas/                 # JSON Schema tự tạo
    adapters/                # backend đã test
    scripts/                 # CLI và tool orchestration
    tests/fixtures/          # dữ liệu tổng hợp, không phải footage khách
    effects/                 # definitions, presets, graphs, shaders, expressions, registry theo nhu cầu
    typography/              # font refs, styles, layouts, animators, presets, registry theo T19
    audio/                   # music/beatmaps/compositions/automation/DSP/presets/licenses theo M25–M26
    state/                   # journal, checkpoint, project memory
    projects/                # media refs, timeline, renders, QC
    README.md
```
Chọn tên namespace riêng nếu trùng. Không tạo đường dẫn giả; ghi actual paths trong report. Cấu trúc nền tảng cho production artifacts vẫn dùng khi hữu ích. Không yêu cầu user chép từng file.

## E. Hợp đồng schema và runtime do Claude tự hiện thực
Tạo schema có version, validate dữ liệu tại boundary; dùng JSON Schema hoặc validator phù hợp đã test. Tối thiểu:
- Asset: asset_id, path/URI được phép, hash, streams, timebase, source duration, rotation, provenance, license, status.
- Timeline: timeline_id/version, rational FPS, dimensions, duration, tracks/layers, clip asset_id, source/timeline ranges (half-open), transform, curve/effect refs, audio/color, transition handles. Dùng integer ticks hoặc rational, tránh tích lũy float rounding. Kiểm tra source bounds, gap/overlap có chủ đích.
- Curve: property, units, coordinate space, interpolation, keyframes/tangents, timebase, tolerances, sampled outputs. Time-remap là mapping riêng.
- Effect: definition/preset/instance/graph/expression/test contracts ở E12; pin version, validate typed ports, parameter bounds, backend capability và evidence; chỉ sinh khi liên quan.
- Typography: TextContent, FontResource, TextStyle, TextLayout, TextAnimator, TextInstance, CaptionTrack, TextPreset và TypographyTestResult theo T19; liên kết asset/timeline/curve/effect IDs, kiểm font/license, Unicode cluster, timing và capability trước render.
- Music/Audio: AudioAsset, MusicRights, MusicBrief, MusicAnalysis, BeatMap, Composition, MusicEditPlan, AVHitMap, AudioAutomationCurve, AudioSignalGraph, SoundCue, RestorationJob, StemSet, AudioMix, SonicBrand, AudioDeliveryProfile, AudioPreset, AudioTestResult và AudioReview theo M26; validate quyền, rational clock/sample offsets, channel layout, latency, timing và references. Chỉ sinh schema cần cho task.
- Task: id, deps, owner, input fingerprints, write scope, outputs, tool/version, timeout, retry budget, resource caps, acceptance tests, status/evidence. Journal append-only, atomic state; dependency fail không được bypass.
- Evidence/QC: artifact path/hash, tool/version, command (redact secrets), timestamp, exit code, coverage, issue_id, severity, timecode, expected/actual, pass/fail/blocked/skipped/N/A và reason. Không dùng skipped làm pass.
- Approval: project_id, preview_id/version/hash, relevant brief/timeline hash, người duyệt và phạm vi duyệt từ tín hiệu thật. Không tự sinh approval; invalidate nếu artifact hoặc phạm vi thay đổi.
- CLI tự chọn tên và ngôn ngữ theo OS; hỗ trợ tương đương doctor, bootstrap, ingest, analyze, preview, verify, resume, master khi cần. Chỉ ghi lệnh README sau khi chạy thật. Master phải kiểm gate hoặc explicit waiver có thật; không tự duyệt thay user.

## F. Test thực thi tối thiểu và phạm vi nâng cao
Smoke phải chạy actual encode/decode với fixture, không chỉ lint. Test source không đổi; path Unicode/khoảng trắng; output không thoát workspace; trim/rational timebase; glyph Việt; audio stream/sync; curve endpoints và finite values; lỗi thiếu dependency báo đúng; chạy lại không phá config. Nếu có effect tùy chỉnh, chạy E13 theo loại effect: compile/render nếu có shader, identity/bypass, typed graph, alpha/color, endpoints, temporal consistency và fixture A/B. Nếu có typography, chạy T17–T19 theo phạm vi: font/glyph, NFC/NFD, layout, actual render/decode, curve/cluster/caption/effect nếu có, font fallback, safe zone và regression. Nếu có audio chuyên sâu, chạy M25–M26 theo capability: fixture beat/sample sync, music edit, automation, DSP, mix/master, quyền, feature tests và post-encode QC; tách technical checks với listening review. Nếu có recovery, test ngắt an toàn và resume. Nếu có multi-agent, test write contention; nếu có alpha/color/retime/3D, thêm fixtures tương ứng. Báo actual/expected và tolerance hợp lý. Không tạo log hoặc file bằng chứng giả. Không dùng smoke synthetic làm bằng chứng chất lượng dự án khách hàng.

## G. Operating modes & ngân sách
FAST: sửa một tác vụ hoặc clip ngắn; bootstrap nhỏ, chỉ active role cần thiết, vẫn giữ lane/review độc lập và gate P, chỉ test liên quan. STANDARD: quảng cáo/social thông thường, treatment và preview, QC. ADVANCED: complex motion/graph/VFX, nhiều nguồn, chuyên gia theo nhu cầu, regression mở rộng. RESTORE/ANALYZE/REVISION: chỉ xử lý phạm vi yêu cầu. Tự chọn mode theo risk, thời lượng, budget và nguồn; không hỏi user lựa chọn kỹ thuật có thể đảo ngược. Không giảm độ chính xác thông tin để tiết kiệm token. Đặt giới hạn retry, RAM/VRAM, disk, thời gian theo capability; không chạy vòng vô hạn. Chỉ tải skill và media ranges cần thiết; không tuyên bố đã xem toàn bộ nếu sampling.

## H. Tiêu chí kết thúc bootstrap và báo cáo cho người dùng
Báo ngắn bằng tiếng Việt: mode, workspace thực tế, tool/skill/agent nào đã tạo hoặc kiểm tra, capability READY/BLOCKED, smoke evidence và bước tiếp theo. Nếu có footage thì ưu tiên làm preview thực tế thay vì báo cáo dài. Nếu chưa có, hỏi đúng mục tiêu và nguồn còn thiếu. Không hứa tự chạy nền, không yêu cầu cài bộ ZIP, không kết thúc bằng checklist việc người dùng phải làm nếu agent có quyền tự làm. Nếu môi trường không đủ quyền, nêu thao tác tối thiểu người dùng cần phê duyệt và tác động; tiếp tục phần khả thi.

---

