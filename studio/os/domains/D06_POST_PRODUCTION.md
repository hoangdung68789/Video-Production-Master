# D06 — Advanced Editorial & Post-production

> **Module `domains/D06_POST_PRODUCTION.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 25.
>
> **Nạp khi:** Conform, color/VFX finishing, audio post, mastering, delivery, archive.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L3371-L3573 -->
## 25. Advanced Editorial & Post-production Intelligence — biên tập, finishing và điều hành hậu kỳ

### 25.1. Mệnh lệnh chuyên môn và ranh giới

Opus chịu trách nhiệm Post-production Supervision từ ingest đến delivery/archive, không giao OWNER nhiệm vụ phát hiện kiến thức còn thiếu.

- Dùng các vai trò R01–R29 theo registry đã audit; R07 lead editorial, R23 integration, R03/R24 technical finishing, R15 color, R20/R21/R22 dialogue/mix/master, R12 VFX; R26 review độc lập, R27 inspection.
- Không tự tạo agent mới, pipeline, gate hay store thứ hai.
- Mục 25–26 mở rộng WF01, WF12, WF14–18 và CORE-01–20, không thay quyền hạn.
- Chỉ kích hoạt nhánh cần thiết, không bắt mọi video đi qua mọi phép xử lý.
- Kiến thức dưới đây là seed mở, không giới hạn chủ đề, thể loại, độ dài, ngôn ngữ hay kỹ thuật.
- Tự audit theo mục 13, 17, 20; kiểm định thực tế trước khi công nhận L1–L7.
- Mọi lựa chọn sáng tạo quan trọng phải trao đổi, có mẫu footage thật trong staging được phép, và chờ duyệt production.
- Không dùng việc cắt tự động, grading hay conform để lách bảo vệ phạm vi.

### 25.2. Bản đồ kiến thức PP01–PP25

| ID | Năng lực và kiến thức cần khám phá | Phương pháp và quyết định | Role và evidence |
|---|---|---|---|
| PP01 | Structural, semantic, information editing; narrative economy | Lập story/claim map, đánh giá đoạn thừa và alternative; không sửa lời sai nghĩa | R06/R07; transcript diff, rough cut |
| PP02 | Performance editing, subtext, expression, reaction, timing, dialogue repair | Chọn take có hiệu quả diễn đạt; bảo vệ mạch câu, cảm xúc, phát ngôn; mục 26 | R04/R06/R07/R20; synchronized A/B |
| PP03 | Film grammar, montage, juxtaposition, visual metaphor, temporal compression/expansion, dramatic pacing | Phân tích quan hệ giữa shot, điểm cắt, continuity và payoff; tránh hàm ý sai do ghép | R07/R01; scene comparison |
| PP04 | Media management, checksum, identity, proxy, timecode, permissions, storage | Inventory, copy verification, relink và retention theo quyền; không đổi originals | R03/R04/R23; manifest and hash |
| PP05 | Digital Intermediate, grading/conform/finishing, color pipeline | Chọn working precision/format, editorial turnover, master lineage | R03/R15/R24; verified pipeline |
| PP06 | Offline editing, proxy generation, offline assembly | Ánh xạ proxy/original, kiểm orientation/audio/timebase, dựng non-destructive | R07/R23; identity and sync fixture |
| PP07 | Online editing, high-resolution relink, titles/effects finishing | Khôi phục nguồn thật, xử lý exceptions, so sánh offline reference | R23/R24; frame-accurate comparison |
| PP08 | Conforming, source timecode, reel/asset ID, retimes, handles | Resolve mapping, detect collisions, verify speed and nested sequences | R03/R23; conform exception report |
| PP09 | EDL, XML, AAF, OTIO, interchange and round-trip | Probe actual adapters, feature-loss matrix, reference render, fallback được duyệt | R03/R23/R24; round-trip diff |
| PP10 | Advanced restoration, spatial/temporal filters, deblur, defect classification | Dùng RF01–46 và A/B, không tái tạo chi tiết giả như thật | R04/R15/R20; objective/subjective evidence |
| PP11 | VFX finishing, clean-up, paint/roto, screen replacement, set extension, retouch | Quyền sửa rõ; tracking/edge/texture/temporal validation, authenticity | R12/R11/R15; breakdown, moving preview |
| PP12 | Advanced compositing, AOVs, render passes, alpha, relighting, lens match | Khớp light/shadow/reflection/perspective, linear workflow đúng, premultiplication | R12/R03/R15; comp graph and frames |
| PP13 | Color science: primaries, white point, gamut, transfer, matrix, range, chromatic adaptation | Probe nguồn, phân biệt scene/display-referred, xử lý sai tags có căn cứ | R15/R03; chart/scopes, source provenance |
| PP14 | ACES, OCIO, native color management, transform IDs, SDR/HDR | Chọn một pipeline nhất quán theo capability; không double-transform/LUT | R15/R03/R24; transform chain, decode |
| PP15 | Shot matching, look development, selective grade, film emulation, highlight roll-off | Match trước/đồng thời look theo dependency; kiểm da, sản phẩm, neutral, shot continuity | R15/R02/R12; scopes, approved look A/B |
| PP16 | Dialogue post: edit, de-noise/de-click, ADR, VO, room tone, speech continuity | Transcript/source alignment, clean track selection, ADR được phép và minh bạch | R20/R06/R07; speech compare and lip sync |
| PP17 | Sound post: Foley, SFX, ambience, sound perspective, music cues, spotting | Layer theo story, sync event, negative space, acoustic continuity | R19/R16/R18; cue map, audition |
| PP18 | Audio mixing: gain staging, EQ, dynamics, sidechain, buses, parallel, phase, spatial, automation | Mix theo hierarchy, xử lý masking có chọn lọc, kiểm headroom/mono | R21/R20/R19; mix/stems, meters/listen |
| PP19 | Audio mastering: loudness, LRA, true peak, limiter, sample conversion, translation | Spec từng deliverable; đo lại decoded output; không mặc định LUFS | R22/R21/R24; measurement and audition |
| PP20 | Video mastering: finishing, raster, frame timing, color metadata, precision | Từ nguồn conform chất lượng đủ; kiểm master và derivative | R24/R15/R03; probe/watch master |
| PP21 | Encoding: codec/container, GOP, bitrate, rate control, chroma, bit depth, alpha | Chọn theo target/backend; test representative high-motion/text/gradient | R24/R03; encode comparison |
| PP22 | Delivery/localization, subtitle formats, accessibility, aspect adaptation | Derivative riêng, safe area, locale và transcript kiểm lại; không tự đăng/upload | R24/R13/R14/R22; decoded deliverables |
| PP23 | QA/QC: creative, editorial, technical, factual, accessibility, scope, regression | Check actual playback, source integrity, baseline, approved sample, delivery spec | R26/R27; independent findings |
| PP24 | Post-production supervision, turnovers, dependency, cost/time, risk, approval | Shot status, handoff contracts, accountable lead, stale downstream detection | Opus/R28/R23; evidence/status map |
| PP25 | Archive, preservation, recovery, reproducibility, dependency manifest | Archive only within scope, restore/relink test, preserve decisions, no unauthorized purge | R03/R23/R24; restore evidence |

### 25.3. Kiến trúc hậu kỳ và phối hợp liên ngành

```mermaid
flowchart TD
    A[WF12 footage discovery] --> B[WF14 diagnosis and media prep]
    B --> C[WF15 editorial and speech cut plan]
    C --> D[Authorized staging prototype]
    D --> E{Owner production approval}
    E -->|No| F[Discuss or wait]
    E -->|Yes| G[Fine cut and optional picture lock]
    G --> H[Conform and turnover]
    H --> I[Color and VFX finishing]
    H --> J[Dialogue music sound and mix]
    H --> K[Motion text and graphics]
    I --> L[Integrated candidate]
    J --> L
    K --> L
    L --> M[Master and decoded QC]
    M --> N{Scope quality and spec pass}
    N -->|No| O[Scoped fix or request approval]
    O --> L
    N -->|Yes| P[Owner review and acceptance]
    P --> Q[Authorized delivery and archive]
