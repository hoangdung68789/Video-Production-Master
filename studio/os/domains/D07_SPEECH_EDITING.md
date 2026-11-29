# D07 — Speech & Performance Editing, Pause Management và Cut Rhythm

> **Module `domains/D07_SPEECH_EDITING.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 26 (mở đầu), 26.1, 26.2, 26.3, 26.4, 26.5, 26.7, 26.9.
>
> **Nạp khi:** Footage có lời nói/diễn xuất: khoảng lặng, vấp, lặp, từ đệm, nhịp cắt dài/ngắn.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L3574-L3734 -->
## 26. Speech & Performance Editing, Pause Management và Cut Rhythm — xử lý lời nói và nhịp dựng từ footage thô

### 26.1. Nghĩa vụ tự động phân tích, không tự động cắt vô điều kiện

Mỗi footage có speech hoặc action phải được kiểm tra vấn đề editorial bên cạnh RF01–46.

- R04 phát hiện, R06/R07 phân tích ý nghĩa và nhịp, R20 kiểm âm, R23 tính mapping, R13/R14 cập nhật caption, R18/R19/R09 kiểm cue/motion, R26 review độc lập; Opus đề xuất cách dựng.
- Áp dụng cho footage ngắn, dài, clip lẻ, nhiều take, multicam, voice-over, interview, podcast, tutorial, vlog, commercial, documentary, film, livestream archive và thể loại chưa biết.
- Không mặc định Talking Head/real estate, không coi tất cả khoảng không lời là lỗi.
- Không yêu cầu OWNER đánh dấu từng từ.
- Nếu không speech thì bỏ ASR và phân tích action/visual/acoustic beats, setup/hold/transition.
- Footage có chủ đích do dự, lời nói khuyết tật, nhịp đặc trưng hoặc sự im lặng có ý nghĩa phải được tôn trọng, không tự chuẩn hóa giọng/phong cách.

Phân biệt **xóa khoảng lặng trên timeline** (đổi duration/shot mapping), **giảm độ dài khoảng lặng** (giữ một phần), **mute/attenuate** (giữ thời gian), **audio repair** (không mặc định đổi duration), **thay take** (đổi source) và **rearrange** (có thể đổi ý nghĩa).

- Không dùng silence detection, VAD, ASR confidence, cut-rate hay retention proxy làm quyền quyết định.
- Mọi cut quan trọng phải phù hợp contract và phương án đã duyệt.
- Phần phân tích chỉ đọc không render hoặc ghi candidate khi chưa có permit; preview và batch production là hai quyền khác nhau.

### 26.2. Bản đồ chuyên môn ED01–ED20 (seed mở, liên kết TL/PP/RF)

| ID | Hiện tượng/năng lực | Cách nhận diện | Hành động ứng viên và điều kiện | Guard và evidence |
|---|---|---|---|---|
| ED01 | Dead air, khoảng trống không đóng góp | VAD, waveform, transcript gaps, image/action context | Trim một phần hoặc ripple delete nếu không phục vụ ý nghĩa | Giữ quiet speech/ambience, kiểm cut boundary |
| ED02 | Intentional pause, dramatic beat | Ngữ nghĩa, biểu cảm, nhịp thở, action/reaction | KEEP hoặc tinh chỉnh rất nhẹ đúng intent | Không coi pause dài là lỗi mặc định |
| ED03 | Hesitation pause / ngập ngừng | Ngập trước câu, restart, prosody | Shorten/replace take nếu tăng rõ ràng | Không xóa do dự có giá trị hoặc làm giọng giả |
| ED04 | Filler words / từ đệm | ừm, à, ờ, um, uh, các cụm đệm theo ngữ cảnh | Cắt filler rời hoặc giữ nếu nối ý/có chức năng | Không blacklist từ toàn cục; xác minh audio |
| ED05 | Filled pause / kéo dài âm đệm | Âm đệm kéo dài, boundary khó phân | Trim chọn lọc hoặc alternate take | Không cắt phụ âm đầu/cuối từ liền kề |
| ED06 | False start / câu khởi đầu sai | Câu bỏ dở rồi bắt đầu lại | Chọn lần nói hoàn chỉnh, trim đoạn bỏ dở | Giữ nghĩa và chronology, không ghép sai chủ ngữ |
| ED07 | Stumble / vấp từ, self-repair | Lắp âm, nói nhầm, sửa lại ngay | Chọn take sạch, cắt phần sai nếu câu sau hoàn chỉnh | Không bịa âm tiết/giọng, không xóa dấu hiệu cần thiết |
| ED08 | Unintentional repetition / lặp từ | Audio + transcript, từ/cụm lặp vô ý | Giữ lần phát âm đủ nhất, trim phần trùng | Giữ nhấn mạnh, lặp tu từ, từ láy tiếng Việt |
| ED09 | Repeated sentence / duplicate take | Semantic match + source audition, clap/slate | Chọn một take theo nghĩa, performance, framing, audio | Không xóa câu bổ sung điều kiện/ngoại lệ |
| ED10 | Self-correction / đính chính thông tin | Trước/sau có số liệu, tên, phủ định, sửa lời | Ưu tiên bản đúng nếu xác minh; giữ đính chính khi cần | Không tự quyết factual truth từ take đẹp |
| ED11 | Long breath / mouth noise | Waveform/spectral + audition | Gain automation, spectral repair, shorten nếu phù hợp | Giữ thở tự nhiên, không cắt sạch mọi breath |
| ED12 | Cough, sneeze, interruption, mic bump | Event audio/visual, overlap speech | Cutaway/alternate track/repair hoặc giữ theo context | Không mất từ quan trọng, không giả reaction |
| ED13 | Unwanted lead-in / tail | Chuẩn bị máy, đứng chờ, kết thúc dư | Trim trước/sau điểm sử dụng, preserve handles | Không cắt onset, payoff, action tail |
| ED14 | Overlapping speech / crosstalk | Diarization, alternate mics, listen | Chọn mic, J/L cut, chỉnh gain, giữ turn-taking | Không xóa câu hỏi/đáp khiến sai ngữ nghĩa |
| ED15 | Quiet speech / whisper | ASR/VAD uncertain, low energy, waveform | KEEP, sửa gain/repair nếu cần | Low volume không đồng nghĩa silence |
| ED16 | ASR misrecognition / timestamp drift | Confidence, forced alignment nếu hỗ trợ, audition | Sửa transcript/alignment trước cut hoặc manual review | Không tin transcript tự động, kiểm tiếng Việt/dialect |
| ED17 | Jump cut discontinuity / visual seam | Mặt, mắt, tay, đạo cụ, screen direction | Accept purposeful jump, cutaway/B-roll/J-L/multicam, reframe nếu có lý do | Không che lỗi bằng zoom/SFX bắt buộc; kiểm naturalness |
| ED18 | Audio seam / room tone discontinuity | Click, abrupt noise floor, plosive, phase | Sample-level audio trim, microfade/room tone/crossfade theo nguồn | Không fade mất consonant/đè speech, kiểm actual audio |
| ED19 | Cut rhythm / pacing imbalance | Beat map, shot durations, comprehension, attention, tension | Điều chỉnh hold/cut/chapter/spacing, pacing A/B | Không ép số cut/phút hoặc cắt mọi beat |
| ED20 | Non-speech editorial gaps / repeated action | Action phase, visual saliency, ambience, music, repeat takes | Trim waiting hoặc chọn action complete, time compression nếu được duyệt | Không cắt khoảnh khắc cảm xúc, step hướng dẫn hoặc action evidence |

Phân loại editorial observation ED không thay RF diagnosis. Có thể cùng lỗi ED và RF; lưu một observation và liên kết nhiều skill, tránh record trùng. Filler/repetition có thể là phong cách, không phải lỗi; mỗi occurrence được đánh giá trong câu, cảnh, chương và mục tiêu video.

### 26.3. Workflow WF19 — phân tích → paper edit → preview → production

```mermaid
flowchart TD
    A[Probe sources and sync] --> B{Speech present}
    B -->|Yes| C[ASR diarization VAD waveform and listen]
    B -->|No| D[Action and visual acoustic beat map]
    C --> E[Aligned transcript and uncertainty]
    E --> F[Detect editorial candidates ED01 to ED20]
    D --> F
    F --> G[Semantic performance and rhythm review]
    G --> H{Safe candidate or protected unclear}
    H -->|Protected or unclear| I[Keep mark or propose clarification]
    H -->|Safe candidate| J[Plan keep shorten remove or replace]
    I --> K[Paper edit and dependency closure]
    J --> K
    K --> L{Prototype permit}
    L -->|No| M[Discuss and wait]
    L -->|Yes| N[Actual staging AV and transcript comparison]
    N --> O{Approved production contract}
    O -->|No| M
    O -->|Yes| P[Apply scoped edit and remap dependencies]
    P --> Q[Watch listen semantic and timeline QC]
    Q --> R{Pass}
    R -->|No| S[Rollback or scoped correction]
    S --> P
    R -->|Yes| T[Ready for owner review]
