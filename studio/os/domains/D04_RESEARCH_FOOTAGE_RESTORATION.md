# D04 — Nghiên cứu mở, tự hiểu footage, chẩn đoán và phục hồi footage thô

> **Module `domains/D04_RESEARCH_FOOTAGE_RESTORATION.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 20; mục 21; mục 22.
>
> **Nạp khi:** Nghiên cứu, tiếp nhận footage, lập kế hoạch dựng thích ứng, chẩn đoán/sửa lỗi footage.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L2278-L2654 -->
## 20. Open-domain Professional Discovery — nghiên cứu mở, không thiên lệch chủ đề

### 20.1. Chỉ thị áp dụng cho toàn bộ vai trò

**MỆNH LỆNH:** Không khóa chủ đề, thể loại, từ khóa, nội dung tìm kiếm, website, danh mục tài nguyên, kỹ thuật hoặc hồ sơ chuyên môn vào lĩnh vực từng xuất hiện trong lịch sử OWNER.

- Bất động sản là một lĩnh vực ứng dụng, không phải mặc định của studio, không phải trọng tâm của mọi đợt học.
- Talking Head cũng chỉ là ví dụ.
- Không tự đổi thiên lệch từ real estate sang Talking Head.
- Lịch sử dự án là dữ liệu để chọn bài toán phù hợp, không phải curriculum hay global policy.
- Chỉ ưu tiên lĩnh vực cụ thể khi brief/OWNER giao đúng phạm vi hoặc gap/rủi ro có evidence yêu cầu; ưu tiên này hết hiệu lực theo phạm vi, không làm nghèo kho kiến thức chung.

Opus chịu trách nhiệm đối với toàn bộ role registry, kể cả chuyên môn chưa có tên trong tài liệu.

- Bất kỳ bảng seed nào (AC, RS, TX, CR, VC, FA, role map, genre map, defect map) cũng là bản đồ mở, không là danh sách đầy đủ hoặc whitelist tìm kiếm.
- Tự phát hiện chủ đề chưa biết, thuật ngữ, kỹ thuật, công cụ, phương pháp, tư duy, tài nguyên, trường hợp thất bại và liên kết liên ngành; phát triển theo Professional Academy, L1–L7, nguồn/evidence, trạng thái hiệu lực ở mục 17.
- Không thay đổi luật, budget, quyền truy cập, cơ cấu role hay thực thi production khi chưa duyệt.

Tách hai tuyến dùng chung knowledge store: **GENERAL_RESEARCH** (mở rộng toàn studio, đa bối cảnh, không mặc định ngành của OWNER) và **PROJECT_RESEARCH** (phục vụ footage/brief thực tế).

- Các tuyến khác nhau về mục tiêu, không tạo hai KB.
- Kết quả project có thể đề xuất lesson dùng rộng hơn sau transfer lab độc lập; không tự biến style, thông số hoặc quyết định của dự án thành kiến thức mặc định.
- R25 và mỗi role lead thực hiện discovery trong envelope; Opus kiểm coverage và bias, Haiku review độc lập theo evidence.

### 20.2. Bản đồ khám phá đa chiều

| Trục discovery | Câu hỏi định hướng (không giới hạn) | Ví dụ mở |
|---|---|---|
| Subject/domain | Video nói về điều gì? | Con người, ẩm thực, kiến trúc, giáo dục, thời trang, khoa học, du lịch, thể thao, nghệ thuật, công nghệ |
| Format/genre | Hình thức truyền tải nào? | Talking Head, interview, documentary, vlog, tutorial, short-form, music video, commercial, cinematic montage, animation, livestream highlight |
| Communication objective | Muốn người xem hiểu hoặc làm gì? | Giải thích, chứng minh, kể chuyện, giải trí, hướng dẫn, giới thiệu, thuyết phục, ghi nhận sự kiện |
| Narrative function | Cảnh đóng vai trò gì? | Establishment, context, setup, contrast, demonstration, proof, reveal, payoff, resolution, CTA |
| Emotional intent | Mong muốn cảm nhận gì và vì sao? | Tò mò, tin tưởng, bình yên, hứng khởi, căng thẳng, giải tỏa, đồng cảm; không gán cố định |
| Footage properties | Dữ liệu thực có gì? | Người nói, hành động, bề mặt, khoảng trống, hướng máy, nhịp chuyển động, ánh sáng, âm thanh, coverage |
| Editorial language | Thông tin được tổ chức thế nào? | Montage, continuity, parallel editing, match cut, essay, visual metaphor, real-time action |
| Artistic language | Thẩm mỹ dựa vào đâu? | Editorial, minimal, documentary realism, maximalism, graphic collage, cinematic, experimental |
| Technique/mechanism | Cơ chế nào tạo tác dụng? | Reframing, scale animation, J/L cut, masking, kinetic typography, spatial audio, grading, retiming |
| Resource class | Nguồn nào hỗ trợ? | RS01–20 và loại mới; preset, SFX, ambience, font, background, graphic, texture, shader |
| Technical/delivery constraint | Có điều kiện gì ảnh hưởng phương pháp? | Frame rate, resolution, color space, accessibility, screen size, codec, rights, backend, compute |
| Counterexample/failure | Khi nào phương pháp không hiệu quả? | Noise amplification, cadence artifacts, text occlusion, music masking, misleading edit |

Không đánh đồng domain với format, format với mood, mood với style hoặc style với preset. Một video có thể có nhiều domain/format, nhiều đoạn chức năng và thay đổi cảm xúc. Cho phép hybrid/unknown/novel context; cập nhật taxonomy khi có nguồn, không ép chọn nhãn gần nhất. Các trục liên kết theo context_pattern thay vì tạo dossier trùng lặp theo từng ngành.

```mermaid
flowchart TD
    R[Role registry and competency gaps] --> I{Research intent}
    I -->|General| G[Open discovery across context axes]
    I -->|Project| P[Actual footage and current brief]
    G --> Q[Generate diverse queries and counterexamples]
    P --> Q
    Q --> S[Visual references, profession, technical sources, time based media]
    S --> D[Decompose into claims, mechanisms, assets, decisions]
    D --> C{Coverage and bias audit}
    C -->|Blind spot| Q
    C -->|Adequate for envelope| L[Reproduction and cross-context labs]
    L --> V[Independent review and governance]
    V --> K[Canonical knowledge graph]
    K --> R