```

Đây là dependency mẫu, không phải pipeline cứng; VFX/look/audio tests có thể chạy sớm trong permit; picture lock chỉ khi có lợi.

- Nếu thay đổi editorial sau lock, invalidate turnover/caption/cue/tracking/conform/mix/master có dependency, giữ baseline; xin duyệt lại nếu vượt phạm vi.
- Không thay approved look chỉ để đạt metric.
- Mọi bộ phận dùng shared intent, source identity, rational time mapping, target spec, contract và evidence.
- R28 điều phối, trusted controller giữ permit; R26 không sửa candidate, R27 chịu trách nhiệm quyết định đề xuất.

### 25.4. Editorial nâng cao — từ shot đẹp đến câu chuyện có ý nghĩa

- Xác định premise, audience, information hierarchy, factual anchors (tên/số liệu/địa điểm/thời gian/điều kiện/phủ định), setup/payoff, chapter/beat, tension/release, point of view. Phân biệt observed/inferred/proposed. Nếu không có lời thoại, vẫn phân tích action, rhythm, ambience, movement, visual narrative và interval ít giá trị.
- Performance editing: chọn biểu cảm, articulation, câu nói đầy đủ, nhấn nhá, body language, ánh nhìn, continuity của tay/đạo cụ; ưu tiên take tốt hơn thay vì vá từng âm tiết. Không ghép từ rời tạo phát ngôn không có trong source. Không xóa do dự có giá trị chứng cứ hoặc cảm xúc. Kiểm nghĩa trước và sau bằng transcript, listen và scene context.
- Structural editing: assembly theo ý nghĩa, loại bỏ đoạn trùng không đóng góp, nhóm chapter, kiểm causal order và chronology. Juxtaposition/montage có thể tạo liên tưởng khác source: review hàm ý và tính trung thực. Không đặt reaction từ sự kiện khác thành phản ứng có thật. Không tạo hook/CTA giả hoặc cắt bỏ điều kiện quan trọng để tăng retention.
- Pacing: điều chỉnh theo speech/action/visual density/music phrase/emotional stakes, không đặt cut rate cứng. Kiểm thời lượng đọc chữ, thời gian nhận diện chủ thể, breathing room, độ dài cảnh và alternation giữa nhịp nhanh/chậm. Mục 26 chứa quy trình chuyên sâu cho silence, stumbles, repetition và cut rhythm.
- Evidence: story map + paper edit có source timestamps, selects/rejects reason, preview một đoạn điển hình và đoạn rủi ro, A/B theo intent, bản transcript đã cắt và nguồn đầy đủ khi có lời. Không dùng hình ảnh tham khảo thay cho preview thật.

### 25.5. Media conform, interchange và turnover (WF20)

```mermaid
flowchart LR
    A[Original identity and timebase] --> B[Proxy or offline mapping]
    B --> C[Approved editorial snapshot]
    C --> D[Interchange adapter capability probe]
    D --> E[Conform to original]
    E --> F[Compare source frames sync and transforms]
    F --> G{Loss or mismatch}
    G -->|Yes| H[Exception report and scoped alternative]
    G -->|No| I[Finishing turnover]
