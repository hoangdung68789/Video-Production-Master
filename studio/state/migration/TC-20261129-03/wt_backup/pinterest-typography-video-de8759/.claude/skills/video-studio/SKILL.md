---
name: video-studio
description: Bộ điều phối Studio ELITE (VIDEO PRODUCTION MASTER — ELITE PROFESSIONAL STUDIO & INTELLIGENCE SYSTEM: P00–P12, L00–L09, X00–X11, 28 role R01–R28, O01–O11; giữ nguyên C/E/T/M của Studio OS, V5.4) trong thư mục Video Production Master. Dùng khi Dũng giao việc dựng/sửa/phân tích video, hiệu ứng, chữ, caption, nhạc, âm thanh, QC trong thư mục này, hoặc gõ "kích hoạt studio", "studio OS", "studio elite", "studio V5.4". Chọn profile, nạp đúng skill con, chạy gate G01–G15.
---

# Studio ELITE — Router

Nguồn chuẩn: `studio/core/source/VIDEO_PRODUCTION_MASTER_ELITE_PROFESSIONAL_STUDIO_INTELLIGENCE_SYSTEM.md` (bản tách: `studio/core/registry.json`; bản cũ Studio OS/V5.3/V5.4 ở `studio/core/source/archive/`). Tên skill `studio-*` (đổi từ `v54-*` ngày 27/11/2026, bỏ version; tiền tố tránh trùng skill global như `motion-design`).

Thứ tự ưu tiên (MASTER): quyền/an toàn/license/originals/approval thật → P00–P12 + Runtime_Implementation + L00–L09 + X00–X11 → O01–O11 → C/E/T/M.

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

## Nạp theo tầng (không đọc cả kho)
- **Tầng 0 (luôn):** `studio/MASTER.md` + `studio/core/Professional_Control.md` (P00–P12: model, 15 gate, dispatch, regression) + `studio/core/Runtime_Implementation.md` + `studio/core/Studio_Operating_System.md` (O01–O11) + brief hiện tại + `studio/state/` (journal, smoke_report).
- **Vai trò (khi dispatch):** `studio/AGENTS/Professional_Roles.md` (thẻ R01–R28) — chỉ kích hoạt role job cần; curriculum role ở `studio/AGENTS/Elite_Role_Curricula.md`, bản đồ tài nguyên/thuật ngữ ở `studio/AGENTS/Role_Resource_And_Terminology_Matrix.md`.
- **Nghiên cứu/học (G04, method mới):** `studio/core/Professional_Learning_And_Resource_Control.md` (L00–L03), `studio/core/Terminology_And_Resource_Handoff.md` (L05–L06), `studio/core/Elite_Expertise_And_Pinterest_First.md` (X00–X11), `studio/core/Elite_Module_Integration.md`.
- **Báo cáo cho Dũng:** `studio/core/Vietnamese_Evidence_Response_Standard.md` (L08).
- **Runner (job nhiều bước):** `studio/runtime/orchestrator.py` — `plan.json` (context + tasks có deps/inputs/outputs/run/checks) → `python studio/runtime/orchestrator.py <project-root> status|run <task>`; output dưới `artifacts/`, receipt ở `state/receipts/`. Seed gate controller-side: `studio_runtime.py` (SQLite ledger, permit), `professional_gate.py`, `learning_gate.py`, `expert_gate.py` — hướng dẫn ở `studio/RUNTIME/*.md`. Bridge host: `studio/runtime/bridge.py` (model/effort từ transcript host, lệnh duyệt `DUYỆT <gate> <mã>` do Dũng gõ, map plan P→O, dispatch qua Ledger); hook `host_guard.py` đang bật. Unit test seed ≠ đã dựng video.
- **Tầng 1 (khi có task):** `studio/core/Skill_Router.md` (bảng profile), `studio/core/Operating_Rules.md`, skill `studio-quality-control`.
- **Có terminal/render:** `studio/core/Execution_Contract.md`. **Resume:** `studio/core/Continuity.md`. **Quyết định lớn:** `studio/core/Decision_Engine.md`. **Phối hợp role:** `studio/AGENTS/Team.md` + `Coordination.md`. **Pipeline đầy đủ:** `studio/WORKFLOWS/Production.md` + ví dụ `studio/WORKFLOWS/Professional_Execution_Example.md`. **Bootstrap lại:** `studio/core/Self_Bootstrap.md`.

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
| TYPOGRAPHY / TEXT / TITLE / CAPTION | typography-text-design, typography-video-curriculum (L07, R13/R14), studio-quality-control | studio-graph-editor, studio-motion-design, effect-design-engineering, studio-audio-speech, studio-music, studio-reference-analysis, studio-procedural-3d, studio-vfx-compositing, MAP |
| RESTORE_ONLY | studio-restoration-color, studio-video-understanding | studio-audio-speech, MAP |
| MUSIC_DESIGN / COMPOSITION / SONIC_BRAND | MAP (→ music-audio-design), studio-music | studio-creative-direction, studio-asset-performance, studio-reference-analysis, studio-graph-editor |
| MUSIC_EDIT / BEAT_SYNC / SPEED_RAMP | MAP (→ music-audio-edit-sync), studio-music | studio-graph-editor, studio-video-editing, studio-motion-design, typography-text-design, effect-design-engineering |
| SOUND_DESIGN / FOLEY / DIALOGUE / AUDIO_RESTORE | MAP (→ music-audio-sound-dialogue), studio-audio-speech | studio-video-understanding, studio-reference-analysis, studio-asset-performance |
| AUDIO_DSP / AUTOMATION / MIX / MASTER / STEMS / AUDIO_QC | MAP (→ music-audio-mix-master), studio-quality-control | studio-audio-speech, studio-music, studio-graph-editor, studio-asset-performance |
| REVISION / EXPORT | studio-review-feedback, studio-video-editing | chỉ skill bị ảnh hưởng (MAP khi audio đổi) |

`studio-asset-performance` nạp khi cần proxy, quản lý media/plugin, hoặc thiếu RAM/VRAM. Trim/chỉnh volume cơ bản chỉ cần `studio-music`/`studio-audio-speech`, không mở MAP.

Khi cần tìm asset có sẵn trong kho `Tài nguyên edit`, mở `studio/assets/README.md` để lọc theo nhóm và tên, lấy đường dẫn thật và kiểm tra quyền theo mục đích của job.

## Gate
Theo P05 (`studio/core/Professional_Control.md`): G01 Discovery → G02 Source Analysis → G03 Diagnosis → G04 Research → **G05 Plan Lock** → **G06 Method Lock** → G07 Proof of Concept → **G08 Prototype Approval** → G09 Production → G10 Integration → G11 Technical Inspection → G12 Creative Inspection → G13 Regression (chặn bản kém baseline) → G14 Refinement → **G15 Final Acceptance**. Bốn lần Dũng duyệt mặc định: plan, method, prototype, final (in đậm). Trước G01 vẫn chạy smoke (`python studio/scripts/studio.py smoke`). Gate không liên quan ghi N/A + lý do. Không tự duyệt thay Dũng, không tự xuất bản.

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
