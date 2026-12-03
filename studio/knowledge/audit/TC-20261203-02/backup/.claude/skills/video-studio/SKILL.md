---
name: video-studio
description: Bộ điều phối việc video của Video Production Master theo bộ canonical studio/os (VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM). Dùng khi Dũng giao việc dựng/sửa/phân tích video, hiệu ứng, chữ, caption, nhạc, âm thanh, QC trong thư mục này, hoặc gõ "kích hoạt studio", "studio OS". Phân loại yêu cầu theo mục 2, nạp module theo nhiệm vụ, chọn profile, nạp đúng skill con Tri thức, đi theo luồng trạng thái mục 7 và workflow mục 16.
---

# Studio — Router

Hiến pháp: bộ canonical module ở `studio/os/` (nạp `01_CORE.md` qua `CLAUDE.md`; bản đồ mục → module `studio/os/00_INDEX.md`). Router này là chỉ đường, không thêm luật; nếu khác bộ canonical thì canonical thắng (MIG-20261129-02, Dũng duyệt 29/11/2026). Tên skill `studio-*` giữ như cũ; nội dung các skill này là **Tri thức tham khảo**, không có quyền ra lệnh.

Thứ tự ưu tiên (mục 4): quy định host → bộ canonical `studio/os/` → yêu cầu và quyết định OWNER đúng phạm vi (Preference trong `studio/state/ledger/studio.db`, xem `notebook.py prefs`) → tri thức/sở thích tham khảo (BƯỚC 0, skill `studio-*`, `music-audio-*`, `typography-*`, `effect-design-engineering`, `studio/AGENTS/`, `studio/WORKFLOWS/`).

**LƯU TRỮ, không nạp, không làm chỉ thị:** `studio/MASTER.md`, `studio/core/*` của ELITE (Professional_Control, Studio_Operating_System, Runtime_Implementation, Operating_Rules, Execution_Contract, Continuity, Skill_Router, Self_Bootstrap, Decision_Engine, Elite_Module_Integration), `studio/RUNTIME/*.md`, nguồn ELITE trong `studio/core/source/`. Mã P/L/X/O của ELITE không còn là luật.