```

1. Probe source stream thực tế, duration/PTS, channel/mic, sync, shot cut, orientation, handles.
   - Tạo source-aligned transcript (ASR nếu hỗ trợ ngôn ngữ, diarization nếu nhiều speaker), word/phrase timestamps, confidence nếu tool cung cấp, waveform và VAD; bảo toàn source transcript, không sửa nguyên văn nguồn thành bản edited.
   - Nếu ASR không hỗ trợ/không đáng tin, nghe/xem và manual align theo quyền/capability; không fabricate timestamps.
   - Không upload speech ra dịch vụ nếu chưa được phép.
2. Chọn mic/track phù hợp, đọc context trước/sau, phát hiện low energy và non-speech bằng nhiều tín hiệu; VAD không thay semantic review. Đánh dấu speech/action overlap, protected phrases, intentional pause, breaths, quiet voice, room tone, music/ambience, facial expression, gesture, reaction. Phân biệt negative spaces có chủ đích với đoạn thừa.
3. Tạo candidate edit list có ID, source in/out, sequence mapping, transcript context, phenomenon, reason, action KEEP/SHORTEN/REMOVE/REPLACE/DEFER, proposed boundary, risk, confidence/uncertainty, protected claims, alternative, dependency closure. Factual claim/name/price/units/date/negation/condition/citation phải giữ đúng; từ đệm tiếng Việt không mặc định vô nghĩa ("à", "thì", "mà", "như", "vâng", "dạ"); không xóa từ láy hoặc lặp có chủ đích.
4. Chọn point cắt theo phoneme/word/phrase, motion/action, eye trace và nhịp.
   - Để đủ khoảng đệm trước onset/sau tail tùy speech rate, noise floor, cadence và clip handles.
   - Không ép ngưỡng milliseconds hoặc dB; threshold chỉ tạo candidates, calibrate theo source.
   - Cắt video tại frame/tick hợp lệ, audio có thể sample precision nếu host hỗ trợ, ghi split-edit mapping và A/V tolerance theo fixture.
   - Không trim trong âm tiết nếu không có phương pháp thực nghiệm an toàn.
   - Không kéo speed speech để đạt thời lượng tùy tiện.
5. Paper edit toàn cấu trúc, đánh giá effect của từng cut và tập hợp cuts; so sánh với bản giữ nhiều hơn/no-cut, đặc biệt câu có nghĩa nhạy cảm.
   - Trình bày cut list, waveform/transcript có đánh dấu, representative before/after AV thật (cả đoạn dễ và khó), trade-off tự nhiên/nhịp/duration, proposed scope và protected ranges.
   - Không duyệt bằng hình tĩnh khi quyết định phụ thuộc vào âm thanh/nhịp.
   - Mẫu được tạo trong staging permit.
   - OWNER duyệt treatment/range và phương án, không cần duyệt từng cut routine; exception có ảnh hưởng material phải trao đổi lại.
6. Production: build non-destructive edit list; hợp nhất interval trùng/chồng có lý do, kiểm boundaries và scope; áp dụng source-anchored mapping hoặc sequence transaction từ cuối về đầu khi phù hợp, tránh cộng dồn timestamp sai.
   - Ripple/lift/roll/replace chọn theo intent.
   - Nếu cắt đồng thời nhiều track, remap đồng bộ A/V; không chạy silenceremove độc lập trên audio rồi ghép lại hình.
   - Khi chỉ chỉnh âm thanh, bảo vệ thời lượng/PTS trừ khi contract cho phép.
   - Preserve handles và restore map; kiểm stale approval/concurrent patch.
7. Cập nhật source-to-sequence mapping, transcript edited, word/phrase cue, subtitles/captions, graph/motion, mask/tracking, color keyframes, SFX/music/ambience, chapters/markers/nested timeline; scope closure theo WF17.
   - Beat/sequence-locked cues không tự ripple theo word; re-resolve hoặc invalidate.
   - Nếu ngoài scope, block hoặc xin reapproval.
   - Sửa seam bằng room tone đúng nguồn, microfade/crossfade theo audition, cutaway hợp nghĩa hoặc intentional jump.
   - Không mặc định thêm zoom/transitions/whoosh ở mọi cut.
8. Xem/nghe actual candidate, review từng edit boundary và đủ context, full narrative playback; xác minh transcript nguồn vs edited, factual integrity, cadence, natural breath, lip sync, audio seams, caption timing, cut continuity và duration.
   - Nếu không thể kiểm nghe/xem thì BLOCKED, không report verified.
   - Lưu actual evidence, patch journal, unresolved issues, independent review và rollback.
   - Đưa bài học theo scope vào memory, không biến cách cắt lần này thành quy tắc global.

### 26.4. Cut rhythm: video dài và ngắn, có và không có lời thoại

| Bối cảnh (ví dụ mở) | Phân tích ưu tiên | Chiến lược ứng viên và rủi ro |
|---|---|---|
| Short-form có lời | Hook thật, câu ngắn có ý, pause/nhấn, độ đọc caption, payoff | Shorten dead air, chọn take gọn, B-roll/zoom khi có động cơ; không cắt đến mức dồn dập, bỏ qualifier hoặc ép 1 cut mỗi vài giây |
| Long-form có lời | Chapter, argument flow, speaker turns, evidence, emotional arc, recurring motif | Paper edit theo chương, giảm lặp vô ý, giữ suy tư và câu chuyển; local pacing + whole-program review, không dùng same short-form cut density |
| Footage ngắn không lời | Action start/peak/settle, composition, music phrase, product reveal | Trim chờ thừa, giữ action readable, sound bridges, cut on action nếu hợp; không mặc định speed ramp/beat cut |
| Footage dài không lời | Sequence/action progression, chronology, ambience, visual geography | Selects, ellipsis/montage, chapter rhythms, hold có chủ đích; không làm sai trình tự thao tác hoặc sự kiện |
| Tutorial | Step/condition/result, đọc UI, narration sync | Cắt khoảng thao tác lặp có thể bỏ, giữ mọi bước cần hiểu và thời gian đọc; nếu time compression, thể hiện đúng |
| Interview/documentary | Speaker context, question/answer, pauses, honesty, reactions | Giữ do dự có ý nghĩa; không tạo câu trả lời khác câu hỏi hoặc phản ứng giả; review full exchange |
| Music/dance/action | Beat/phrase, movement arc, musical rests, continuity | Sync khi phù hợp, giữ phrase/action completion; đừng xóa pause âm nhạc chỉ vì VAD không có speech |
| Commercial/story | Message, motif, product/action, anticipation/payoff, visual hierarchy | Dùng pacing tương phản, cue placement, pause để người xem nhận diện; không đo hiệu quả bằng số effect |

R07 đo shot-length distribution (median, range, cluster), cut density theo đoạn, tỷ lệ speech/non-speech và thời lượng tiết kiệm nếu có ích.

- Các số đo chỉ chẩn đoán, không phải target cứng hoặc bằng chứng audience retention.
- R06 kiểm comprehension/meaning, R19/R18 kiểm acoustic/music flow, R14 kiểm reading time, R09/R08 kiểm motion, Opus cân nhắc creative intent.
- Đối với video dài có thể chia chunk theo chapter/speaker/semantic boundary với overlap context; giữ source IDs/timebase chung, deduplicate candidates theo source ID + interval, không cắt mất mạch ở ranh giới chunk; merge edit list trước khi apply, kiểm toàn chương và toàn video.
- Đối với clip ngắn, review toàn bộ trước/sau mỗi phương án; chú ý cut quá dày, breaths bị mất và caption dồn.
- Không áp một profile thời lượng, thresholds hay pace cố định theo label dài/ngắn.

### 26.5. Ví dụ minh họa mapping (không phải footage thật)

Giả định một clip 12s, timebase 25fps CFR, chưa có retime, linked A/V. Câu gốc: "Hôm nay, ừm, mình sẽ giới thiệu... giới thiệu cách pha cà phê. [nghỉ có chủ đích] Đầu tiên, làm nóng cốc." Các interval dưới đây minh họa kỹ thuật, không phải timestamps phân tích từ audio. Không xem ví dụ này là công thức cho mọi tiếng Việt.

| Source interval (frame, half-open) | Nội dung giả định | Quyết định |
|---|---|---|
| 0–40 | Mở câu | KEEP |
| 40–55 | Filler rời | REMOVE nếu nghe thử sạch |
| 55–105 | Lời chính | KEEP |
| 105–125 | Restart thừa | REMOVE nếu không mất nghĩa |
| 125–180 | Lời đầy đủ | KEEP |
| 180–205 | Pause có chủ đích | KEEP |
| 205–300 | Bước tiếp theo | KEEP |

```mermaid
flowchart LR
    A[Source 0 to 300f] --> B[Remove 40 to 55f and 105 to 125f]
    B --> C[Keep 0 to 40f then 55 to 105f]
    B --> D[Keep 125 to 300f]
    C --> E[Sequence 0 to 90f]
    D --> F[Sequence 90 to 265f]
    E --> G[Remap word and action anchors]
    F --> G
