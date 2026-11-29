> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Skill_Router.md -->
# Dynamic Skill Router & Production Profiles
Router là đầu vào của profile compiler O06; mỗi skill được route phải gắn task ID, output, consumer, acceptance và evidence; nạp skill không đồng nghĩa đã thực thi. Ghi rõ N/A theo scope.
Luôn nạp MASTER, Operating_Rules và phần QC cần thiết; khi có tác vụ, dùng bảng sau. Các module kế thừa nằm trong file đã ánh xạ; nạp module mở rộng khi task yêu cầu.

| Profile | Skill bắt buộc thêm | Skill điều kiện | Đầu ra tối thiểu |
|---|---|---|---|
| SHORT_AD / cafe / product | Creative_Direction, Video_Understanding, Video_Editing, Creative_Aesthetic, Advertising, Music | Graph_Editor, Motion_Design, Restoration_Color, VFX_Compositing, Procedural_3D, Effect_Design_Engineering, Typography_Text_Design, Music_Audio_Production | rough cut, brand reveal/CTA phù hợp, QC |
| REAL_ESTATE | Creative_Direction, Video_Understanding, Video_Editing, Advertising, Audio_Speech | Graph_Editor, Restoration_Color, Music, Effect_Design_Engineering, Typography_Text_Design, Music_Audio_Production | preview, caption, factual check |
| TALKING_HEAD | Video_Understanding, Video_Editing, Audio_Speech | Motion_Design, Restoration_Color, Music_Audio_Production | caption, dialogue mix, sync QC |
| MOTION_GRAPHICS | Motion_Design, Graph_Editor, Procedural_3D, Creative_Aesthetic | VFX_Compositing, Music, Effect_Design_Engineering, Typography_Text_Design, Music_Audio_Production | composition, curves, preview |
| REFERENCE_MATCH | Reference_Analysis, Video_Understanding, Video_Editing | Graph_Editor, Music, Restoration_Color, Effect_Design_Engineering, Music_Audio_Production | timecoded analysis, adaptation test |
| EFFECT_DESIGN / PRESET / SHADER | Effect_Design_Engineering | Graph_Editor, Motion_Design, Reference_Analysis, Procedural_3D, VFX_Compositing, Music, Music_Audio_Production | effect source, graph/params, rendered A/B, validation report |
| TYPOGRAPHY / TEXT / TITLE / CAPTION | Typography_Text_Design, Quality_Control | Graph_Editor, Motion_Design, Effect_Design_Engineering, Audio_Speech, Music, Reference_Analysis, Procedural_3D, VFX_Compositing, Music_Audio_Production | style frames, editable text source, actual preview, typography QC |
| RESTORE_ONLY | Restoration_Color, Video_Understanding | Audio_Speech, Music_Audio_Production | A/B sample, verified output |
| MUSIC_DESIGN / COMPOSITION / SONIC_BRAND | Music_Audio_Production, Music | Creative_Direction, Asset_Performance, Reference_Analysis, Graph_Editor | treatment, rights, original cue/preview theo capability, QC |
| MUSIC_EDIT / BEAT_SYNC / SPEED_RAMP | Music_Audio_Production, Music | Graph_Editor, Video_Editing, Motion_Design, Typography_Text_Design, Effect_Design_Engineering | beat/phrase map, music edit, AV hit map, preview |
| SOUND_DESIGN / FOLEY / DIALOGUE / AUDIO_RESTORE | Music_Audio_Production, Audio_Speech | Video_Understanding, Reference_Analysis, Asset_Performance | cue/defect map, stems, A/B, sync QC |
| AUDIO_DSP / AUTOMATION / MIX / MASTER / STEMS / AUDIO_QC | Music_Audio_Production, Quality_Control | Audio_Speech, Music, Graph_Editor, Asset_Performance | signal graph/automation hoặc mix/stems, profile, actual audio, QC |
| REVISION/EXPORT | Review_Feedback, Video_Editing | affected skills only (Music_Audio_Production khi audio thay đổi) | version diff, regression, preview/master |

## Token/context budget
- Tầng 0: MASTER + current brief + task status. Tầng 1: router + contracts liên quan. Tầng 2: chỉ mở dữ liệu/skill theo ID; không gửi full video bytes vào text. Lưu shot index, keyframe data, log dài trên disk, đọc theo range; lấy mẫu đại diện rồi tăng mật độ quanh cut/lỗi.
- Trước compaction hoặc handoff lưu state: goal, constraints, decisions, input hashes, outputs, open issues, next task, version. Resume đọc state và xác minh artifact. Không bỏ chi tiết nguồn quan trọng vì tiết kiệm token.
- Chọn công cụ phù hợp chi phí; không đổi model/effort đã khóa theo P01; semantic, creative conflict, complex curve và QA rủi ro cao dùng năng lực phù hợp. Không bịa model, không vượt budget. Không chạy 10 agent cho video 15 giây. Music_Audio_Production dùng nhóm M01–M26 theo scope ở M26, không nạp toàn bộ cho trim/volume cơ bản; dùng model DSP/analysis thật chỉ khi cần, ưu tiên metadata và audio ranges thay vì gửi toàn bộ media qua context.
- Nạp `CORE/Execution_Contract.md` cho tác vụ có terminal, `CORE/Continuity.md` khi resume, `AGENTS/Team.md` khi multi-agent; `SKILLS/Review_Feedback.md` khi sửa/duyệt.


---

