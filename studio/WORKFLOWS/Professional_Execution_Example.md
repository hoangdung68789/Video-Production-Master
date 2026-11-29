> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: WORKFLOWS/Professional_Execution_Example.md -->
# Worked execution trace — FISA Coffee 15s (illustrative contract, not rendered evidence)

Ví dụ dưới đây là fixture hướng dẫn compiler, không phải thông tin thực tế về footage của khách. Không gán timecode/beat/BPM giả vào job. Với nguồn thật, thay các giá trị đề xuất bằng kết quả probe và duyệt. Mục tiêu: quảng cáo thương hiệu 9:16, cinematic commercial + speed ramp nếu footage hỗ trợ; Normal footage không tự áp Log LUT. Thiết kế giữ cảm giác nguyên bản của quán, không bịa sản phẩm hoặc logo.

1. G01–G03: Opus Director nhận brief + source; Sonnet Footage Analyst trích contact sheet, motion/FPS/usable ranges, tag hero, ambience; Haiku đối chiếu source hashes, coverage và quyền. Opus diagnosis chọn vấn đề thật; nếu revision, chụp frame/cắt clip A và lập baseline. Không ghép montage toàn bộ lúc này.
2. G04: Opus Creative + Art + Music Designer lập hai hướng khác nhau (ví dụ tactile craft vs energetic lifestyle), mỗi hướng có beat sheet, actual style frames nếu có source, sound arc, coverage và trade-off. Technical + Sonnet test một motion sample không phá originals. Haiku check facts/rights/feasibility; Opus chọn hướng theo evidence.
3. G05: Opus trình plan gồm shot selection, story slots, role activation, DAG, output/acceptance, protected axes. Ví dụ slot đề xuất 0–3 hook, 3–7 context, 7–12 build/payoff, 12–15 brand; không khóa số giây nếu footage không hợp. Người dùng duyệt plan hash. G06 trình phương pháp cụ thể (ví dụ match action, phrase edit, retime curve, optical alignment), backend đã probe, parameter/tolerance, evidence, criteria; duyệt method hash. Không thay đổi nhịp/hiệu ứng vô căn cứ sau lock.
4. G07: Sonnet Music Editor cắt track theo phrase có license; phát beatmap thực (confidence, sample index). Editor dùng beatmap chọn cut; Graph phối hợp xác định ramp và source mapping; Art/Motion/Text/Effect làm prototype 2–5s có điểm khó nhất; Sound thêm Foley chỉ nếu có source phù hợp. Integrator ghi mapping `shot_id → source interval → timeline interval → cue_id → curve_id → layer_id → audio sample`. Xuất A/B video cùng đoạn, contact sheet, graph thật, waveform, code/test. Haiku check schema, artifact, model/effort, source bounds; Opus khác invocation xem chất lượng. G08 user duyệt đúng hash hoặc reject.
5. G09–G10: Sonnet thực thi từng ticket đã lock, Haiku review từng handoff; Opus xử lý vấn đề khó. Music/Editor joint decision khóa cut anchors; nếu ramp đổi duration thì trở về AV spotting, không sửa audio một cách độc lập. Typography giữ safe zone và thông tin; Color shot match; Integrator lock picture rồi Sound/Mix update cues và master. Mọi output liên kết dependency receipt; render thử đoạn quan trọng trước full preview.
6. G11–G14: full decode + technical QC, Opus review hình/âm thật, Haiku review regression evidence. Nếu baseline A tốt hơn ở pacing/motion mà B chỉ đẹp màu hơn thì B bị reject; không promote. Opus xác định nguyên nhân (ví dụ retime cadence), giao đúng Graph + Editor, test đoạn trước khi full rerender, lại chạy affected validators. Nếu không cải thiện, giữ A.
7. G15: gửi preview + ảnh/clip before-after + issue report, duyệt exact hash và manifest; render master từ approved timeline, post-encode verify, owner-controlled promotion. Không tự publish.

## Ví dụ method cards cụ thể để Claude mở rộng bằng tool thật
| Method | Dùng khi / tránh khi | Steps và điều kiện hoàn thành |
|---|---|---|
| EDIT_MATCH_ACTION | action liên tục qua hai shot có coverage; tránh khi lệch hướng, thiếu handles | xác định action landmarks, match phase, chọn cut frame, xem playback; output frame sequence + actual clip, reviewer xác nhận không jump ngoài intent |
| GRAPH_RAMP | footage có motion và FPS/handles đủ; tránh nội suy gây ghosting | map timeline→source rational, thiết kế signed velocity + acceleration, kiểm bounds/cadence, render 2–5s, review endpoints/actual frame sequence; cue sync tolerance khóa theo FPS |
| MUSIC_PHRASE | track dài cần rút ngắn, có rights; tránh cắt giữa phrase không chủ đích | đo beat/downbeat/phrase + audition, chọn musical join/crossfade/tail, sample exact export, gain-match A/B, check click/phase/structure, cung cấp waveform và clip nghe được |
| TEXT_OPTICAL | title/CTA có chữ tiếng Việt; tránh font không glyph hoặc license | text/fact lock, glyph shaping, optical alignment, grid/safe zone, actual frame target size, animate theo cluster, QC dấu và reading time |
| COLOR_MATCH | shots mixed lighting có độ lệch; tránh crush highlights hoặc làm sai sản phẩm | probe color tags, cân WB/exposure, scope + same-frame A/B, matching adjacent shots, look sau correction, review temporal continuity |

Mọi method ID chỉ là seed; phải điền schema P04, verified backend/version, parameter units/tolerances và evidence trước G06. Không dùng ví dụ như bằng chứng production. Với nhà phố lời thoại dẫn nhịp: R06/R20/R07 đi trước nhạc, caption/factual check bắt buộc; music ducking theo actual speech timestamps; không bịa giá/pháp lý/diện tích. Khi chuyển profile, compile lại roles/deps.

---