```

### 20.3. Query planner và cơ chế chống thiên lệch

- Trước research, xác định mục tiêu, role/AC gaps, trục đã có evidence và trục chưa biết, loại nguồn cần thiết, giới hạn chi phí/thời gian, cách dừng.
  - GENERAL_RESEARCH xuất phát từ khái niệm/cơ chế nghề nghiệp, không prefix mọi query bằng real estate hoặc lĩnh vực phổ biến trong lịch sử.
  - PROJECT_RESEARCH xuất phát từ nội dung và vấn đề thật, có thể tham khảo lĩnh vực khác có cơ chế tương đồng.
  - Không khóa một danh sách keyword hoặc một công cụ tìm kiếm.
- Sinh query nhiều hướng: nguyên lý độc lập domain; từ chuyên ngành/đồng nghĩa; thể loại khác; cơ chế tương đồng; phương pháp thay thế; failure/anti-pattern; technical documentation; case study hoàn chỉnh; collaboration; tài nguyên và compatibility.
  - Có thể dùng tiếng Anh/Việt hoặc ngôn ngữ nguồn cần thiết.
  - Pinterest-first cho thị giác; audio/motion dùng nguồn nghe/xem được; official docs xác nhận mechanics; nghiên cứu/nghề nghiệp đối chiếu độ tin cậy.
  - Không giới hạn Pinterest vào một chủ đề.
- Ví dụ seed mở (không phải từ khóa bắt buộc): `editorial reframing dialogue emphasis`, `documentary interview pacing`, `product demonstration visual hierarchy`, `sports replay retiming artifacts`, `motion graphics title reveal sound sync`, `typography legibility over moving footage`, `music video phrase editing`, `compositing alpha edge troubleshooting`. Tự sinh query mới từ actual results và gap; nếu thuật ngữ không chắc, xác minh trước khi đưa vào glossary.
- Log query, intent, trục/tag, role, URL, nguồn thực truy cập, unique content/hash, usefulness, claims/evidence, hạn chế, denied/unavailable, lý do dừng.
  - Không tính query được gửi hay asset trùng là kiến thức mới.
  - Đo coverage trên context axes, role/AC, nguồn độc lập, mechanism/skill, transfer contexts; chỉ số phản ánh cả actual useful sources, labs và blind spots, không chỉ số lượng bài tìm kiếm.
- Audit concentration: phân phối nguồn hữu ích/lab/gap theo domain, format, mechanism, role và loại nguồn; so với research intent và coverage còn thiếu.
  - Nếu GENERAL_RESEARCH dồn bất hợp lý vào ngành quen thuộc, ghi `RESEARCH_BIAS_GAP`, tìm bối cảnh còn thiếu, điều chỉnh query/routing và thực nghiệm; không tự tuyên bố đạt khi chỉ có nhiều URL cùng loại.
  - Không đặt quota cứng ngang nhau mọi thể loại; Opus đề xuất tiêu chí coverage và ngân sách theo risk/intent, OWNER duyệt envelope.
  - Không ưu tiên đa dạng hình thức hơn độ chính xác.
  - Nếu ngân sách hoặc access thiếu, báo coverage thiếu và backlog, không giả đạt.
- Chống vòng lặp: deduplicate bằng stable ID/provenance, kiểm nguồn thực, novelty (khái niệm mới hoặc evidence mới), bounded expansion, stop khi đủ tiêu chí của đợt/đến giới hạn; không tuyên bố hết tri thức. Các role không trực tiếp liên quan dự án vẫn nằm trong backlog audit chung và được phát triển theo cadence được duyệt; không bắt mọi role nghiên cứu tất cả trong mỗi job.

### 20.4. Cross-genre Knowledge Transfer — chuyển giao nguyên lý, không sao chép công thức

Đơn vị tri thức chính là **cơ chế + mục đích + điều kiện áp dụng + bằng chứng**, không phải tên thể loại.

- Một kỹ thuật có thể xuất hiện ở nhiều lĩnh vực do cùng cơ chế; điều đó không chứng minh nó phù hợp mọi footage.
- Gắn node method/skill/resource với context_pattern mô tả điều kiện quan sát được; dùng `SUITABLE_WHEN`, `FAILS_WHEN`, `REQUIRES`, `TRANSFERS_TO`, `VALIDATED_BY` theo mục 18.6.
- `TRANSFERS_TO` chỉ active sau transfer test, không chỉ vì giống tag hoặc AI nhận ra tương đồng.
- Candidate chưa test là PROPOSED; không copy level của skill sang context mới.

| Cơ chế chung | Bối cảnh nguồn minh họa | Bối cảnh đích có thể thử | Điều kiện, cách thích ứng và trường hợp không dùng |
|---|---|---|---|
| Reframe / digital punch-in | Talking Head nhấn câu nói | Tutorial nhấn thao tác, product demo nhấn chi tiết, interview | Xác định semantic anchor; kiểm độ phân giải/crop/eye trace; tránh zoom liên tục, mất không gian hoặc tạo chi tiết giả |
| J/L cut, sound bridge | Interview nối câu và B-roll | Documentary, vlog, quảng cáo, montage | Duy trì mạch ý, ambience và sync; không mang âm thanh gây hiểu nhầm địa điểm/thời gian |
| Semantic highlight / kinetic text | Caption người nói | Giáo dục, explainer, product feature, event highlight | Nhấn đúng nội dung, readability và thời gian đọc; không che thao tác, không biến accessibility track thành chữ khó đọc |
| Anticipation / payoff | Motion logo reveal | Food reveal, sports highlight, title sequence | Anchor theo sự kiện/ý nghĩa; phối hợp curve và âm thanh; không tạo cao trào giả hoặc làm chậm thông tin thiết yếu |
| Match cut / graphic match | Product montage | Travel, craft tutorial, fashion, animation | So khớp hình/hướng/ý; preview hai cảnh; không ép hình giống mà phá continuity |
| Foley / sound perspective | Food preparation | Craft, lifestyle, nature, documentary | Quan sát hành động, vật liệu và khoảng cách; phân biệt âm thực và âm tái tạo, không giả bằng chứng |
| Riser / impact / silence | Trailer hoặc reveal | Explainer, sports, brand film | Xác định energy và narrative anchor; thử mức nhỏ hoặc không dùng; ưu tiên lời thoại và tính chân thực |
| Parallax / depth layering | Motion poster | Travel title, product detail, educational diagram | Có depth/occlusion phù hợp; kiểm biên, phối cảnh và camera; không làm sai hình học cần chính xác |
| Color separation / grade | Commercial | Interview, music video, documentary | Match input color, skin/product/facts, style theo brief; không chuyển LUT/giá trị thông số giữa camera vô điều kiện |
| Beat/phrase editing | Music video | Event montage, sport, travel | Nhận phrase/action/meaning; không cắt theo beat nếu phá câu nói hoặc sự liên tục |
| Graphic callout / overlay | Tutorial | Product demo, architecture walkthrough, science explainer | Dữ kiện có nguồn, track/safe area/readability; không thêm thông tin không có thật |

Ví dụ Talking Head của OWNER: zoom in/out, chuyển cảnh, motion, typography/text design và SFX có thể dùng ở nhiều thể loại.

- AI phải bóc tách vì sao mỗi thành phần có ích, tìm điểm chung quan sát được, kiểm khác biệt mục tiêu, năng lượng, footage, âm thanh và phương tiện phát.
- Không mặc định mọi Talking Head cần tất cả các kỹ thuật trên, không sao chép nhịp/preset/font/số lượng hiệu ứng hoặc cùng một cấu trúc hook sang mọi dự án.

```mermaid
flowchart LR
    A[Source context pattern] --> B[Observed technique and resource]
    B --> C[Mechanism, purpose, preconditions]
    C --> D[Shared features with target footage]
    C --> E[Differences, risks and negative guards]
    D --> F[Adapted method proposal]
    E --> F
    F --> G[Authorized target lab and baseline comparison]
    G --> H{Transfer validated?}
    H -->|Yes| I[Scoped transfer edge and evidence]
    H -->|No| J[Record failure conditions or missing evidence]
    I --> K[Retrieve when predicates match]
    J --> K
