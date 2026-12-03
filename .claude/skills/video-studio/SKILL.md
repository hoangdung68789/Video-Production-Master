---
name: video-studio
description: Bộ điều phối việc video của Video Production Master theo bộ canonical studio/os (VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM). Dùng khi Dũng giao việc dựng/sửa/phân tích video, hiệu ứng, chữ, caption, nhạc, âm thanh, QC trong thư mục này, hoặc gõ "kích hoạt studio", "studio OS". Phân loại yêu cầu theo mục 2, nạp module theo nhiệm vụ, chọn profile, nạp đúng skill con Tri thức, đi theo luồng trạng thái mục 7 và workflow mục 16.
---

# Studio — Router

Chỉ đường, không thêm luật; khác canonical `studio/os/` thì canonical thắng. Skill `studio-*`, `music-audio-*`, `typography-*`, `effect-design-engineering`, `studio/AGENTS/`, `studio/WORKFLOWS/` là **Tri thức tham khảo**. ELITE (`studio/MASTER.md`, `studio/core/*`, `studio/RUNTIME/*.md`) là LƯU TRỮ, không nạp.
Ưu tiên (mục 4): host → canonical → quyết định OWNER đúng phạm vi (`notebook.py prefs`) → tri thức tham khảo.

## BƯỚC 0 — Kiến thức đã học (mỗi lần gọi router)
1. Đọc `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` (phần của các vai job cần), rồi mục skill BĐS mà dòng K trỏ tới (`SKILL.md` là mục lục §1–§8).
2. Skill con mâu thuẫn với kiến thức đã học về bố cục, nhịp, chữ, chuyển cảnh → theo kiến thức đã học. Luật quyền/duyệt vẫn đứng đầu.
3. **Cấm dùng:** dự án, kịch bản và quyết định rev1 của job 122.1C; skill `dung-video` và agent `dung-*` (trừ khi Dũng gõ `/dung-video`). Chi tiết: `studio/knowledge/archive/video-studio-cam-dung-va-elite.md`. Số đo thô của footage (ffprobe, sha256, ebur128, phách) được dùng lại.
4. Kế hoạch ghi nguồn từng quyết định (vd "§2 nhịp B-roll 1–2,5 s", "K16"). Không truy được → "chưa có căn cứ đã học" và hỏi Dũng.
5. Mọi thứ Dũng đưa vào job (template, mẫu, nhạc, font, footage) phải có chỗ dùng trong kế hoạch, hoặc lý do không dùng được để Dũng duyệt.

## Nạp theo nhiệm vụ (không đọc cả kho)
- **Luôn:** brief + state thật (`notebook.py state`, `HANDOFF.md` của job, `studio/state/smoke_report.json`).
- **Theo loại:** bảng mục 3 của `studio/os/00_INDEX.md` (NEW_PRODUCTION: D03 §16 + D04 §21–22; TARGETED_REVISION: CORE §3 + D03 16.3/WF02 + D05 24.10; PROTOTYPE: D03 16.1; KNOWLEDGE/CONTEXT: D01). Chuyên môn: D02, D05, D06, D07. Nghiệm thu: `03_ACCEPTANCE.md`.
- **Ba mẫu Pinterest Dũng chọn** (hook, motion chữ, phụ đề): [pinterest-video-type](../../../shared-skills/pinterest-video-type/SKILL.md).
- **Vai (mục 6.1):** chỉ kích hoạt vai job cần; thẻ `studio/AGENTS/Professional_Roles.md`; gói ngữ cảnh vai `studio/runtime/knowledge.py role Rxx`.
- **Runtime, công cụ, capability:** `studio/HUONG_DAN_HE_THONG.md`, `studio/knowledge/CONG_CU.md`. Công cụ chưa READY phải thử nhỏ (G07) trước khi dùng.
- **Tài nguyên:** `studio/assets/README.md` trước khi tìm nguồn ngoài.