```

| Công đoạn | Kiểm tra và phương pháp |
|---|---|
| Ingest và storage | ID ổn định, checksum nguồn, stream metadata, camera/reel/timecode nếu có, VFR PTS, audio sample clock, orientation, color tags, license; copy có verify, không rename/xóa original tùy tiện |
| Proxy | Mapping asset ID + source range + PTS, audio channel and orientation; codec/resolution phù hợp thiết bị; không biến proxy thành master hoặc làm mất color interpretation |
| Offline snapshot | Track/clip IDs, cut points, retime map, nested items, audio sync, handles và approved reference; lưu hash/duration |
| Relink/conform | Không match chỉ bằng basename; xác minh ID/hash/source timecode/range, duplicate names, missing source, drop-frame display convention, mixed FPS/VFR, proxy offset |
| Interchange | EDL cho cut information hạn chế; XML/AAF/OTIO theo adapter thực tế. Kiểm support transition, speed ramp, nested comps, audio routing, masks, effects, font, color, markers; không giả round-trip lossless. OTIO mô tả editorial, không tự render media/effect |
| Turnover | Scope và snapshot ID, reference video có timecode nếu cần, shot list, source ranges/handles, color transforms, plate/matte/pass, audio stems, cue map, delivery spec, exception list |
| Reconform | Tính change list sau revision, chỉ cập nhật phụ thuộc trong scope; invalidate stale grades/mattes/audio/captions; kiểm alignment đầu/giữa/cuối và mọi edit thay đổi |
| Online QC | So khớp frame/shot/order/duration/source mapping, scale/reframe, retime, transitions, text, audio sync, approved look; xem actual render, báo mọi loss chưa xử lý |

Mỗi turnover là handoff theo mục 16.5, không phải permission mới. Nếu flat MP4 không có editable timeline, nói rõ giới hạn conform/diff; không giả có project, EDL hoặc source handles. Baked effects chỉ khi được duyệt, preserve editable source và metadata nếu có. Không ép mọi dự án dùng proxy/DI/interchange khi không cần.

### 25.6. Advanced color science, image finishing và VFX (WF21)

```mermaid
flowchart LR
    A[Source tags and verified interpretation] --> B[Input transform if required]
    B --> C[Working space and precision]
    C --> D[Repair correction and shot match]
    D --> E[Creative grade and comp integration]
    E --> F[Output transform if required]
    F --> G[Encoded output tags and display QC]