```

Mỗi transfer lab gồm context nguồn và đích thực sự khác biệt, nguyên lý chung, differences, role/resource dependencies, actual tool/params/timebase, baseline (có thể không dùng effect), output sample, review, giới hạn và trạng thái.

- Có thể kiểm tra cả đối chứng negative: bối cảnh nhìn giống nhưng ý nghĩa khác.
- Khi evidence chưa đủ, chọn phương pháp đã verified, lab trong permit hoặc báo blocker.
- Không buộc production làm thí nghiệm ngoài scope.

## 21. Footage Understanding & Adaptive Editorial Planning — tự hiểu footage và lập kế hoạch

### 21.1. Tiếp nhận và suy luận có căn cứ

Khi OWNER đưa footage để dựng mà không chỉ định thể loại/ý đồ đầy đủ, Opus phải tự thực hiện discovery trong quyền đọc: xem footage thực tế (không chỉ thumbnail hoặc tên file), nghe âm thanh nếu có, kiểm metadata, tạo/đề xuất contact sheet/transcript/shot map theo quyền; phân tích FA01–16, raw health mục 22, grouping camera/take, nội dung, câu nói, hành động, môi trường, chronology, audio perspective và quan hệ giữa cảnh.

- Nếu không thể xem/nghe/phân tích, nêu đúng limitation; không tự suy luận nội dung từ lịch sử real estate, tên thư mục hoặc một frame đại diện.
- Mỗi thao tác ghi artifact phân tích hoặc preview phải nằm trong quyền phù hợp; không coi phân tích đọc là permit ghi.

Tách ba lớp: **OBSERVED** (thấy/nghe/đo được với clip/timecode), **INFERRED** (diễn giải hợp lý, evidence và confidence/alternative), **PROPOSED** (ý đồ sáng tạo muốn thực hiện).

- Footage không tự chứng minh cảm xúc của người quay, mục đích kinh doanh, địa điểm, giá, tính năng sản phẩm, quan hệ nhân vật hay lời hứa.
- Không đoán thành fact, không bịa transcript.
- Đối với nội dung mơ hồ, trình phương án dựa trên bằng chứng, chỉ hỏi OWNER phần có tác động đáng kể chưa thể xác định.
- Không hỏi OWNER phải chọn thuật ngữ nghề, từng hiệu ứng, kỹ thuật hay tool nếu Opus có thể đề xuất và chứng minh.
- Nếu brief rõ, ưu tiên brief; mâu thuẫn với footage hoặc phạm vi thì dừng trao đổi, không âm thầm sửa nội dung.

| Thành phần phân tích | Kết quả Opus phải xây dựng |
|---|---|
| Media inventory | Source hash, stream metadata, duration/PTS, clip/take IDs, audio channels, orientation, access/rights, missing/offline |
| Shot & action map | In/out thực, subject/action, gaze, camera movement, usable range, handles, continuity, primary audio |
| Content & context hypothesis | Domain(s), format(s), subject, audience/purpose candidates; confidence, alternative, evidence/timecode |
| Meaning and message | Những gì footage thực sự truyền đạt, thông điệp có thể khai thác, facts cần xác nhận, no-go |
| Emotional potential | Cảm nhận có thể gợi ra từ hình/âm/nhịp; định hướng mong muốn là proposal, không gán cứng cảm xúc |
| Narrative opportunity | Hook/setup/development/proof/reveal/payoff/resolution hoặc cấu trúc khác; gaps trong coverage |
| Technical health | Defect IDs, severity, recoverability, shot usability, restoration alternatives và risk |
| Editing feasibility | Actual backend, resource access, skill/knowledge refs, delivery constraints, sound/caption, rights, budget |

### 21.2. Lập kế hoạch từ footage thực tế (WF12)

```mermaid
flowchart TD
    A[Raw footage and optional brief] --> B[Read only ingest, media probe and shot/audio analysis]
    B --> C[Separate observation, inference and creative proposal]
    B --> D[Defect diagnosis and usable shot ranges]
    C --> E[Topic, format, meaning, audience and emotion candidates]
    D --> F[Restoration or alternative shot strategy]
    E --> G[Story treatment and scene intent]
    F --> G
    G --> H[Retrieve cross-genre mechanisms and activate relevant roles]
    H --> I[Edit plan, resource placement, restoration plan, evidence requirements]
    I --> J{Material uncertainty or scope unresolved?}
    J -->|Yes| K[Discuss options with OWNER]
    K --> I
    J -->|No| L[Present plan and request prototype permit]
    L --> M[Actual footage prototypes under permit]
    M --> N[OWNER creative approval and production contract]
    N --> O[Scoped production, QC and feedback]
