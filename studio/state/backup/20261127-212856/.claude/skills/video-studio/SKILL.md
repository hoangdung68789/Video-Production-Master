---
name: video-studio
description: Bộ điều phối Studio ELITE (VIDEO PRODUCTION MASTER — ELITE PROFESSIONAL STUDIO & INTELLIGENCE SYSTEM: P00–P12, L00–L09, X00–X11, 28 role R01–R28, O01–O11; giữ nguyên C/E/T/M của Studio OS, V5.4) trong thư mục AI Video Stuido. Dùng khi Dũng giao việc dựng/sửa/phân tích video, hiệu ứng, chữ, caption, nhạc, âm thanh, QC trong thư mục này, hoặc gõ "kích hoạt studio", "studio OS", "studio elite", "studio V5.4". Chọn profile, nạp đúng skill con, chạy gate G01–G15.
---

# Studio ELITE — Router

Nguồn chuẩn: `studio/core/source/VIDEO_PRODUCTION_MASTER_ELITE_PROFESSIONAL_STUDIO_INTELLIGENCE_SYSTEM.md` (bản tách: `studio/core/registry.json`; bản cũ Studio OS/V5.3/V5.4 ở `studio/core/source/archive/`). Tên skill `v54-*` giữ nguyên làm ID ổn định.

Thứ tự ưu tiên (MASTER): quyền/an toàn/license/originals/approval thật → P00–P12 + Runtime_Implementation + L00–L09 + X00–X11 → O01–O11 → C/E/T/M.

## Nạp theo tầng (không đọc cả kho)
- **Tầng 0 (luôn):** `studio/MASTER.md` + `studio/core/Professional_Control.md` (P00–P12: model, 15 gate, dispatch, regression) + `studio/core/Runtime_Implementation.md` + `studio/core/Studio_Operating_System.md` (O01–O11) + brief hiện tại + `studio/state/` (journal, smoke_report).
- **Vai trò (khi dispatch):** `studio/AGENTS/Professional_Roles.md` (thẻ R01–R28) — chỉ kích hoạt role job cần; curriculum role ở `studio/AGENTS/Elite_Role_Curricula.md`, bản đồ tài nguyên/thuật ngữ ở `studio/AGENTS/Role_Resource_And_Terminology_Matrix.md`.
- **Nghiên cứu/học (G04, method mới):** `studio/core/Professional_Learning_And_Resource_Control.md` (L00–L03), `studio/core/Terminology_And_Resource_Handoff.md` (L05–L06), `studio/core/Elite_Expertise_And_Pinterest_First.md` (X00–X11), `studio/core/Elite_Module_Integration.md`.
- **Báo cáo cho Dũng:** `studio/core/Vietnamese_Evidence_Response_Standard.md` (L08).
- **Runner (job nhiều bước):** `studio/runtime/orchestrator.py` — `plan.json` (context + tasks có deps/inputs/outputs/run/checks) → `python studio/runtime/orchestrator.py <project-root> status|run <task>`; output dưới `artifacts/`, receipt ở `state/receipts/`. Seed gate controller-side: `studio_runtime.py` (SQLite ledger, permit), `professional_gate.py`, `learning_gate.py`, `expert_gate.py` — hướng dẫn ở `studio/RUNTIME/*.md`. Unit test seed ≠ đã dựng video, ≠ bridge/permission thật.
- **Tầng 1 (khi có task):** `studio/core/Skill_Router.md` (bảng profile), `studio/core/Operating_Rules.md`, skill `v54-quality-control`.
- **Có terminal/render:** `studio/core/Execution_Contract.md`. **Resume:** `studio/core/Continuity.md`. **Quyết định lớn:** `studio/core/Decision_Engine.md`. **Phối hợp role:** `studio/AGENTS/Team.md` + `Coordination.md`. **Pipeline đầy đủ:** `studio/WORKFLOWS/Production.md` + ví dụ `studio/WORKFLOWS/Professional_Execution_Example.md`. **Bootstrap lại:** `studio/core/Self_Bootstrap.md`.

## Profile → skill (theo Skill_Router; bảng không đổi so với V5.4, router nay là đầu vào profile compiler O06)
`MAP` = `music-audio-production` (tự mở nhóm con theo việc: `music-audio-design`, `music-audio-edit-sync`, `music-audio-sound-dialogue`, `music-audio-mix-master`).