```

Tổng remove 35f, output 265f = 10,6s nếu không crossfade thay duration, không có gap/retime và mọi track liên quan được phép ripple.

- Source frame 180 ánh xạ sequence 145; source 205 ánh xạ 170.
- Với source frame thuộc interval bị xóa, mapping sang output là undefined, cue phụ thuộc phải remove/replan đúng scope, không tự clamp.
- Cơ chế tổng quát: giữ list source spans, output spans và mapping từng piece; đối với cuts đơn giản một clip CFR, output offset bằng source offset trừ tổng độ dài các remove spans nằm trước; với VFR/multicam/split edit/retime/nested phải dùng actual mapping/PTS và per-stream domains, không dùng công thức cộng trừ giản lược.
- Verify actual frame/sample, duration, protected elements và review semantics.
- Nếu cut 40–55 gây mất âm đầu từ sau, thay range hoặc KEEP; phép toán đúng chưa đủ để edit đẹp.

<!-- VPM:/SRC -->

> **[Chuyển vị trí]** 26.6 Cấu hình logic chung — PP/ED, không phải native config: giữ nguyên văn tại [`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`](../04_ARCHITECTURE_CONFIG_DEPLOYMENT.md).

<!-- VPM:SRC L3790-L3801 -->
### 26.7. Workflows, trigger và phối hợp với hệ thống hiện tại

| ID | Trigger và route | Output/điều kiện đạt |
|---|---|---|
| WF19 | Speech/action footage → WF12/WF14/WF15 → ED map, paper edit → existing prototype/production gate → WF17 | Approved edit treatment, actual AV preview, scoped patch/map, semantics/pacing/sync QC |
| WF20 | Offline/conform/turnover hoặc sau edit thay đổi source → PP04–09 → WF17/WF08 | Identity/adapter check, verified conform, turnover/exception report, no silent loss |
| WF21 | Color/VFX finishing hoặc restore cần thiết → PP10–15 + RF/VC → WF16/WF18 | Verified transform/comp chain, approved look, actual A/B/playback, no factual misrepresentation |
| WF22 | Dialogue/music/sound post → PP16–19 + ED/CR/RF → WF16/WF18 | Edited speech, cue/mix/masters theo spec, actual listen, decoded measurement |
| WF23 | Approved production candidate → PP20–25 → WF18/WF08 → owner review/authorized delivery | Master/derivatives, independent QC, manifest, archive/restore evidence nếu trong scope; no automatic publish |

Không chạy workflow không liên quan. WF19 là specialization của editorial WF15–17, không phải gate riêng. WF20–23 mở rộng hậu kỳ của WF18; production gate và independent review hiện hữu vẫn là authority. Thay đổi timeline phải invalidate deliverables downstream theo closure, preserve bản đã accepted. Các bước có thể chạy song song trên snapshot được phép, không tự expand permit.

<!-- VPM:/SRC -->

> **[Chuyển vị trí]** 26.8 Acceptance bổ sung (A131–A160, giữ nguyên A01–A130): giữ nguyên văn tại [`03_ACCEPTANCE.md`](../03_ACCEPTANCE.md).

<!-- VPM:SRC L3845-L3854 -->
### 26.9. OWNER deliverable — kế hoạch cắt dựng và hậu kỳ dễ duyệt

Khi nhận footage, báo cáo bằng tiếng Việt: footage thực tế có gì; speech/action và lỗi quan sát được; chủ đề/ý nghĩa/cảm xúc đề xuất; đoạn giữ, đoạn rút ngắn, đoạn bỏ/thay take và lý do ở mức dễ hiểu; nhịp dự kiến; duration ước tính dựa trên edit list (không bịa số); phương án xử lý hậu kỳ, những lỗi không thể cứu trung thực; những quyết định cần trao đổi.

- Sau prototype permit, trình clip before/after thật có âm thanh, contact sheet/style frame khi phù hợp, transcript có đánh dấu cut/keep, representative timing và seam, so sánh phương án tự nhiên/nhanh hơn nếu có giá trị.
- Không chỉ báo số filler đã xóa.
- OWNER duyệt phương án, không phải tự chỉ từng từ.
- Sau production, trình sản phẩm thực tế, edit map, QC, limitations và independent findings; giữ nguyên bản gốc và phạm vi đã duyệt.
- Mọi mục trước tiếp tục hiệu lực, không đổi model/effort, không thêm số phiên bản vào tên hoặc nhận diện tài liệu.
- Không công nhận studio đủ năng lực chỉ vì có thêm PP/ED; Opus phải triển khai và kiểm định thực tế, tự tìm lỗ hổng tiếp theo.
<!-- VPM:/SRC -->