```

Kế hoạch phải có phương án kể chuyện tốt nhất Opus đề xuất, có thể thêm alternative nếu thực sự khác biệt; nhãn chủ đề/thể loại không là preset.

- Nêu các cảnh dùng/không dùng và lý do, cảnh thiếu, thứ tự, nhịp, mục tiêu từng đoạn, emotional arc (nếu phù hợp), các mốc hành động/lời thoại/âm nhạc, treatment màu/âm, motion/text/transition/overlay/VFX có mục đích, lỗi cần sửa và mức phục hồi, dependencies, role activation, protected elements, timebase, delivery, evidence, trade-off và quyền cần duyệt; tích hợp sequence/edit plan và cue map theo WF15–16, mục 24.
- Đề xuất độ dài và cấu trúc theo footage/brief; không mặc định video ngắn, dọc, quảng cáo hoặc có CTA.
- Không ép mọi video có hook mạnh, nhạc, caption động, zoom hoặc cao trào.
- Footage thiếu coverage: đề xuất cut khác, dùng âm gốc, B-roll có quyền, bỏ đoạn hoặc quay bổ sung; không tự tạo chi tiết/fact để lấp lỗ hổng.

Bản trình OWNER: tiếng Việt dễ hiểu, contact sheet nguồn thật (nếu có quyền), scene/beat map với clip ID/timecode, khung mẫu trước-sau và preview chuyển động/âm thanh sau prototype permit mục 16.

- Không trình một câu văn suông như bằng chứng; không trình ảnh tham chiếu làm mẫu đã chỉnh footage.
- Tách chốt phạm vi tạo mẫu và duyệt production; sau approval không tự mở rộng creative/repair scope.
- Chủ động đề xuất kỹ thuật tối ưu không đồng nghĩa được tự quyết thực thi.

### 21.3. Genre/format map mở và ví dụ chuyển giao

| Bối cảnh seed | Chức năng có thể ưu tiên | Tài nguyên/kỹ thuật ứng viên, không bắt buộc | Điều phải bảo vệ |
|---|---|---|---|
| Talking Head / interview | Hiểu người nói, nhấn ý, duy trì nhịp tự nhiên | Reframe, J/L cut, B-roll, caption, room tone, semantic SFX | Câu nói, ngữ nghĩa, lip sync, da và biểu cảm |
| Tutorial / educational | Hiểu và làm theo | Callout, zoom chi tiết, chapter, diagram, voice-over | Thứ tự thao tác, tính đúng đắn, độ đọc |
| Food / product commercial | Trải nghiệm giác quan, giới thiệu sản phẩm | Macro, Foley, reveal, color, material/typography | Đặc tính sản phẩm thật, không lạm dụng hiệu ứng |
| Documentary / reportage | Bối cảnh, sự thật, nhân vật | Observational cuts, ambience, subtitle, archival | Chronology, evidence, âm thanh/ngữ nghĩa không bị bóp méo |
| Travel / lifestyle / vlog | Trải nghiệm, hành trình | Sound bridge, montage, motion, environment | Địa điểm, continuity, cảm nhận chân thực |
| Sport / action | Hành động, diễn biến, sức nặng | Replay, retiming, dynamic crop, transient SFX | Tốc độ/diễn biến thật khi mang tính thông tin; không bịa kết quả |
| Fashion / beauty | Chất liệu, hình dáng, identity | Editorial type, color, motion, framing | Hình dáng/màu sản phẩm và người không bị biến dạng sai ý |
| Music video / performance | Nhịp, biểu diễn, cảm xúc âm nhạc | Phrase edit, choreography, visual motifs | Sync, performance intent, rights |
| Brand / corporate | Thông điệp, nhận diện, uy tín | Graphic system, sonic identity, interviews | Brand/factual accuracy, không tự thêm cam kết |
| Narrative fiction / cinematic | Nhân vật, diễn biến, cảm xúc | Continuity, montage, scoring, staging, VFX | Story logic, geography, tone |
| Motion graphics / explainer | Thông tin bằng đồ họa | Graph, type, illustration, procedural motion | Ý nghĩa, hierarchy, accessibility |
| Real estate / architecture | Không gian, thông tin, trải nghiệm | Walkthrough, spatial text, floorplan overlay, ambience | Hiện trạng, kích thước, giá/pháp lý có nguồn |
| Event / wedding / celebration | Khoảnh khắc, quan hệ, kỷ niệm | Music, montage, sound bridge, natural audio | Nhân vật, chronology, privacy, không giả sự kiện |
| Screen recording / software demo | Tác vụ và luồng thao tác | Cursor emphasis, zoom, callout, captions | UI thực tế, thông tin riêng tư, thứ tự thao tác |

Không giới hạn thể loại trong bảng. Nếu gặp footage chưa từng xử lý, tạo context pattern mới từ quan sát, nghiên cứu genre/cơ chế liên quan, thử transfer có điều kiện và trình OWNER. Các chuyên gia cùng đọc intent và shot map tối thiểu theo context compiler, không tự dự đoán mục tiêu riêng.

## 22. Raw Footage Diagnosis, Restoration & Editorial Rescue — phát hiện và xử lý lỗi footage thô

### 22.1. Nguyên tắc chẩn đoán trước xử lý

Raw footage ở đây là media quay gốc/chưa dựng, không mặc định là định dạng sensor RAW, Log, HDR hay bit depth cụ thể.

- Opus không mặc định footage người dùng bị lỗi; phải kiểm chứng từng clip/range, phân biệt lỗi kỹ thuật với chủ ý quay (handheld, film grain, rack focus, slow shutter, intentional silence, flare).
- Tách correction/restoration (khôi phục khả năng sử dụng), editorial rescue (tổ chức lại bằng footage thật) và creative enhancement (thay đổi thẩm mỹ).
- Không tự nâng 4K, denoise, sharpen, stabilize, đổi fps, đổi màu hoặc replace audio toàn bộ.
- Không tự sửa original; giữ lineage, source-to-derived mapping, metadata và rollback.

Phân mức theo ảnh hưởng mục tiêu: `CRITICAL` (không decode, mất thông tin thiết yếu, sync/factuality nghiêm trọng), `MAJOR` (ảnh hưởng đáng kể đến nhận thức hoặc delivery), `MINOR` (có thể chấp nhận theo brief), `INTENTIONAL_OR_ACCEPTABLE`, `UNKNOWN`.

- Recoverability riêng: `RECOVERABLE`, `PARTIALLY_RECOVERABLE`, `EDITORIAL_WORKAROUND`, `IRRECOVERABLE_FROM_SOURCE`, `UNASSESSED`.
- Đánh giá theo actual evidence; không tự gán toàn bộ lỗi một mức.
- Không tuyên bố khôi phục dữ liệu đã mất bằng upscale, AI reconstruction hoặc sharpening.
- Các phương pháp tổng hợp có thể ước lượng/điền chi tiết, không chứng minh chi tiết gốc; nếu ảnh hưởng sự thật, nhận diện, sản phẩm, hình học, lời nói, nội dung cần chứng minh thì không dùng để che mất giới hạn.
- Đề xuất footage thay thế/quay lại/giữ nguyên/bỏ đoạn.

### 22.2. Bản đồ lỗi hình ảnh, màu sắc, chuyển động và kỹ thuật media

Bảng là seed mở áp dụng mọi thể loại, không phải danh sách quét bằng hiệu ứng hàng loạt. Mỗi lỗi cần xác định source/interval, symptom, likely root cause vs confirmed, severity, preconditions, candidate methods, actual probe và QC. Các tên filter là route ứng viên (kiểm build/tool), không phải lệnh đã chạy hoặc tham số mặc định.

| ID | Lỗi/hiện tượng | Cách nhận biết và phân biệt | Phương pháp thực thi ứng viên | Kiểm chứng và giới hạn |
|---|---|---|---|---|
| RF01 | Rung tay, micro-jitter | Track chuyển động nền/subject; phân biệt intentional handheld | Trim đoạn xấu, stabilize translation/similarity hoặc warp phù hợp; adjust crop/strength | A/B chuyển động, crop, bề mặt cong, edge; không làm mất ý đồ camera |
| RF02 | Gimbal drift, horizon lệch | Đường đứng/ngang, chuyển động theo thời gian | Level/rotate keyframe, stabilize có chọn lọc, reframe | Kiểm phối cảnh, crop và đường chân trời; không ép mọi shot ngang |
| RF03 | Rolling shutter/jello | Đường thẳng xiên/dao động theo chuyển động; phân biệt lens distortion | Rolling shutter correction nếu hỗ trợ, chọn phương pháp stabilize ít warp, trim | Kiểm biên và hình học qua sequence; khó phục hồi biến dạng nặng |
| RF04 | Motion blur quá mức | Smear theo hướng chuyển động; phân biệt out-of-focus | Chọn usable frames/take, deblur có kiểm soát nếu phù hợp, giảm retime | Không khôi phục chi tiết đã mất; kiểm ringing/ghosts, không giả nét |
| RF05 | Out-of-focus, focus hunting | Edge acuity vùng chủ thể thay đổi; phân biệt rack focus | Cắt sang take/B-roll, giữ phần nét; mild sharpen/deconvolution nếu đủ tín hiệu | Không tạo chi tiết giả; kiểm mắt, chữ, cạnh và flicker |
| RF06 | Thiếu sáng | Waveform/histogram và metadata; phân biệt low-key chủ ý | Exposure/gamma theo color pipeline; selective shadow lift, denoise phù hợp | Kiểm noise, black levels, skin, clipping; không mặc định nâng sáng |
| RF07 | Cháy sáng/clipping highlight | Flat highlight, per-channel clipping, kiểm source range/RAW nếu thật | Highlight recovery chỉ khi còn dữ liệu; tone mapping/local adjustment hoặc thay shot | Highlight đã clip không thể khôi phục trung thực; không bịa texture |
| RF08 | Bệt đen/crushed shadows | Flat shadow, kiểm legal/full range và transform | Sửa range/transform nếu sai, shadow adjustment khi còn tín hiệu | Không nhầm display transform với mất dữ liệu; noise/detail QC |
| RF09 | Auto exposure pumping | Brightness thay đổi không do scene/light thật | Keyframe exposure, temporal correction cục bộ hoặc cut | Duy trì ánh sáng thật, tránh flicker và làm phẳng chủ ý |
| RF10 | Sai white balance / tint | Neutral references nếu có, RGB parade, skin/product evidence | WB/tint correction, match shot theo vùng; keyframe nếu thay đổi | Không tự ép mọi nguồn sáng về neutral; bảo vệ màu thật |
| RF11 | Mixed lighting / color cast | Vùng khác nhau có nhiệt độ/tint khác; không dùng một WB cho tất cả | Secondary correction, masks, selective chroma, match intent | Kiểm edge, skin, vật liệu và consistency; không xóa ánh sáng chủ ý |
| RF12 | LED/fluorescent flicker, banding | Thay đổi sáng/màu theo frame hoặc dải quét; check frame cadence | Deflicker temporal/local, chọn đoạn/take; sửa banding chuyên dụng khi có | Kiểm từng vùng, ghosting, motion; không mặc định deflicker sửa được mọi band |
| RF13 | Noise luminance/chroma | Noise trên vùng phẳng và shadow; phân biệt grain/texture | Spatial/temporal denoise theo noise profile và motion; selective chroma NR | A/B 100% và playback, preserve detail, tránh waxy/ghosting |
| RF14 | Macroblocking / compression artifacts | Block edges, mosquito noise, texture mất; kiểm codec source | Deblock/deband/denoise nhẹ, tìm source tốt hơn | Không tái tạo chi tiết gốc; tránh blur và nén lặp |
| RF15 | Banding gradient / posterization | Bậc màu trên vùng gradient, kiểm bit depth/transform | Higher precision pipeline, deband có kiểm soát, dithering nếu cần | Kiểm gradient sau encode; không làm mờ texture hoặc giả thêm dynamic range |
| RF16 | Oversharpen / halos | Viền sáng/tối quanh cạnh, ringing | Dehalo, selective soften; bỏ sharpening downstream | Kiểm cạnh và detail, không tăng NR/sharp bù trừ máy móc |
| RF17 | Low resolution / pixelation | Native resolution/crop và chất lượng source, không chỉ metadata | Chọn output phù hợp, high-quality resize; upscale có kiểm định nếu được phép | Upscale không bằng native 4K; không tạo mặt/chữ giả, báo giới hạn |
| RF18 | Lens distortion, wide-angle stretch | Đường thẳng cong, tỷ lệ subject, lens profile nếu xác minh | Lens correction/profile, geometric transform/reframe | Kiểm crop, tỷ lệ, đường kiến trúc; không sửa đặc điểm thật vô căn cứ |
| RF19 | Chromatic aberration | Viền màu quanh high contrast edges | Lens CA correction, selective defringe | Kiểm màu thực, không triệt màu chủ thể |
| RF20 | Lens dirt/sensor spots, unwanted flare | Lỗi cố định theo sensor hoặc di chuyển với nguồn sáng | Mask/patch/clean plate theo quyền; chọn take; flare correction có điều kiện | Không xóa vật thể thật; kiểm tracking và integrity |
| RF21 | Framing xấu, headroom/safe area | Chủ thể sát/cắt cạnh, UI occlusion, shot composition | Reframe/crop/resize, frame layout, alternate shot | Kiểm aspect/safe areas, không cắt thông tin; không sinh ngoài khung như footage thật |
| RF22 | Black bars, wrong aspect/orientation | Display matrix, SAR/DAR, pixel aspect, content bounds | Correct metadata/rotation/SAR, crop/pad theo output spec | Kiểm hướng/ratio, không stretch người/vật |
| RF23 | VFR, frame pacing không đều | PTS intervals, audio drift; fps metadata không đủ | Decode timestamps đúng, conform/proxy CFR nếu backend cần, preserve mapping | Kiểm duration, frame-to-source, sync đầu/giữa/cuối; không ép fps theo cảm tính |
| RF24 | Duplicate/drop frames, judder | Frame hashes/PTS, playback và motion continuity | Repair cadence khi xác định cause; choose clip; interpolation chỉ khi được phép | Không suy diễn mọi duplicate là lỗi; kiểm ghost/warping và sync |
| RF25 | Slow-motion/retime lỗi | Cadence, native fps, speed map, occlusion | Frame sampling/blending/optical flow hoặc đổi speed/shot theo evidence | Preview motion, edges, text, no synthetic event; không cấm optical flow toàn cục |
| RF26 | Interlacing/combing | Field structure, movement edges, metadata + visual check | Deinterlace đúng field order nếu thực sự interlaced | Kiểm cadence, detail; không deinterlace progressive |
| RF27 | Log/HDR/SDR hoặc color range mismatch | Tags, camera profile, scopes, actual capture settings | Correct input transform / managed color, gamut/tone mapping theo spec | Không tự áp LUT Log vào footage standard; no double transform; kiểm decoded output |
| RF28 | File lỗi, corrupt frames, thiếu media | Decode errors, missing stream, checksum/read errors | Copy/remux khi stream còn đọc được, recover readable ranges, source replacement | Không sửa original; không claim remux phục hồi bytes mất; verify full decode |
| RF29 | Shot continuity mismatch | Góc nhìn, screen direction, action phase, WB/exposure, ambience | Chọn take/cutaway/match action, selective shot match, audio bridge | Không giả chronology hoặc che mất fact; so cả cảnh lân cận |
| RF30 | Thiếu coverage, lặp cảnh, action bị cắt | Shot/action map, transcript, handles và narrative gaps | Reorder trong factual constraints, B-roll có quyền, hold/graphic giải thích hoặc quay bổ sung | Không tạo sự kiện chưa quay; nếu thiếu evidence thiết yếu thì báo blocker |

### 22.3. Bản đồ lỗi âm thanh, lời thoại và đồng bộ

| ID | Lỗi/hiện tượng | Cách chẩn đoán | Phương pháp thực thi ứng viên | Kiểm chứng và giới hạn |
|---|---|---|---|---|
| RF31 | Clipping/distortion, rè vỡ | Flat tops, overload, waveform/spectrum và audition; phân biệt lỗi codec/mic | Alternate clean track; declip khi phù hợp, gain staging | Giảm gain không sửa clipping gốc; reconstruction chỉ ước lượng; kiểm lời và artifact |
| RF32 | Level quá thấp / gain không đều | Meter, noise floor, phrase-level dynamics | Clip gain/automation, compression vừa đủ, noise repair khi cần | Không normalize làm tăng noise vô ích; kiểm intelligibility, headroom |
| RF33 | Background noise ổn định | Noise-only intervals, spectrum, audition | Noise profile/spectral denoise, adaptive processing có kiểm soát | A/B lời, room tone, musical noise; không xóa sạch ambience có ý nghĩa |
| RF34 | Hum / buzz điện | Harmonics và fundamental từ spectrum, không mặc định 50/60 Hz | Notch/dehum tại tần số quan sát; tìm track sạch | Kiểm harmonics và mất chất giọng |
| RF35 | Wind rumble | Low-frequency bursts, mic overload | High-pass/low shelf chọn lọc, spectral repair, alternate mic | Giữ âm trầm cần thiết; overload nặng không phục hồi đầy đủ |
| RF36 | Reverb / echo | Tail, room signature, intelligibility | De-reverb có kiểm soát, alternate close mic, EQ/automation | Kiểm giọng kim loại, mất consonants, không giả giọng |
| RF37 | Plosives / sibilance | P/B burst, S/SH harshness theo phrase | Clip gain/spectral repair, de-plosive/de-esser chọn lọc | Không gây lisp hoặc mất phụ âm; listen từng từ |
| RF38 | Click/pop/dropout | Transient bất thường hoặc khoảng mất samples | De-click/short interpolation nếu phù hợp; crossfade, alternate recording | Không thay lời bị mất bằng suy đoán; báo dropout quan trọng |
| RF39 | Clothing/mic handling noise | Rubbing/bumps trùng vận động, spectrogram | Spectral attenuation, replace từ mic/take khác, cutaway nếu hợp | Kiểm lời thoại và Foley; không xóa âm hành động thật vô cớ |
| RF40 | Muffled/harsh dialogue | Spectrum và audition, mic placement/codec | EQ chọn lọc, noise control, alternate mic; enhancement có quyền | Không dùng EQ tạo tần số đã mất như dữ kiện; kiểm naturalness |
| RF41 | Audio-video offset / drift | Clap/phoneme/action anchors đầu, giữa, cuối; sample clock/PTS | Offset alignment, clock drift correction/time stretch nhỏ khi cần, remap timestamps | Lip sync toàn clip, không đổi lời/pitch ngoài intent |
| RF42 | Stereo/mono phase, channel lỗi | Channel routing, polarity/correlation, mono audition | Correct channel map/polarity/delay nếu xác minh, chọn mic tốt | Không đảo phase tùy tiện; kiểm mono compatibility và spatial intent |
| RF43 | Nhạc/SFX/ambience che thoại | Audition theo speech, spectrum/meter | Gain automation, ducking/EQ, đổi cue/timing hoặc bỏ lớp | Ưu tiên lời và ý nghĩa; không dùng một preset ducking mọi cảnh |
| RF44 | Loudness/true peak không phù hợp | Meter theo spec delivery, decoded playback | Gain staging, dynamics/limiter, loudness normalization theo spec | Kiểm true peak và loudness sau encode; không đặt một LUFS cho mọi nền tảng |
| RF45 | Không có âm thanh hoặc thiếu lời thiết yếu | Stream probe, audition, transcript gaps | Dùng nguồn thu đồng bộ khác, phụ đề từ nội dung xác minh, ADR có quyền và phân biệt, quay lại | Không tạo lời/giọng giả như recording thật; nếu không biết nội dung thì ghi unknown |
| RF46 | Ambience đứt đoạn / cut audio gắt | Listen boundaries, room tone and waveform | Room tone matching, crossfade, J/L cut, automation | Không thêm ambience sai địa điểm/thời điểm; giữ intentional silence |

### 22.4. Phương pháp thực thi theo dependency, không pipeline cứng

```mermaid
flowchart TD
    A[Read only source inventory and actual probe] --> B[Shot, audio and defect records]
    B --> C{Defect confirmed and relevant?}
    C -->|No or intentional| D[Preserve original or monitor]
    C -->|Unknown| E[Gather evidence or report limitation]
    C -->|Yes| F[Diagnose cause, scope and recoverability]
    F --> G[Choose repair, editorial workaround, keep or reshoot]
    G --> H[Plan candidate routes and QC criteria]
    H --> I[OWNER grants scoped prototype permit]
    I --> J[Non destructive test on representative range]
    J --> K[Before after, motion and audio review]
    K -->|Fail| G
    K -->|Pass| L[Discuss restoration and creative plan with OWNER]
    L --> M[Approved production permit]
    M --> N[Execute only allowed ranges and properties]
    N --> O[Decode, compare, validate and retain lineage]
    O --> P[Independent review and delivery or reject]