```

Luồng là mô hình logic, không ép thứ tự node cụ thể; một số repair/optical steps cần source domain, một số creative operation cần display domain.

- R15/R03 xác định thực tế.
- Phân biệt primaries/gamut, transfer function, YCbCr matrix, full/limited range, scene/display referred, bit depth, chroma subsampling, monitoring transform.
- Không suy luận Log chỉ từ ảnh nhạt; xác minh camera settings/metadata; thiếu thì đánh dấu unknown, thử có căn cứ trong staging và trao đổi khi material.
- Không gắn LUT Log cho nguồn SDR hoặc double-apply display transform.

| Nhánh | Phương pháp và guard |
|---|---|
| Input/working/output | ACES/OCIO/native color management là phương án, không ép; ghi transform ID/config, source interpretation, reference display, target SDR/HDR, precision/range; tránh double transform và wrong tags |
| Correction và matching | Waveform/parade/vectorscope/histogram hỗ trợ kiểm exposure, balance, clipping, màu da và brand; scopes không thay visual judgment; giữ contrast có chủ đích |
| Grade và look | Primary/secondary, curves, qualifiers, windows, tracking, film emulation, gamut compression, highlight roll-off; mẫu approved, kiểm qua nhiều shot/lighting; tránh skin/product drift, banding, crushed blacks/clipped highlights |
| SDR/HDR adaptation | Xác minh transfer/primaries/metadata và target display; tone/gamut mapping có kiểm soát, không coi HDR là tăng brightness đơn thuần; QC từng derivative |
| Restoration | Dùng RF map, test trên crop và moving segment; denoise/deblur/upscale không tạo bằng chứng chi tiết đã mất; tránh plastic skin, ghosting, shimmer |
| VFX finishing | Clean-up, paint/roto, object removal, screen replacement, set extension, beauty retouch chỉ trong scope; phân biệt factual/creative; không làm sai hiện trạng, nhận diện, sản phẩm |
| Compositing | AOV/render pass, alpha straight/premult, linear blending phù hợp, lens match, contact shadows, reflection, relight, grain/motion blur/depth integration; kiểm edge/tail/occlusion, temporal consistency và actual playback |
| Monitoring & output | Kiểm display profile/calibration nếu có; nếu không ghi limitation, không tuyên bố calibrated; decoded file tags, range, color consistency, safe levels theo spec; so master/reference trên route xác minh được |

### 25.7. Advanced audio post-production, mixing và mastering (WF22)

```mermaid
flowchart LR
    A[Source dialogue and alternate mics] --> B[Speech edit and repair]
    B --> C[Dialogue bus]
    D[Foley SFX ambience] --> E[Effects and ambience buses]
    F[Music cues and stems] --> G[Music bus]
    C --> H[Mix and automation]
    E --> H
    G --> H
    H --> I[Master for target spec]
    I --> J[Decode measure and listen]