## Profile → skill
Tên không tiền tố là skill `studio-*`; `MAP` = `music-audio-production` (tự mở nhóm con theo việc: `music-audio-design`, `music-audio-edit-sync`, `music-audio-sound-dialogue`, `music-audio-mix-master`); `studio-asset-performance` khi cần proxy/thiếu RAM.

| Profile | Bắt buộc | Điều kiện |
|---|---|---|
| SHORT_AD / product | creative-direction, video-understanding, video-editing, creative-aesthetic, advertising, music | graph-editor, motion-design, restoration-color, vfx-compositing, procedural-3d, effect-design-engineering, typography-text-design, MAP |
| REAL_ESTATE | creative-direction, video-understanding, video-editing, advertising, audio-speech | graph-editor, restoration-color, music, effect-design-engineering, typography-text-design, MAP |
| TALKING_HEAD | video-understanding, video-editing, audio-speech | motion-design, restoration-color, MAP |
| MOTION_GRAPHICS | motion-design, graph-editor, procedural-3d, creative-aesthetic | vfx-compositing, music, effect-design-engineering, typography-text-design, MAP |
| REFERENCE_MATCH | reference-analysis, video-understanding, video-editing | graph-editor, music, restoration-color, effect-design-engineering, MAP |
| EFFECT_DESIGN | effect-design-engineering | graph-editor, motion-design, reference-analysis, procedural-3d, vfx-compositing, music, MAP |
| TYPOGRAPHY / CAPTION | typography-text-design, typography-video-curriculum, quality-control | graph-editor, motion-design, effect-design-engineering, audio-speech, music, reference-analysis, MAP |
| RESTORE_ONLY | restoration-color, video-understanding | audio-speech, MAP |
| MUSIC / SOUND / MIX | MAP, music hoặc audio-speech | creative-direction, asset-performance, reference-analysis, graph-editor, video-editing |
| REVISION / EXPORT | review-feedback, video-editing | chỉ skill bị ảnh hưởng |

## Gate → trạng thái canonical (mục 7, không tạo gate mới)
G01–G04 → `DISCOVERY_READ_ONLY` · **G05** Plan Lock (khung mẫu sau dựng) → duyệt mẫu thử 16.1 · **G06** Method Lock → envelope phương pháp · G07 → `PROTOTYPE_STAGING/VERIFYING` · **G08** → `AUTHORIZED` (permit production) · G09–G10 → `EXECUTING_STAGING` · G11–G14 → `VERIFYING` · **G15** → `READY_FOR_OWNER_REVIEW` → `OWNER_ACCEPTED`.
Bốn cổng in đậm chỉ Dũng duyệt. Permit mẫu thử không thành permit production. Trước việc đầu chạy `studio.py smoke`.

- **Quyền sử dụng:** tài nguyên Dũng đưa = `OWNER_ATTESTED (Dũng chốt 28/11)`, không hỏi lại; chỉ nêu khi Claude tự lấy tài nguyên ngoài.
- **Kỹ thuật dựng và phân tích video mẫu:** skill `ky-thuat-dung` (cách làm theo vai: thông số, lệnh, đo kiểm; quy trình dựng giống mẫu). Phân tích mẫu cần file thật: `do_graph_chuyen_dong.py`, phiếu `studio/knowledge/mau/PHAN_TICH_MAU.md` (10 lớp + ngăn xếp lớp, cốt lõi, công thức), `kiem_phan_tich_mau.py` tới PASS. Bài học gắn vai R → vòng học → dòng K.
- **Kế hoạch G05 luôn kèm khung mẫu sau dựng:** khung footage thật ở mốc mỗi chữ to/phụ đề/thẻ kết, đúng dải %, font, màu, zoom, cộng 1 ảnh ghép tổng.
- **Trước khi giao:** máy kiểm PASS → soát độc lập (người khác người dựng) → Claude soát khung thật → `READY_FOR_OWNER_REVIEW`.