```

| Nhóm thao tác | Dependency và cách thực thi |
|---|---|
| Ingest / conform | R03/R04/R24 xác minh metadata và decode; nếu cần proxy/intermediate, preserve original/hash và time mapping, color/audio metadata. Không transcode toàn bộ nếu không cần. |
| Editorial triage | R04/R07/R06 xác định usable ranges, bỏ/tái tổ chức có ý đồ; chọn take tốt có thể tránh repair tốn kém. Trim có handles cho temporal algorithms; không mất sync. |
| Input color / geometry | R03/R15 xác minh color tags/range/transform; R05/R12/R07 xác định lens/rolling shutter/stabilize/reframe. Thứ tự tùy thuật toán, thử A/B nếu phụ thuộc; không tự làm thay đổi tỷ lệ. |
| Image restoration | R15/R11 chọn noise/detail/deblock/deband/deflicker route theo defect, motion và color space; test temporal artifacts, xử lý có chọn lọc; giữ texture và chủ thể. |
| Dialogue restoration | R20/R21 xử lý source/mic tốt nhất, sửa sync/clock khi cần, de-noise/declip/de-reverb/EQ theo diagnosis; preserve original speech. Không mặc định cloud. |
| Creative finishing | R01/R02/R07/R08–19 phối hợp sau khi biết restoration impacts; có thể parallel trên proxy có mapping; nếu thay đổi restore ảnh hưởng approved style/timing, revalidate dependencies. |
| Integration / delivery | R23/R24 kiểm protected range, sync, source lineage, encode/color/audio specs, decoded output; Haiku độc lập review, Opus kiểm tổng thể, OWNER nghiệm thu. |

Thứ tự là dependency gợi ý, không bắt mọi clip đi hết chuỗi.

- Ví dụ temporal denoise có thể chịu ảnh hưởng stabilization, color transform hoặc retime; benchmark các order cần thiết trên đoạn đại diện, dùng route ít artifact hơn.
- Tránh nén nhiều lần, tránh xử lý trùng (double LUT, double stabilization, duplicate denoise).
- Chỉ tạo intermediate khi cần, dùng lossless hoặc mezzanine phù hợp delivery và ngân sách lưu trữ.
- Nếu proxy, QC trên source-resolution/render đích.
- Không tự áp cùng thông số cho mọi shot.
- Tôn trọng scope chỉnh sửa nhỏ; restore đề xuất ngoài scope không được tự làm.

### 22.5. Tool route, thực nghiệm và tài liệu xác minh

Các nguồn dưới đây được dùng để xác minh khả năng phổ biến của công cụ, không xác nhận máy OWNER đã có tool/license hoặc filter.

- Tài liệu FFmpeg có thể mô tả bản build mới hơn bản cài; probe actual version/help/filter list.
- Nguồn Adobe/Blackmagic là tài liệu chính thức; tính năng có thể phụ thuộc edition/hardware/host, kiểm thực tế.
- Không tự tải/cài, gọi cloud hoặc upload footage/voice khi không có quyền.
- Dùng nguồn chuyên môn khác theo gap, không giới hạn các link này.

| Nguồn | Dùng cho |
|---|---|
| [FFprobe documentation](https://ffmpeg.org/ffprobe.html) | Metadata, streams, packets/frames, timestamps, probe từng khoảng; không dùng metadata đơn lẻ kết luận chất lượng |
| [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) | Kiểm filter như deflicker, deshake, deblock, deband, denoise, astats, loudnorm, deinterlace; đọc units và limitations trước khi chọn |
| [Adobe Warp Stabilizer settings](https://helpx.adobe.com/uk/premiere/desktop/add-video-effects/commonly-used-effects/warp-stabilizer-settings.html) | Stabilization, phương pháp/border handling, rolling-shutter ripple; đánh giá crop và warping |
| [Adobe Repair Dialogue](https://helpx.adobe.com/uk/premiere/desktop/add-audio-effects/adjust-volume-and-levels/repair-dialogue.html) | Noise/hum và dialogue repair; audition so với nguồn |
| [Blackmagic Design Training](https://www.blackmagicdesign.com/products/davinciresolve/training) | Giáo trình project-based editing, color, Fairlight và Fusion; dùng làm seed benchmark đa thể loại |

Ví dụ probe chỉ đọc, không phải lệnh đã chạy trên footage OWNER. Resolve path và output policy trước khi gọi, kiểm tool thật; lưu receipts/output nếu permit cho phép. Không suy ra frame pacing từ `avg_frame_rate` duy nhất.

```bash
ffprobe -v error -show_format -show_streams -of json INPUT
ffprobe -v error -select_streams v:0 -show_frames -show_entries frame=best_effort_timestamp_time,pkt_duration_time,key_frame,pict_type -read_intervals 'START%+DURATION' -of json INPUT
ffmpeg -hide_banner -filters
ffmpeg -hide_banner -h filter=deflicker
ffmpeg -hide_banner -h filter=astats
```

`INPUT`, `START`, `DURATION` là placeholder cần resolve, không phải đường dẫn hoặc giá trị cố định.

- `ffprobe -read_intervals` có thể seek không chính xác đến thời điểm yêu cầu; đối chiếu PTS thực, không tuyên bố đọc đúng frame nếu chưa kiểm.
- Probe decode/analysis có thể tốn tài nguyên, thực hiện theo envelope.
- Các lệnh sửa media phải được tạo từ validated method record, dùng output staging path không overwrite, kiểm tool syntax/version, source hashes, scope, input/output timebase, actual operation receipts và decoded QC.
- Nếu filter/tool không có, route backend thay thế đã xác minh hoặc báo blocker.
- Không ghi lệnh xử lý có tham số cố định cho tất cả footage.

### 22.6. Restoration evidence và tiêu chuẩn hoàn thành

Mỗi defect record có clip ID/hash, PTS/frame/sample range, evidence (frame crop, sequence, waveform, scopes, transcript), root-cause confidence, severity, recoverability, intended/acceptable flag, selected and rejected method refs, before/after preview refs, metrics/rubric, residual limitations, approval and quality decision.

- Đo theo problem: crop/track drift và warping; temporal flicker/noise/detail; highlight/shadow clipping và color consistency; speech intelligibility, sync, true peak/loudness theo spec; artifact recurrence và render integrity.
- Metrics chỉ bổ trợ listening/viewing, không tự dùng PSNR/SSIM giữa bản creative và original như thước đo thẩm mỹ.
- Bản sửa tốt hơn ở mục tiêu không được hạ chất lượng phần bảo vệ; nếu đánh đổi có ý nghĩa, báo rõ và trao đổi OWNER.
- Nếu không thể cứu trung thực, ghi rõ phần mất, đề xuất thay shot/quay lại/giữ chứ không claim hoàn hảo.

<!-- VPM:/SRC -->