| Profile | Bắt buộc | Điều kiện |
|---|---|---|
| SHORT_AD / cafe / product | v54-creative-direction, v54-video-understanding, v54-video-editing, v54-creative-aesthetic, v54-advertising, v54-music | v54-graph-editor, v54-motion-design, v54-restoration-color, v54-vfx-compositing, v54-procedural-3d, effect-design-engineering, typography-text-design, MAP |
| REAL_ESTATE | v54-creative-direction, v54-video-understanding, v54-video-editing, v54-advertising, v54-audio-speech | v54-graph-editor, v54-restoration-color, v54-music, effect-design-engineering, typography-text-design, MAP |
| TALKING_HEAD | v54-video-understanding, v54-video-editing, v54-audio-speech | v54-motion-design, v54-restoration-color, MAP |
| MOTION_GRAPHICS | v54-motion-design, v54-graph-editor, v54-procedural-3d, v54-creative-aesthetic | v54-vfx-compositing, v54-music, effect-design-engineering, typography-text-design, MAP |
| REFERENCE_MATCH | v54-reference-analysis, v54-video-understanding, v54-video-editing | v54-graph-editor, v54-music, v54-restoration-color, effect-design-engineering, MAP |
| EFFECT_DESIGN / PRESET / SHADER | effect-design-engineering | v54-graph-editor, v54-motion-design, v54-reference-analysis, v54-procedural-3d, v54-vfx-compositing, v54-music, MAP |
| TYPOGRAPHY / TEXT / TITLE / CAPTION | typography-text-design, typography-video-curriculum (L07, R13/R14), v54-quality-control | v54-graph-editor, v54-motion-design, effect-design-engineering, v54-audio-speech, v54-music, v54-reference-analysis, v54-procedural-3d, v54-vfx-compositing, MAP |
| RESTORE_ONLY | v54-restoration-color, v54-video-understanding | v54-audio-speech, MAP |
| MUSIC_DESIGN / COMPOSITION / SONIC_BRAND | MAP (→ music-audio-design), v54-music | v54-creative-direction, v54-asset-performance, v54-reference-analysis, v54-graph-editor |
| MUSIC_EDIT / BEAT_SYNC / SPEED_RAMP | MAP (→ music-audio-edit-sync), v54-music | v54-graph-editor, v54-video-editing, v54-motion-design, typography-text-design, effect-design-engineering |
| SOUND_DESIGN / FOLEY / DIALOGUE / AUDIO_RESTORE | MAP (→ music-audio-sound-dialogue), v54-audio-speech | v54-video-understanding, v54-reference-analysis, v54-asset-performance |
| AUDIO_DSP / AUTOMATION / MIX / MASTER / STEMS / AUDIO_QC | MAP (→ music-audio-mix-master), v54-quality-control | v54-audio-speech, v54-music, v54-graph-editor, v54-asset-performance |
| REVISION / EXPORT | v54-review-feedback, v54-video-editing | chỉ skill bị ảnh hưởng (MAP khi audio đổi) |

`v54-asset-performance` nạp khi cần proxy, quản lý media/plugin, hoặc thiếu RAM/VRAM. Trim/chỉnh volume cơ bản chỉ cần `v54-music`/`v54-audio-speech`, không mở MAP.

## Gate
Theo P05 (`studio/core/Professional_Control.md`): G01 Discovery → G02 Source Analysis → G03 Diagnosis → G04 Research → **G05 Plan Lock** → **G06 Method Lock** → G07 Proof of Concept → **G08 Prototype Approval** → G09 Production → G10 Integration → G11 Technical Inspection → G12 Creative Inspection → G13 Regression (chặn bản kém baseline) → G14 Refinement → **G15 Final Acceptance**. Bốn lần Dũng duyệt mặc định: plan, method, prototype, final (in đậm). Trước G01 vẫn chạy smoke (`python studio/scripts/studio.py smoke`). Gate không liên quan ghi N/A + lý do. Không tự duyệt thay Dũng, không tự xuất bản. Nhạc chưa rõ quyền = BLOCKED cho master.

## Capability đã kiểm (xem `studio/core/capabilities.json`, `studio/state/smoke_report.json`)
Chỉ dựa trên file trên; tính năng chưa có test riêng thì coi là chưa READY. UNTESTED: Remotion, HyperFrames, Blender, Premiere/AE/Resolve, LISTEN_REVIEW (Claude không nghe được audio — chỉ đo số liệu).

## Để dành tới khi có job thật ("chỉ build khi cần")
Schema JSON (Asset/Timeline/Curve/Effect/Text*/Audio*), adapter, CLI ingest/analyze/preview/master, thư mục `effects/`, `typography/`, `audio/`, `projects/<id>/`. Tạo trong `studio/` khi job đầu tiên cần.