## BƯỚC 0 — Kiến thức đã học (bắt buộc mỗi lần gọi router; Dũng chốt 28/11/2026)
1. **Nạp trước mọi việc dựng/sửa/lập kế hoạch video:** skill `hoang-dung-bds-video-doc` (nguồn gốc: `shared-skills/hoang-dung-bds-video-doc/`, học từ 8 video Pinterest 28/11/2026). Đọc `HO_SO_KIEN_THUC.md` trước (mã bài học K → vai → mã kiểm), rồi đủ `SKILL.md` và `references/`. Khung xương, nhịp, vị trí chữ, chuyển cảnh, phân vai §6 lấy từ skill này. Skill học sau này (đặt trong `shared-skills/`) cũng nạp ở bước này.
2. **Khi skill con (C/E/T/M) mâu thuẫn với kiến thức đã học về bố cục, nhịp, chữ hoặc chuyển cảnh:** theo kiến thức đã học. Luật quyền/an toàn/duyệt ở trên vẫn đứng đầu.
3. **Cấm dùng, kể cả để tham khảo hay "giữ cho giống":**
   - Dự án cũ `C:\Users\Admin\HDRE AI\Videos\122.1C-Mieu-Go-Xoai\` (script, render, tham số, kịch bản).
   - `media/KICH_BAN_ban4_goc.md`, `media/TIEN_DO_21-11_goc.md` trong job 122.1C-elite.
   - Quyết định của revision 1 job 122.1C-elite: chẩn đoán G03, nghiên cứu G04, kế hoạch G05 (vị trí hook cũ, caption từng từ, lưới phách 143,55, nối loop nhạc, luật "không miếu / không vàng / mỗi clip 1 đoạn").
   - Skill `dung-video` (bản 21/11, `workflow/`, `loi-da-gap.md`, `mau-du-an/`) và các agent `dung-*`. Chỉ dùng khi Dũng tự gõ `/dung-video`.
4. **Được dùng lại:** số đo thô của footage (ffprobe, sha256, thời lượng, ebur128, phách đo lại). Đây là dữ kiện, không phải tư duy dựng. Mọi kết luận sáng tạo phải lập lại từ kiến thức đã học.
5. **Báo cáo kế hoạch:** ghi rõ mỗi quyết định lấy từ mục nào của `hoang-dung-bds-video-doc` (vd "§2 nhịp B-roll 1–2,5 s"). Quyết định không truy được về skill thì ghi "chưa có căn cứ đã học" và hỏi Dũng, không tự đoán.

## Nạp theo nhiệm vụ (mục 0, 7, 17.5; không đọc cả kho)
- Khi job dùng ba mẫu Pinterest Dũng chọn cho hook, motion chữ hoặc phụ đề, bộ điều phối nạp [pinterest-video-type](../../../shared-skills/pinterest-video-type/SKILL.md). Chọn template theo câu, truyền font, màu, timecode và kiểm kết quả trên footage thật. Bộ điều phối tiếp tục quản lý timeline, âm thanh và duyệt preview theo profile của job.
- **Luôn:** `01_CORE.md` (đã nạp qua CLAUDE.md) + brief hiện tại + state thật: `notebook.py state`, Preference đã chèn đầu phiên, `studio/state/smoke_report.json`.
- **Theo loại nhiệm vụ:** bảng mục 3 của `studio/os/00_INDEX.md` (NEW_PRODUCTION: D03 mục 16 + D04 mục 21–22; TARGETED_REVISION: 01_CORE mục 3 + D03 16.3/WF02 + D05 24.10; AUTHORIZED_PROTOTYPE: D03 16.1; KNOWLEDGE/CONTEXT_MAINTENANCE: D01). Chuyên môn: D02 tài nguyên/typography/compositing (14–15), D05 timeline (24), D06 hậu kỳ/delivery (25), D07 lời nói/nhịp cắt (26). Kiểm thử/nghiệm thu: `03_ACCEPTANCE.md`.
- **Vai trò (khi dispatch, mục 6.1):** chỉ kích hoạt role job cần; thẻ R01–R29 ở `studio/AGENTS/Professional_Roles.md` (R29 Font Designer chỉ khi có nhu cầu font), curriculum `studio/AGENTS/Elite_Role_Curricula.md`, tài nguyên/thuật ngữ `studio/AGENTS/Role_Resource_And_Terminology_Matrix.md`, phối hợp `studio/AGENTS/Team.md` + `Coordination.md` (Tri thức).
- **Runtime đã có (mục 10: ngoài sổ phiên, các phần còn lại `DESIGN_DEFINED`):** `studio/runtime/orchestrator.py` (`plan.json` → `status|run <task>`, receipt `state/receipts/`); ledger/permit `studio_runtime.py`; bridge `studio/runtime/bridge.py` (model/effort từ transcript host, duyệt `DUYỆT <gate> <mã>` do Dũng gõ); hook `host_guard.py`; sổ phiên và khôi phục `studio/runtime/notebook.py` (mục 17.6–17.7); hồ sơ vai, competency, gap, knowledge graph `studio/runtime/knowledge.py` (mục 5.5–5.6, 13.4; `role Rxx` lấy gói ngữ cảnh khi dispatch, coverage ở `studio/knowledge/pha2/COVERAGE.md`; mọi level đang `UNASSESSED`). Unit test PASS ≠ đã dựng video, ≠ host enforcement.
- **Pipeline tham khảo:** `studio/WORKFLOWS/Production.md`, `Professional_Execution_Example.md` (Tri thức; workflow ràng buộc là WF01–WF23 trong bộ canonical).

## Profile → skill (theo Skill_Router; bảng không đổi so với V5.4, router nay là đầu vào profile compiler O06)
`MAP` = `music-audio-production` (tự mở nhóm con theo việc: `music-audio-design`, `music-audio-edit-sync`, `music-audio-sound-dialogue`, `music-audio-mix-master`).

| Profile | Bắt buộc | Điều kiện |
|---|---|---|
| SHORT_AD / cafe / product | studio-creative-direction, studio-video-understanding, studio-video-editing, studio-creative-aesthetic, studio-advertising, studio-music | studio-graph-editor, studio-motion-design, studio-restoration-color, studio-vfx-compositing, studio-procedural-3d, effect-design-engineering, typography-text-design, MAP |
| REAL_ESTATE | studio-creative-direction, studio-video-understanding, studio-video-editing, studio-advertising, studio-audio-speech | studio-graph-editor, studio-restoration-color, studio-music, effect-design-engineering, typography-text-design, MAP |
| TALKING_HEAD | studio-video-understanding, studio-video-editing, studio-audio-speech | studio-motion-design, studio-restoration-color, MAP |
| MOTION_GRAPHICS | studio-motion-design, studio-graph-editor, studio-procedural-3d, studio-creative-aesthetic | studio-vfx-compositing, studio-music, effect-design-engineering, typography-text-design, MAP |
| REFERENCE_MATCH | studio-reference-analysis, studio-video-understanding, studio-video-editing | studio-graph-editor, studio-music, studio-restoration-color, effect-design-engineering, MAP |
| EFFECT_DESIGN / PRESET / SHADER | effect-design-engineering | studio-graph-editor, studio-motion-design, studio-reference-analysis, studio-procedural-3d, studio-vfx-compositing, studio-music, MAP |
| TYPOGRAPHY / TEXT / TITLE / CAPTION | typography-text-design, typography-video-curriculum (R13/R14), studio-quality-control | studio-graph-editor, studio-motion-design, effect-design-engineering, studio-audio-speech, studio-music, studio-reference-analysis, studio-procedural-3d, studio-vfx-compositing, MAP |
| RESTORE_ONLY | studio-restoration-color, studio-video-understanding | studio-audio-speech, MAP |
| MUSIC_DESIGN / COMPOSITION / SONIC_BRAND | MAP (→ music-audio-design), studio-music | studio-creative-direction, studio-asset-performance, studio-reference-analysis, studio-graph-editor |
| MUSIC_EDIT / BEAT_SYNC / SPEED_RAMP | MAP (→ music-audio-edit-sync), studio-music | studio-graph-editor, studio-video-editing, studio-motion-design, typography-text-design, effect-design-engineering |
| SOUND_DESIGN / FOLEY / DIALOGUE / AUDIO_RESTORE | MAP (→ music-audio-sound-dialogue), studio-audio-speech | studio-video-understanding, studio-reference-analysis, studio-asset-performance |
| AUDIO_DSP / AUTOMATION / MIX / MASTER / STEMS / AUDIO_QC | MAP (→ music-audio-mix-master), studio-quality-control | studio-audio-speech, studio-music, studio-graph-editor, studio-asset-performance |
| REVISION / EXPORT | studio-review-feedback, studio-video-editing | chỉ skill bị ảnh hưởng (MAP khi audio đổi) |

`studio-asset-performance` nạp khi cần proxy, quản lý media/plugin, hoặc thiếu RAM/VRAM. Trim/chỉnh volume cơ bản chỉ cần `studio-music`/`studio-audio-speech`, không mở MAP.

Khi cần tìm asset có sẵn trong kho `Tài nguyên edit`, mở `studio/assets/README.md` để lọc theo nhóm và tên, lấy đường dẫn thật và kiểm tra quyền theo mục đích của job.

## Gate
Gate G01–G15 và ledger job hiện có được **ánh xạ** vào luồng trạng thái mục 7 và nhánh mẫu thử mục 16.1 (mục 7: "map vào gate/ledger hiện có, không tạo gate trùng"). Đây là ghi chú định tuyến, không phải gate mới:

| Gate cũ | Trạng thái canonical |
|---|---|
| G01 Discovery → G04 Research | `DISCOVERY_READ_ONLY` (thiếu thông tin → `WAITING_FOR_CLARIFICATION`) |
| **G05 Plan Lock** (khung mẫu sau dựng) | `WAITING_FOR_PROTOTYPE_APPROVAL` → `PROTOTYPE_AUTHORIZED` (creative approval mục 16.1) |
| **G06 Method Lock** | envelope phương pháp của permit mẫu thử / Task Contract |
| G07 Proof of Concept | `PROTOTYPE_STAGING` → `PROTOTYPE_VERIFYING` |
| **G08 Prototype Approval** | `WAITING_FOR_APPROVAL` → `AUTHORIZED` (permit production) |
| G09 Production, G10 Integration | `EXECUTING_STAGING` |
| G11–G14 Inspection, Regression, Refinement | `VERIFYING` (regression chặn bản kém baseline, mục 6) |
| **G15 Final Acceptance** | `READY_FOR_OWNER_REVIEW` → `OWNER_ACCEPTED` |

Nhánh `BLOCKED`, `SCOPE_VIOLATION`, `REJECTED`, `CANCELLED`, `STALE`. Bốn lần Dũng duyệt (in đậm) giữ nguyên; permit mẫu thử không thành permit production. Trước việc đầu tiên vẫn chạy smoke (`python studio/scripts/studio.py smoke`). Gate không liên quan ghi N/A + lý do. Không tự duyệt thay Dũng, không tự xuất bản.

**Quyền sử dụng (Dũng chốt 28/11/2026):** footage, nhạc, giọng và tài nguyên Dũng đưa vào job = Dũng đã xác nhận quyền (OWNER_ATTESTED). **Không bao giờ hỏi lại** về bản quyền hay quyền sử dụng; ghi `OWNER_ATTESTED (Dũng chốt 28/11)` vào rights và không chặn master vì lý do này. Chỉ nêu khi Claude tự đề xuất lấy tài nguyên ngoài job (tải mới từ Internet).

**Kế hoạch G05 luôn kèm khung mẫu:** khung footage thật ở mốc mỗi chữ to/phụ đề/thẻ kết, đặt chữ đúng dải %, font, màu và zoom của kế hoạch, cộng 1 ảnh ghép tổng để Dũng hình dung trước khi duyệt (căn cứ G04 "actual source style frames", T01).

## Capability đã kiểm (xem `studio/core/capabilities.json`, `studio/state/smoke_report.json`)
Chỉ dựa trên file trên; tính năng chưa có test riêng thì coi là chưa READY. READY từ 28/11/2026: Remotion (doctor render thật 30 khung), `toolkit_npm`, `yt_dlp`, `hyperframes_cli` (mới có CLI). UNTESTED: HyperFrames render, Blender, Premiere/AE/Resolve, LISTEN_REVIEW (Claude không nghe được audio — chỉ đo số liệu).

## Bộ công cụ & repo (tự chọn khi lập kế hoạch G05/G06; cài 28/11/2026)
Router tự chọn công cụ theo bảng dưới, ghi lý do vào kế hoạch. Công cụ không READY trong `capabilities.json` → phải chạy thử nhỏ (G07) trước khi dùng cho job, ghi bằng chứng. Thư viện JS: `toolkit/node_modules` (chạy lệnh từ `toolkit/`, xem `toolkit/README.md`); repo: `repos/` (17 junction tới `HDRE AI\ClayLapis`/`tools` — sửa trong đó là sửa bản gốc).

| Việc | Công cụ ưu tiên | Trạng thái |
|---|---|---|
| Cắt, ghép, màu, âm thanh, xuất master | FFmpeg | READY |
| Chữ động, MG, title, caption dựng bằng code | Remotion (`toolkit/`) + GSAP / Anime.js / Motion | READY (Remotion); thư viện nạp được |
| MG/explainer viết bằng HTML | HyperFrames (`repos/hyperframes`, skill `hyperframes*`) | CLI có, render UNTESTED |
| Hoạt ảnh vector có sẵn | Lottie (`lottie-web`), Rive (`@rive-app/canvas`) — nhúng trong Remotion | nạp được, chưa dựng thử |
| Hoạt ảnh 2D theo code dạng scene | Motion Canvas (`toolkit/`, chạy qua Vite) | nạp qua bundler, chưa render thử |
| 3D, hạt, bản đồ 3D | three.js + React Three Fiber + Drei + Rapier + Postprocessing (trong Remotion `@remotion/three` khi cần) | nạp được, chưa dựng thử |
| Tối ưu SVG / sinh ảnh chữ từ JSX | SVGO, Satori | nạp được |
| Đọc/ghi video trong trình duyệt | Mediabunny; âm thanh web: Howler | nạp được |
| Tải video mẫu tham khảo | yt-dlp | READY |
| Chép lời theo từ, timecode | whisperX (`repos/whisperX`) | chưa cài vào Python — cài khi job cần |
| Xem video thành khung + transcript | claude-video (`repos/claude-video`, skill `watch`) | theo skill |
| Phân tích ngược video mẫu | rea-video (`repos/rea-video`), skill `reverse-engineer-anything` | chưa thử |
| Nhận diện bài hát trong video mẫu | seek-tune (`repos/seek-tune`) | chưa thử |
| Giọng đọc AI / nhân bản giọng | VoiceStudio (`repos/VoiceStudio`) | chưa thử |
| Quy trình sản xuất trọn gói (kịch bản → dựng) | OpenMontage (`repos/OpenMontage`) — tham khảo pipeline, không thay gate G01–G15 | chưa thử |
| 3D trong Blender | `repos/blender-skills` + MCP blender | UNTESTED |
| Nguyên tắc chuyển động, easing | `repos/motion-design-skill`, skill `motion`, `gsap-*` | tài liệu |
| Viết prompt cho AI tạo ảnh/video | `repos/prompt-master` (skill `prompt-master`) | tài liệu |
| Ý tưởng animation bằng code | `repos/awesome-opus5-5-videos` | tài liệu |
| Lấy nội dung web khó truy cập | `repos/Agent-Reach` | công cụ phụ |
| Không dùng cho dựng video | `agent-skills`, `CLI-Anything`, `replica-skill` (kỹ năng lập trình/clone app) | — |

## Để dành tới khi có job thật ("chỉ build khi cần")
Schema JSON (Asset/Timeline/Curve/Effect/Text*/Audio*), adapter, CLI ingest/analyze/preview/master, thư mục `effects/`, `typography/`, `audio/`, `projects/<id>/`. Tạo trong `studio/` khi job đầu tiên cần.