```

| Nhánh | Cách vận hành và kiểm chứng |
|---|---|
| Dialogue editorial | Word/phrase edit theo mục 26, natural breaths/pauses, room tone, sync, alternate take; giữ nghĩa và chất giọng |
| Repair | RF31–46, de-click/declip/denoise/de-reverb/de-ess/de-plosive và spectral repair theo chẩn đoán; A/B, không overprocessing |
| ADR/VO | Chỉ khi được phép, nội dung được xác minh; re-record có script/consent phù hợp, align performance/lip sync; ghi rõ replacement, không giả là lời thu gốc |
| Sound editorial | Spotting, Foley, SFX, ambience, sound perspective, sound bridge, music phrase; chọn các lớp có chức năng, không bịa âm thanh factual gây sai lệch |
| Gain staging | Clip gain, headroom, routing, bus and master levels; phân biệt peak và loudness; không normalize mọi stem về cùng mức |
| EQ/dynamics | Corrective/creative EQ, compressor attack/release, multiband/sidechain/parallel khi cần; kiểm phase, pumping, consonants, masking; không preset chain cố định |
| Spatial and routing | Mono/stereo/multichannel theo spec; kiểm pan, phase correlation, mono fold-down, channel labels và playback; không tự upmix nếu không có mục đích |
| Automation & mix | Word/phrase gain, ducking, music/dialogue hierarchy, fades, perspective, transient alignment; nghe cả nhỏ/lớn và các thiết bị kiểm được |
| Mastering | Integrated/short-term/momentary loudness, LRA, true peak theo yêu cầu delivery; limiter/normalization/resampling/dither nếu phù hợp, tránh clipping sau encode |
| Deliverable QC | Full listen/watch ở bản decoded, sync, missing words, channel map, music rights, loudness/peak report, dialogue intelligibility; stems/M&E nếu đã yêu cầu và kiểm alignment |

Không mặc định -14 hoặc -23 LUFS, mono/stereo, sample rate, bitrate hay preset EQ. EBU R128 là tiêu chuẩn trong phạm vi áp dụng, không phải target phổ quát mạng xã hội. Đo theo chuẩn được chọn, meter/codec thực tế, kiểm decoded true peak và loudness; nếu không có spec đề xuất profile và xác nhận theo brief. Loudness meter không đánh giá được cảm xúc, nội dung hoặc intelligibility một mình.

### 25.8. Mastering, delivery, localization, archiving (WF23) — hoàn thiện master, bàn giao, bản địa hóa và lưu trữ

| Thành phần | Yêu cầu triển khai và QC |
|---|---|
| Master spec | Target audience/platform, raster/aspect, rational FPS/timebase, scan/orientation, color primaries/transfer/matrix/range, HDR metadata nếu cần, codec/container/bitrate/GOP/chroma/bit depth/alpha, audio sample/channel/loudness/peak, captions, rights, naming |
| Master generation | Từ approved candidate, đúng nguồn conform và approved look/mix; tránh transcode lặp lossy; lựa chọn mezzanine/lossless khi cần, không bắt mọi dự án 4K/60fps |
| Encoding | Probe encoder support, hardware/software difference; test high motion, gradients, typography, dark scene, audio; VBR/CBR/GOP/profile phù hợp spec; check size/quality tradeoff |
| Derivative | Tạo từ master hoặc editable source phù hợp; reframe, safe area, text layout, resync captions/music/visual cue khi đổi duration; không crop tự động làm mất thông tin |
| Localization/accessibility | SRT/VTT/burn-in theo target, kiểm transcript/translation/diacritics, timestamps, line breaks, reading time, non-speech descriptions khi cần; không tự dịch sai tên/số/claim |
| Delivery QC | Probe file, decode đầy đủ, watch/listen theo độ dài và rủi ro (full editorial review cho sản phẩm cuối; chunk QC không thay whole-program), frame/audio drift, dropped/duplicate frames ngoài intent, black/flash, spelling, tags, loudness, rights, manifest |
| Acceptance | R26 independent findings, R27 integrated review, R24 render report, Opus đề xuất ready; OWNER nghiệm thu. Không tự publish/upload hoặc tự đánh dấu accepted |
| Archive | Approved project/timeline, original references/hashes, manifests, proxies optional, linked assets/rights, effect/font/tool identifiers, color config, source mapping, transcript/edit decisions, master/derivative, evidence, unresolved gaps, backup/restore procedure; không chia sẻ binary/font trái quyền |
| Restore | Kiểm manifest/checksum, relink trên fixture/copy, verify missing dependency, render representative preview, ghi limitation; không overwrite accepted artifact, không tự xóa source/cache ngoài permit |

Delivery spec phải lấy từ yêu cầu thật và tài liệu chính thức hiện hành của platform/khách hàng; không suy đoán mức chuẩn cho mọi thể loại. Không coi file mở được là QC pass. Đánh giá toàn sản phẩm, đối chiếu phạm vi và mẫu duyệt. Đối với long-form, kiểm chapter/continuity và toàn tuyến, không chỉ vài thumbnail. Archive có phân quyền, retention và provenance, dùng store/folder hiện có.

### 25.9. Nguồn xác minh và route thực tế

- [Adobe — Text-Based Editing](https://helpx.adobe.com/in/premiere/desktop/edit-projects/edit-video-using-text-based-editing/overview-of-text-based-editing.html) và [phát hiện pause](https://helpx.adobe.com/premiere/desktop/edit-projects/edit-video-using-text-based-editing/detect-and-delete-pauses-in-transcripts.html): transcript/cắt dựa trên văn bản, phát hiện filler/pause; chức năng phát hiện không thay đánh giá ngữ nghĩa, không giả hỗ trợ mọi ngôn ngữ/backend.
- [Blackmagic Design Training](https://www.blackmagicdesign.com/products/davinciresolve/training): bài thực hành edit, color, Fairlight, Fusion; dùng để thiết kế bài kiểm định, không khẳng định đã cài Resolve.
- [OpenTimelineIO](https://opentimelineio.readthedocs.io/en/latest/index.html) và [adapters](https://opentimelineio.readthedocs.io/en/latest/tutorials/adapters.html): interchange editorial, phải kiểm adapter feature matrix và loss thực tế.
- [ACES input transforms](https://docs.acescentral.com/system-components/input-transforms/) và [output transforms](https://docs.acescentral.com/system-components/output-transforms/): phân biệt input/working/output; kiểm config/transform ID. Không bắt buộc ACES.
- [EBU loudness R128](https://tech.ebu.ch/publications/r128) và [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html): xác minh đo loudness và filter capability; silencedetect chỉ gợi ý interval theo âm lượng, không hiểu lời; silenceremove không được áp thẳng vào một audio track rồi bỏ qua video mapping.

Nguồn trên là điểm bắt đầu, không giới hạn nghiên cứu.

- Pinterest vẫn chính cho visual discovery; motion/audio cần nghe/xem nguồn thật, standards và tool docs phải đối chiếu kỹ thuật.
- Không tự tải/cài tool, model ASR, plugin hoặc upload media ngoài quyền.
- Probe backend, language, timestamp accuracy, adapter, renderer và license; thiếu capability thì BLOCKED hoặc route thay thế có phê duyệt.
- Lưu knowledge refs theo 17; không promote từ việc đọc docs.

<!-- VPM:/SRC -->
