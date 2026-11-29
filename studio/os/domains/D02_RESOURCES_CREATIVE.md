# D02 — Resource Intelligence; bản đồ TX, CR, VC và phối hợp liên ngành

> **Module `domains/D02_RESOURCES_CREATIVE.md`** của tài liệu canonical **VIDEO PRODUCTION MASTER — PROFESSIONAL STUDIO INTELLIGENCE & OPERATING SYSTEM**.
>
> **Gồm:** mục 14; mục 15.
>
> **Nạp khi:** Chọn/khai thác tài nguyên, typography/text effects, sáng tạo, compositing, phối hợp scene packet.
>
> Nội dung giữa các marker ẩn `VPM:SRC` là **nguyên văn** bản nguồn canonical (sha256 ghi trong `MANIFEST.json`). Số mục giữ nguyên, nên mọi tham chiếu "mục N" vẫn đúng; tra module chứa mục N tại [`00_INDEX.md`](../00_INDEX.md). Các khối **[Chuyển vị trí]** và **[Ngữ cảnh]** là ghi chú định tuyến, không phải quy tắc mới.

<!-- VPM:SRC L957-L1364 -->
## 14. Resource Intelligence — bản đồ tài nguyên, ngôn ngữ sử dụng và giá trị nghệ thuật

### 14.1. Nguyên tắc sử dụng tối đa giá trị tài nguyên

Mọi tài nguyên, kỹ thuật và tri thức có giá trị đều đáng nghiên cứu, bảo tồn và khai thác trong điều kiện phù hợp.

- Không đánh đồng tận dụng tối đa với nhồi mọi asset vào timeline.
- Phân biệt asset đầu vào (font, footage, texture, âm thanh), template/preset (cấu hình/graph), công cụ/backend (renderer, plugin), kỹ thuật (keying, grading), kết quả (cảm xúc, ý nghĩa, sự liên tục).
- Một asset có thể thuộc nhiều nhóm, nhiều chức năng; lưu một ID/hash canonical và nhiều tag/edge.
- Không buộc phải sử dụng asset vừa học, không tự bịa khả năng plugin, không coi quyền sử dụng là quyền sửa/phân phối.
- Asset do OWNER xác nhận quyền sử dụng trong phạm vi cụ thể không hỏi lại; nếu cần quyền khác, xác minh riêng.
- Không copy reference-only vào sản phẩm.

### 14.2. Taxonomy tài nguyên toàn studio (RS01–RS20)

| ID | Danh mục và tài nguyên cần khám phá | Ý nghĩa/cách dùng, timing và phối hợp | Lead / QC |
|---|---|---|---|
| RS01 | Footage/B-roll, A-roll, cutaway, establishing, inserts, macro, slow motion | Tạo thông tin, hành động, không gian, continuity; chọn theo beat, handles, eye trace, âm gốc | R04/R07; shot map, factual integrity |
| RS02 | Stock, archive, photography, maps, illustrations, B-roll | Bổ sung ý nghĩa thiếu trong footage; xác minh bối cảnh, quyền, match shot; không dùng để giả hiện trạng | R25/R07; provenance, relevance |
| RS03 | Music/score, cues, stems, loops, motifs, stingers, underscore | Spotting theo câu nhạc, tension/release, âm lượng và dialogue space | R16–18/R21; audition, beat/phrase map |
| RS04 | SFX, impacts, whooshes, risers, sweeps, UI, texture | Đồng bộ transient hoặc peak có ý nghĩa với action, reveal hoặc chuyển cảnh; gain/EQ/fade | R19/R09/R21; waveform + listen |
| RS05 | Foley, footsteps, handling, cloth, liquid, contact | Tạo sự chân thực, texture, perspective; match bề mặt, chuyển động, khoảng cách | R19/R20; sync và naturalness |
| RS06 | Ambience, room tone, atmosphere, environmental bed, drones | Đặt không gian, nối cảnh, tạo chiều sâu; crossfade, continuity, silence | R19/R21; listen, no discontinuity |
| RS07 | Dialogue, voice-over, ADR, narration | Ưu tiên rõ lời, chính xác nội dung, bố trí theo meaning/phrase, ducking có mục đích | R06/R20/R21; transcript và intelligibility |
| RS08 | VFX, composites, particles, lens effects, masks, depth passes | Kể chuyện, sửa kỹ thuật hoặc biến đổi không gian; kiểm alpha/tracking/temporal | R10–12/R24; A/B, breakdown |
| RS09 | Motion graphics, shape, title, callout, infographic | Truyền thông tin và dẫn mắt; timing theo semantics, scale/graph và safe area | R02/R09/R13–14; hierarchy/readability |
| RS10 | Animation, keyframe, curves, rigs, expressions, procedural motion | Biểu đạt weight, character, direction, rhythm; matching action and audio | R08/R09/R11; curve + preview |
| RS11 | Cuts, dissolves, wipes, mask/whip/zoom/morph, sound bridge | Quan hệ giữa hai cảnh, time/space/idea; chọn dựa vào incoming/outgoing, handles | R07/R08/R19; boundary preview |
| RS12 | Fonts, typeface families, variable fonts, glyphs, custom lettering | Cá tính, độ đọc, hierarchy; kiểm locale, license, renderer, font pairing | R14/Font role; specimen, real shaping |
| RS13 | Typography, text styles, captions, text effects, kinetic text | Thông tin, semantic emphasis, emotion, foreground/occlusion; đúng speech/beat | R13/R14/R09/R12; transcript, motion QC |
| RS14 | Graphic elements, logo, shapes, icons, borders, lower thirds, cards | Dẫn hướng, nhận diện, thông số; grid/safe area, tránh clutter | R02/R14/R09; brand/legibility |
| RS15 | Overlays, light leaks, fog, film grain, bokeh, HUD, paper, matte | Không khí, texture, chiều sâu, thông tin; compositing order, opacity, blend | R10/R12/R15; edge/contrast/temporal |
| RS16 | Textures/materials, PBR maps, noise, displacement, paper, fabric, metal | Surface, tactile quality, shading, lettering, backgrounds; scale/mapping | R02/R11/R12; light/material match |
| RS17 | LUTs, color transforms, grading presets, film emulation | Transform/grade đúng input color space, bảo toàn skin/product/real estate fidelity | R15/R03/R24; scopes, color metadata |
| RS18 | Lighting, particles, HDRI, reflections, gobos, shadow overlays | Không khí, subject separation, environment integration; direction, exposure | R05/R12/R15; match light, contact shadow |
| RS19 | 3D models, rig, camera, materials, passes, depth | Không gian 2.5D/3D, product, animation; perspective, render passes, physical plausibility | R03/R09/R12/R24; camera/alpha/performance |
| RS20 | Presets, plugins, templates, scripts, expressions, shaders, project files | Năng lực triển khai, không phải mục tiêu nghệ thuật; inspect/probe/parameterize/test | R03/R11/R23; compatibility, rights, rollback |

Taxonomy mở rộng bắt buộc: background (solid/gradient/texture/video/procedural/3D), frame/layout, masks/mattes, segmentation, tracking, accessibility resources, brand kits, metadata, camera profiles, reference boards, proxy media, test fixtures, monitoring/audio tools, data/infographics. Không giới hạn ở 20 nhóm; bổ sung subcategory canonical hoặc loại mới nếu có bằng chứng nhu cầu, không đổi cấu trúc tùy ý.

### 14.3. Resource Knowledge Card — cấu hình hồ sơ tài nguyên

```yaml
resource_record:
  resource_id: REQUIRED
  category_ids: []
  subcategories: []
  canonical_asset_ref: REQUIRED
  hash: REQUIRED_FOR_LOCAL_ASSET
  source_id: REQUIRED
  rights_ref: REQUIRED_FOR_PRODUCTION
  asset_kind: media_or_font_or_template_or_plugin_or_procedural
  observed_properties: {}
  analysis_evidence_ids: []
  semantic_functions: []
  emotional_affordances: []
  context_preconditions: []
  unsuitable_conditions: []
  timing_anchors: []
  compatible_resource_ids: []
  related_method_ids: []
  processing_options: []
  parameter_semantics: {}
  backend_capability_ids: []
  risks_and_failure_ids: []
  alternative_use_cases: []
  test_and_preview_refs: []
  status: UNVERIFIED
  retrieval_tags: []
  last_verified_at: null
  recheck_triggers: []
```

Không suy đặc tính file từ tên hoặc mô tả bán hàng.

- Audio: nghe nếu có khả năng, waveform, envelope, attack/transient/tail, loudness, peak, spectrum, stereo, loop points; visual: xem representative frames, alpha, dimensions, fps, color tags, duration, texture/flicker; font: metadata/glyph coverage/shaping/specimen; preset/plugin: manifest/graph/parameter meaning, dependency, host capability và output thực.
- Không có công cụ để nghe/xem => giới hạn cụ thể, không giả perceptual review.
- Đo không thay trải nghiệm người xem.
- Mỗi resource record có cả cách dùng khác ngoài công dụng gốc và điều kiện không nên dùng.
- Ví dụ smoke có thể làm foreground, background, luma matte, reveal, texture, nhưng không mặc định smoke luôn phù hợp hoặc dùng làm matte nếu alpha/luminance không đạt.

### 14.4. Music, sound, Foley và mix — bản đồ chi tiết

- Music: cinematic score, ambient, underscore, piano, orchestral, electronic, jazz, lo-fi, hybrid, percussion, drone, motifs, stems/loops/stingers.
  - Học form, phrasing, beat/downbeat/offbeat, meter, tempo/BPM, harmony, melody, timbre, instrumentation, dynamics, build-up, breakdown, drop, climax, tension/release, counterpoint, leitmotif, arrangement, cue spotting, music editing/loop tails, rights.
  - Không gán cứng thể loại nhạc cho cảm xúc.
  - Đọc nhạc theo cấu trúc và ý đồ kể chuyện, không cắt cảnh vào mọi beat.
- Sound: diegetic/non-diegetic, on/off-screen, synchronous/asynchronous, perspective, sound bridge, auditory attention, psychoacoustics, frequency masking, sound motif, silence, negative space, acoustic continuity. Foley phải khớp bề mặt, khoảng cách, động tác, room response. Ambience duy trì không gian; silence có thể là lựa chọn tốt hơn lớp nhạc.
- Audio technique: envelope (attack/decay/sustain/release khi phù hợp), transient, spectrum, pitch/timbre, dynamic range, stereo/phase, gain staging, routing/bus, EQ, compression, sidechain/ducking, automation, de-essing, spectral repair, de-reverberation, plosive/clipping repair limits, crossfade, loudness/true peak, monitoring và delivery specs. Không dùng thông số dB cố định cho mọi dự án; đo theo mix/delivery, không phá lời thoại.

| Tài nguyên âm thanh | Chức năng thường gặp | Anchor và cách phối hợp | Tránh |
|---|---|---|---|
| Whoosh / swoosh / sweep | Tốc độ, hướng, chuyển động | Align peak/transient với motion/cut; bắt đầu sớm nếu có lead-in; fade theo tail | Đặt file start vào cut một cách máy móc |
| Riser / reverse FX | Kỳ vọng, lấy đà | Build trước reveal, kết vào payoff hoặc silence; phối music phrasing | Cảnh bình tĩnh không cần tension |
| Impact / hit / sub boom / braam | Nhấn sự kiện, trọng lượng, quy mô | Đồng bộ onset với visual anchor, giảm gain hoặc chọn layer phù hợp | Lấn dialogue, sub quá mức, mọi cut đều impact |
| Downlifter | Hạ năng lượng | Sau payoff hoặc transition, kiểm tail và scene tiếp | Gây smear hoặc kéo cảm xúc ngoài ý đồ |
| Tick / click / pop | Phản hồi ngắn, thông tin, nhịp | Chữ/icon/action hoặc UI; selective accents | Mỗi từ một pop gây mệt |
| Sparkle / texture / glitch | Chất liệu, ánh sáng, digital interruption | Phối text/effect phù hợp semantic, spectrum | Chỉ vì preset có sẵn |
| Foley / room tone / ambience | Chân thực, continuity, không gian | Đồng bộ action, perspective, crossfade; giữ âm thật nếu tốt | Lặp ambience không tự nhiên, giả âm thanh sai vật liệu |
| Music stems / stingers | Thay đổi density, cue end, payoff | Stem edit theo phrase, tạo khoảng thở, không lặp vô nghĩa | Cut giữa câu nhạc gây lỗi hoặc lấn lời |
| Silence / pause | Tập trung, mong đợi, khoảng thở | Có chủ đích trước/sau điểm quan trọng | Đột ngột mất room tone ngoài ý đồ |

Ví dụ kỹ thuật: file whoosh 1 giây giả định có peak tại 0,7 giây, để peak trùng anchor t=3 giây thì đặt start t=2,3 giây nếu đủ handle; phải đo peak/anchor thực và kiểm bằng tai.

- Không áp công thức này nếu mục đích là onset sync hoặc offset sáng tạo khác.
- Music/SFX/foley/dialogue có foreground/background hierarchy; R19 bàn với R18/R21 và R07, R09 trước khi chỉnh timing có phụ thuộc.
- Bản mix phải có audition bản trước/sau và kiểm playback thực theo scope.

### 14.5. Motion, Graph, VFX và chuyển cảnh — kỹ thuật và ý nghĩa

Motion: 12 nguyên lý animation (squash & stretch, anticipation, staging, straight ahead/pose-to-pose, follow through/overlapping action, slow in/out, arcs, secondary action, timing, exaggeration, solid drawing, appeal), shape language, choreography, physics, timing/spacing, value/speed graphs, Bézier handles, velocity, acceleration, jerk, spring/damping, overshoot/bounce, stagger, parallax, motion blur, push-in/pull-out, pan/tilt/dolly/orbit, freeze frame, slow motion, speed ramp, morph, procedural/expression và audio reactive.

- Linear có thể tạo đều đặn; ease mềm; overshoot tạo quán tính; anticipation chuẩn bị.
- Đây là affordance, không mapping cảm xúc bất biến.
- Kiểm graph endpoints, độ mượt/continuity, tốc độ đọc, motion artifacts, visual focus; retiming phải có policy audio sync và handles, optical flow không luôn tốt.

| Nhóm visual effect | Kỹ thuật/tài nguyên | Mục đích và giới hạn |
|---|---|---|
| Optics/light | Bloom, glow, flare, halation, light sweep, lens distortion | Dẫn hướng, mô phỏng ánh sáng; kiểm clipping, skin, direction, intensity |
| Texture/analog | Film grain, noise, film burn, light leaks, vignette | Texture, mood, temporal consistency; không che chi tiết quan trọng |
| Atmosphere | Dust, particles, rain, snow, fog, smoke, volumetric light | Chiều sâu và môi trường; match perspective/motion/light |
| Temporal | Time remap, echo/trails, freeze, optical flow | Tốc độ trải nghiệm; check occlusion, interpolation, frame cadence |
| Digital/distortion | Glitch, RGB split, displacement, turbulent/mesh warp, pixelation | Biến đổi hoặc biểu đạt gián đoạn; kiểm legibility, flicker, intensity |
| Composite | Mask, matte, roto, key, double exposure, reflection | Tổ chức không gian, kể chuyện bằng liên tưởng; edge/alpha/tracking/color QC |

Transition: hard cut, match/graphic match, cut on action, jump cut, J/L cut, cross dissolve, fade/dip, wipe, whip pan, zoom, masked transition, seamless/morph, flash, sound-led transition.

- Chọn theo quan hệ ý tưởng/thời gian/không gian, continuity, eye trace, incoming/outgoing motion, subject placement, light/color, screen direction, audio and handles.
- J-cut cho audio cảnh sau xuất hiện trước hình; L-cut giữ audio cảnh trước sau cut.
- Không bắt buộc chuyển động phức tạp, hard cut có thể là tốt nhất.
- Kiểm cả hai footage và continuity, không chỉ preview hiệu ứng riêng.
- Motion/transition/FX phải đối chiếu có và không có hiệu ứng (with/without); các effect cần precondition, intensity, duration, ordering, supported backend, cost, failure mode và A/B test.

### 14.6. Footage-centric analysis và resource placement

| ID | Chiều phân tích footage | Bằng chứng |
|---|---|---|
| FA01 | Visual content | Contact sheet, timestamp |
| FA02 | Subject recognition | Subject IDs/regions, confidence |
| FA03 | Action analysis | Action start/peak/end |
| FA04 | Motion direction | Screen direction, camera/subject path |
| FA05 | Motion energy | Velocity, cadence, change points |
| FA06 | Composition | Framing, negative space, hierarchy |
| FA07 | Lighting | Direction, contrast, exposure limits |
| FA08 | Color characteristics | Scopes/metadata, color context |
| FA09 | Spatial depth | Fore/mid/background, occlusion |
| FA10 | Visual saliency | Primary/secondary focal points |
| FA11 | Acoustic environment | Audio audition/waveform, dialogue, ambience |
| FA12 | Emotional potential | Interpretation grounded in shot/brief, not fact |
| FA13 | Semantic meaning | What is visible/said, context |
| FA14 | Narrative function | Setup, discovery, proof, payoff, connective tissue, CTA etc. |
| FA15 | Continuity | Prior/next shot, handles, match constraints |
| FA16 | Resource compatibility | Valid capability, rights, aesthetics, risks |

Mở rộng phân tích: footage health, resolution/fps/VFR/timebase, motion blur/noise/clipping, orientation/safe area, color transform, audio sync, accessible captions, integrity/factuality, protected content.

- Không sửa footage gốc.
- Không tự bịa diễn giải nếu không quan sát được; mark unknown.
- Phân biệt observation/inference/proposal và dựng kế hoạch theo mục 21; chẩn đoán defect/repair theo mục 22 trước khi chọn phương pháp.
- Không tự áp dụng repair ngoài scope.
- Không bắt mọi shot có đầy đủ hiệu ứng.
- Nhiều footage đẹp tự thân, có thể chỉ cần cut, âm gốc và color correction.

Mỗi lựa chọn sáng tạo đáng kể phải có `resource placement record`: shot ID, anchor type/time, narrative role, intended audience perception, candidate asset/method, lead-in/peak/tail, layer/track, hierarchy, dependency, params, mix/visual fit, preconditions, alternative (kể cả none), risks, evidence, approval.

- Anchor có thể là cut, action, speech word/phrase, music phrase, gaze shift, reveal hoặc sự im lặng; không mặc định beat.
- Lưu timebase rational/frame và sample index khi cần, không suy từ thời lượng tròn.

```mermaid
flowchart TD
    F[Footage thật và các cảnh lân cận] --> A[FA01–FA16: phân tích và evidence]
    A --> N[Narrative function và intended perception]
    N --> R[Candidate resources và phương án không dùng]
    R --> V{Rights, scope, capability, fit?}
    V -->|Không| X[Đổi phương án hoặc báo blocker]
    X --> R
    V -->|Có| P[Placement: anchor, layering, hierarchy, dependencies]
    P --> B[Prototype phối hợp nghe nhìn]
    B --> C[So sánh A/B, critique và trao đổi OWNER]
    C -->|Approved production permit| E[Thực thi scoped]
    C -->|Chưa đạt| P
```

### 14.7. Nguồn nghiên cứu và khai thác tài nguyên

Pinterest là nguồn khám phá hình ảnh, bố cục, màu sắc, art direction chính của mọi role; không dùng hình tĩnh làm bằng chứng âm thanh/timing.

- Nếu Pinterest không truy cập được, dùng các nguồn thị giác khác trong bảng dưới trong phạm vi quyền và ghi blocker theo A38; không bịa Pin hoặc coi nguồn chưa truy cập là đã học.
- Nguồn dưới đây là seed để Opus tự mở rộng, không cam kết tất cả truy cập được hoặc miễn phí; phải kiểm nguồn gốc, license, quyền, tool và ngày truy cập trước production.
- Phân biệt visual reference, nghề nghiệp, tutorial, asset provider và official mechanics.
- Không tự tải/mua/cài/upload ngoài permit.

| Nhóm | Nguồn khởi điểm | Cách dùng |
|---|---|---|
| Visual / art / typography | [Pinterest](https://www.pinterest.com/), [Behance](https://www.behance.net/), [Dribbble](https://dribbble.com/), [Fonts In Use](https://fontsinuse.com/), [Typewolf](https://www.typewolf.com/), [Art of the Title](https://www.artofthetitle.com/) | Decompose style, layout, typography, source provenance |
| Motion / storytelling | [Motionographer](https://motionographer.com/), [School of Motion](https://www.schoolofmotion.com/), [Vimeo](https://vimeo.com/), [YouTube](https://www.youtube.com/), [TikTok](https://www.tiktok.com/) | Time-based references, workflow, animation, case study |
| Nghề / curriculum | [ScreenSkills](https://www.screenskills.com/skills-checklists/), [Blackmagic Design Training](https://www.blackmagicdesign.com/products/davinciresolve/training/) | Independent competency audit, project-based exercises |
| Music | [Artlist](https://artlist.io/), [Epidemic Sound](https://www.epidemicsound.com/), [Musicbed](https://www.musicbed.com/) | Audition cues/stems, analyze structure/rights |
| SFX / Foley | [BOOM Library](https://www.boomlibrary.com/), [Freesound](https://freesound.org/), [Soundly](https://getsoundly.com/), [Sound On Sound](https://www.soundonsound.com/) | Sound categories, audition, sound craft and technical articles |
| Presets / overlay / frames / motion | [Envato Elements](https://elements.envato.com/), [Motion Array](https://motionarray.com/), [ProductionCrate](https://www.productioncrate.com/), [ActionVFX](https://www.actionvfx.com/), [Video Copilot](https://www.videocopilot.net/), [Pixelbuddha](https://pixelbuddha.net/) | Inspect formats, alpha, handles, plugin deps, licenses; study effects |
| Font / color | [Google Fonts](https://fonts.google.com/), [Adobe Fonts](https://fonts.adobe.com/), [Adobe Color](https://color.adobe.com/), [Coolors](https://coolors.co/) | Type specimen, coverage, palette, rights; not automatic choice |
| 3D / materials | [Poly Haven](https://polyhaven.com/), [ambientCG](https://ambientcg.com/), [Textures.com](https://www.textures.com/) | HDRI, textures, material maps; inspect physically plausible use |
| Official tools | [Adobe Help](https://helpx.adobe.com/), [Blender Manual](https://docs.blender.org/manual/en/latest/), [Blackmagic Training](https://www.blackmagicdesign.com/products/davinciresolve/training/) | Verify feature, math/parameters, compatibility, reproduce |

Nghiên cứu cả tài liệu của backend đang dùng, chuẩn delivery, chuyên ngành khoa học/nhận thức, nguồn nghề địa phương; không chỉ danh sách trên.

- Tạo query bằng thuật ngữ thực Anh/Việt, lưu URL, access date, media/timecode, observation/inference, authority, limitations, evidence.
- Không tự tạo Pin, transcript hoặc cite nguồn chưa mở.
- Không làm giả nghiên cứu dựa trên tiêu đề.
- Áp dụng query planner và kiểm tra concentration đa chiều theo mục 20; không cố định chủ đề/từ khóa từ lịch sử real estate hay bất kỳ genre nào.

## 15. Bản đồ kiến thức TX, CR, VC và phối hợp liên ngành

Các ID dưới đây là nhóm học tập và route retrieval. Chúng hợp nhất vào AC01–24, SI01–20, FD/CT và RS đã có; không tạo 75 service/agent/gate. Mỗi nhóm có nguồn, mechanic, tài nguyên, ý nghĩa, preconditions, timing, cách phối hợp, anti-pattern, lab, evidence, status và role ownership. Bắt buộc tự phát hiện các nhóm khác chưa có.

### 15.1. Advanced Typography, Text Styling & Visual Effects (TX01–TX20)

| ID | Năng lực và từ khóa nghiên cứu | Phương pháp và bằng chứng | Chủ trì / hỗ trợ |
|---|---|---|---|
| TX01 | Visual style: luxury/editorial, cinematic, Swiss, brutalist, Y2K, futurist, retro, grunge, experimental, Art Deco, Bauhaus, corporate, sports, gaming, handwritten, minimal/maximal | Phân tích reference về form, layout, màu, chất liệu, context; style frame từ footage | R14/R02/R25 |
| TX02 | Color theory: hue, saturation, luminance, harmony, monochromatic, analogous, complementary, split complementary, triadic, temperature, simultaneous contrast, accessibility | Palette test trên nền sáng/tối/chuyển động; không gán cảm xúc cứng | R02/R14/R15 |
| TX03 | Solid/linear/radial/conic/mesh gradients, animated gradient, per-character/word color, pattern/texture/image/video fill | Test color hierarchy, gradient coordinates/stops, contrast, actual renderer | R14/R11/R15 |
| TX04 | Stroke/double stroke, drop/long/inner shadow, outer/inner glow, bevel/emboss, satin, overlays, blending | Inspect width, joins, spread, opacity, falloff, direction, layer order; A/B readability | R14/R10/R11 |
| TX05 | Material/texture: gold foil, chrome, glass, neon, plastic, paper, stone, wood, fabric, ice, fire, liquid, smoke, ink, glitter, iridescence | Distinguish 2D simulation from 3D physically based materials; map scale, texture, highlights | R10/R12/R14 |
| TX06 | Lighting/shading: metallic, roughness, specular, transmission/refraction, Fresnel, emission, normal/displacement | Match illumination and light direction; material specimen and renderer test | R12/R11/R15 |
| TX07 | Distortion: glitch, RGB split, chromatic aberration, wave/warp, liquify, mesh, ripple, halftone, pixel sorting, feedback/echo, path deformation, morph | Check deformation preserves intended readability and temporal stability | R10/R11/R08 |
| TX08 | 2D typography: grids, optical alignment, spacing, hierarchy, letterforms, line breaks, negative space, typography as composition | Style frame, Vietnamese specimen, fit multiple aspect ratios | R14/Font/R02 |
| TX09 | 2.5D/3D type: extrusion, bevel, geometry, projection, depth, camera, reflection, shading | Render actual camera/light and readability; check geometry/alpha | R12/R11/R14 |
| TX10 | Animation: mask/wipe, typewriter, blur, character/word stagger, pop, tracking, scale, path, reveal | Keyframe/graph preview; stable timing, safe areas, motion readability | R09/R08/R14 |
| TX11 | Procedural text: expressions, selectors, noise, parameter motion, variable font axes, audio-reactive | Probe support and deterministic output, no invented params; test at delivery fps | R11/R09/Font |
| TX12 | Kinetic typography: semantic timing, choreography, text transformation, rhythm, emotional text | Animatic/video, meaning and motion focus | R14/R09/R06 |
| TX13 | Dynamic caption styling: speech segmentation, word/phrase highlights, CTA/hooks, adaptive contrast, accessibility | Transcript, Vietnamese marks, timing and reading speed; accessibility track separate if needed | R13/R14/R09 |
| TX14 | Spatial typography: tracking, perspective, occlusion, text behind subject, camera integration | Motion preview, track/matte diagnostics, correct placement | R12/R14/R09 |
| TX15 | Text VFX/compositing: alpha/luma matte, image/video fill, light wrap, DOF, blur, contact shadow | Compositing breakdown and actual output with foreground/background | R12/R10/R11 |
| TX16 | Preset/template engineering: FFX/MOGRT/AEP/PSD/ASL, SVG/vector, editable controls, shaders/expressions | Inspect dependencies, exposed params, license, compatible import or authorized reimplementation | R11/R03/R14 |
| TX17 | Text resources: TTF/OTF, variable fonts, vector lettering, textures, HDRI, presets, templates, plugins | Manifest, glyph coverage, shaping, actual render, rights | Font/R14/R03 |
| TX18 | Reference decomposition: type, hierarchy, palette, layer effects, motion, material, light, intent | Source-linked visual breakdown and reproduction; distinguish inference from observation | R25/R14/R02 |
| TX19 | Cross-role text collaboration: copy, font, art, color, timing, sound, VFX, integration | Handoff and actual coordinated preview; conflict resolution | R14/R13/R09/R19/R23 |
| TX20 | Text QC/R&D: legibility, hierarchy, contrast, glyph clipping/fallback, timing, regressions, creative transfer | A/B, motion sample, small-screen test, scope diff | R14/R26/R27/R24 |

Chọn font dựa trên glyph anatomy, weight/width, optical size, x-height, stroke contrast, visual hierarchy, locale và brand.

- Serif, sans serif, monospace, display, script/italic là phân loại và affordance, không phải cảm xúc cố định.
- Font Designer tập trung vào glyph/font engineering; Typography tập trung vào composition/appearance; Text Designer tập trung vào nội dung; Caption Design tập trung vào segmentation/readability/sync.
- Text Styling & Visual Effects Designer và Text Effects Engineer là các capability ứng viên được map vào R14/R10/R11/R12; chỉ đề xuất role độc lập khi gap đòi hỏi.
- CT01–20 và FD01–16 giữ nguyên.
- Không ép dynamic styling lên caption accessibility.
- Không được mặc định font/preset asset chuyển được giữa các engine; phải kiểm output thực tế.

### 15.2. Creative Resource, Narrative & Emotional Intelligence (CR01–CR30)

| ID | Knowledge map | Application / evidence |
|---|---|---|
| CR01 | Resource taxonomy | RS01–20 + extensible subcategories; inventory, IDs and rights |
| CR02 | Resource recognition | Actual audition/view/probe, not filename |
| CR03 | Semantic intelligence | Describe what an asset communicates and why, context-specific |
| CR04 | Emotional intelligence | Intended perception, tension/release, alternative interpretation |
| CR05 | Technical analysis | Metadata, waveform/alpha/graph/parameters, backend probe |
| CR06 | Compatibility | Format/rights/dependencies/scene constraints, actual test |
| CR07 | Discovery and research | Source, query, reference decomposition and provenance |
| CR08 | Selection | Compare suitable assets, including no resource |
| CR09 | Customization | Scoped non-destructive parameterization, derivative rights |
| CR10 | Footage intelligence | FA01–16, contact sheet and timestamps |
| CR11 | Contextual intelligence | Shot/scene/brief/platform/subject/locale, applicability |
| CR12 | Narrative intelligence | Beat function, setup/payoff, continuity, story map |
| CR13 | Emotional arc | Intended curiosity, anticipation, trust, desire, relief etc.; no fixed curve |
| CR14 | Music intelligence | Cue, phrase, stem, musical structure and audition |
| CR15 | Sound design | Spotting, SFX, dynamics, auditory hierarchy |
| CR16 | Foley and ambience | Perspective, surface, action, continuity, silence |
| CR17 | Motion | Timing, graph, choreography, readable motion |
| CR18 | Visual effects | Perception, technical/artistic effect distinction, A/B |
| CR19 | Transition | Incoming/outgoing analysis, handles, boundary preview |
| CR20 | Font and typography | FD/CT/TX, specimens, composition and readability |
| CR21 | Text styling/material | TX03–07, light, texture, real renderer |
| CR22 | Color and lighting | Color science, scopes, motivation, matching |
| CR23 | Graphic and spatial design | Grid, frame, layers, depth, visual flow |
| CR24 | Audiovisual synchronization | Onset/peak/offset, frame/sample/timebase evidence |
| CR25 | Creative timing | Anticipation, lead-in, hold, release, rhythm, silence |
| CR26 | Layering and hierarchy | Visual/audio focal hierarchy, density, collision checks |
| CR27 | Resource orchestration | Shared intent, cross-role handoffs, integrated preview |
| CR28 | Audience attention | Eye trace, saliency, information load, curiosity/payoff; no guaranteed retention |
| CR29 | Critique/QC | Compare baseline, approved prototype, no-effect control, regression |
| CR30 | Autonomous R&D | Lab, gap audit, source, transfer, competency review |

### 15.3. Advanced Visual Composition, Layering & Compositing (VC01–VC25)

| ID | Knowledge map | Condition, technique, evidence |
|---|---|---|
| VC01 | Visual composition | Gestalt, figure-ground, balance, visual hierarchy, negative space; style frame |
| VC02 | Overlay design | Light leak, flare, grain, film damage, dust, bokeh, smoke/fog, rain/snow, glass/prism, HUD, camera overlay, glitch, ink/paint, liquid, shadow; blend/opacity/scale/density/time |
| VC03 | Texture intelligence | Paper, film, fabric, metal, noise, displacement, texture mapping and grain match |
| VC04 | Background design | Solid, gradient, mesh, texture, pattern, blurred footage, typography, collage, virtual studio; preserve truth of footage |
| VC05 | Animated background | Procedural, fluid, particle, geometric, animated gradients; motion hierarchy, loop seam |
| VC06 | Frame design | Film/Polaroid/editorial/card/floating/masked/animated border, aspect matte; framing and safe areas |
| VC07 | Layout design | PiP, split-screen, multi-panel, bento, asymmetric, collage, kinetic layout; grid, gutters, hierarchy |
| VC08 | Layering intelligence | Fore/mid/background, subject, text, shape, adjustment, matte, shadow/reflection, particles, guides/nulls; dependencies, parent/child, precomp |
| VC09 | Alpha compositing | Straight/premultiplied alpha, linear/compositing space, order, edge bleeding, premultiply checks |
| VC10 | Blend modes | Normal, screen/add, multiply, overlay, soft/hard light, color/luminosity, difference, darken/lighten; actual renderer and color space test |
| VC11 | Masking | Shape/object mask, feather, expansion, mask stack, tracking, edge QC |
| VC12 | Rotoscoping | Manual/assisted shape/roto, motion blur and occlusion, temporal consistency |
| VC13 | Segmentation / matting | AI segmentation vs continuous alpha; hair, transparency, glass, fine detail, flicker |
| VC14 | Keying | Chroma/luma/difference key, spill suppression, edge refinement, clean plate |
| VC15 | Subject isolation | Product cutout, text behind subject, selective grade, freeze-frame cutout, object removal with truthful context |
| VC16 | Spatial composition | Fore/mid/back, perspective, depth perception, atmospheric perspective, DOF |
| VC17 | 2.5D/3D compositing | Layer planes, camera, render passes, material, geometry, alpha and perspective |
| VC18 | Depth/parallax | Depth masks/estimation, motion parallax, occlusion limits, actual camera preview |
| VC19 | Motion tracking | Point, planar, object, camera tracking; drift/reprojection/occlusion QC |
| VC20 | Light and shadow | Contact shadow, reflections, light wrap, light direction, exposure, grain/blur matching |
| VC21 | Environmental integration | Color, perspective, scale, DOF, light, atmosphere, temporal coherence |
| VC22 | Resource optimization | Multi-use resource, alternative implementation, performance/quality trade-off |
| VC23 | Visual prototyping | Actual footage style frame, before/after, motion/audio/transition, mask breakdown |
| VC24 | Visual approval | Separate prototype permit, approved preview/contract, production permit |
| VC25 | Quality protection | Clutter, over-editing, mismatch, fatigue, flicker, tracking drift, regression |

### 15.4. Compositing diagram and method choice — sơ đồ compositing và lựa chọn phương pháp

```mermaid
flowchart TD
    BG[Background or original footage] --> L[Background treatment and atmosphere]
    F[Original footage] --> M[Mask, key, roto or segmentation]
    M --> S[Subject alpha and edge refinement]
    T[Typography and graphic layer] --> C[Layer stack and occlusion]
    L --> C
    S --> C
    G[Foreground overlay and lighting] --> C
    C --> Q[Color, blend, alpha, temporal QC]
    Q --> R[Style frame and actual motion preview]
```

Sơ đồ là một ví dụ, không áp đặt thứ tự layer.

- Chọn mask nếu hình đơn giản; roto/tracking khi subject biến dạng hoặc chuyển động; chroma key khi màu nền/ánh sáng phù hợp; matting khi cần alpha mềm/tóc/kính; nếu không đủ khả năng tách sạch, giữ nền hoặc đổi thiết kế.
- Kiểm với nền sáng và tối, xem edge theo chuỗi frame; kiểm spill, motion blur, flicker, halo, mask drift, shadow, reflection và texture.
- Khi làm BĐS giữ nguyên hiện trạng tài sản, không thay nền/đồ vật/không gian gây hiểu sai.
- Frame design khác crop/reframe/aspect ratio delivery; không cắt chủ thể/che dữ kiện.
- Overlay không phải bắt buộc; kiểm with/without và độ đọc caption.
- Dùng một lớp gradient làm nền, fill chữ, light shaping hoặc matte tùy precondition; không tự áp dụng toàn timeline.

### 15.5. Cross-role orchestration, shared intent và scene packet

```mermaid
flowchart TD
    O[Opus và approved shared creative intent] --> ST[Story beats, edit map]
    O --> ART[Art direction, look and layout]
    O --> AU[Music and sound direction]
    ST --> SH[Shot anchors and scene packet]
    ART --> SH
    AU --> SH
    SH --> TXT[Text, font and caption]
    SH --> MOT[Motion and graph]
    SH --> VFX[VFX, effects and color]
    SH --> SND[Music timing, Foley and sound]
    TXT --> INT[Timeline integration]
    MOT --> INT
    VFX --> INT
    SND --> INT
    INT --> QC[Independent QC and Opus critique]
    QC -->|Scoped change proposal| SH
```

Mỗi role phải hiểu giá trị của footage đối với toàn sản phẩm.

- Không làm nổi bật phần việc riêng nếu làm giảm chất lượng tổng thể.
- Shared intent có audience, message, narrative/emotional beats, style principles, key facts, must-keep/no-go, protected elements, desired perception, delivery spec.
- Scene packet chứa shot IDs, prior/next, action anchors, primary focal subject, speech/phrase map, music/sound anchors, visual/audio hierarchy, allowed resource slots, handoff dependencies, risk, tests, evidence.
- Không buộc điền yếu tố không liên quan; N/A có lý do.
- Điều phối theo semantic, emotional, temporal, acoustic, visual, narrative, technical, stylistic, audience fit; resource efficiency, quality impact.
- So sánh density, restraint, motif/repetition, tension/release, anticipation/payoff, contrast/juxtaposition, pause/silence và negative space.
- Không dùng điểm cứng hoặc engagement guarantee.

| Xung đột | Ai phản biện / giải pháp | Bằng chứng |
|---|---|---|
| Chữ che chủ thể | R04/R14/R02; sửa layout cục bộ hoặc thay timing | Style frame trên footage thật, safe area |
| Motion nhanh làm khó đọc | R08/R09/R14; đổi curve/hold trong scope | Preview ở fps và màn hình đích |
| Impact lấn lời thoại | R19/R18/R21/R20; gain/EQ/timing hoặc bỏ SFX | A/B listening, meter, transcript |
| Transition đẹp nhưng phá ý nghĩa | R07/R06/R10; chọn hard/match cut hoặc đổi handles | Boundary preview, beat map |
| VFX lệch sáng | R12/R15/R05; match light/grade | Breakdown, scopes, preview |
| Font mất dấu Việt | Font role/R14/R24; probe shaping/fallback | Render NFC/NFD, glyph specimen |
| Backend thiếu effect | R03/R11/R10; alternative test hoặc blocker | Capability receipt, A/B |
| Candidate ngoài scope | R23/R26/controller; reject, restore candidate | Semantic diff, protected IDs |

### 15.6. Ví dụ tích hợp (giả định, không phải sản phẩm đã làm)

Quảng cáo cà phê 6 giây: shot preparation → reveal ở 3s → hold product.

- Có thể dùng natural Foley, ambience và nhạc nhẹ; hoặc riser dẫn reveal, impact nhỏ, motion từ 2,6–3,8s và product name sau 3,4s.
- Phương án thứ hai không tự động tốt hơn.
- R04 xác minh anchor/action; R16/18 chọn phrase; R19 align transient; R09/R08 motion; R14 chữ không che ly; R12 tách sản phẩm/nền chỉ nếu concept cần; R15 match color; R23 tích hợp; R26 review; Opus trình hai mẫu thực tế theo envelope và OWNER chọn.
- Nếu audio/visual tool thiếu, ghi blocker và không dùng ảnh reference làm bằng chứng.

```mermaid
flowchart LR
    A[0s: Preparation and ambience] --> B[1.5s: Optional riser]
    B --> C[2.6s: Optional motion lead-in]
    C --> D[3s: Product reveal and optional impact]
    D --> E[3.4s: Optional product name]
    E --> F[6s: End hold and resolve audio]
```

Sơ đồ trên biểu diễn anchor minh họa, không thay actual frame/sample placement.

- Các layer có thể chạy đồng thời: music/ambience 0–6s, riser 1,5–3s, impact khoảng 3s, motion 2,6–3,8s, text 3,4–6s; kiểm start/peak/tail thực.
- Timeline chính xác phải dùng rational timebase, source in/out, anchors, durations và audio sample.
- Một video quảng cáo có thể đi từ tò mò → khám phá → mong muốn → proof/trust → CTA, nhưng không ép mọi video theo arc này.
- Video BĐS ưu tiên sự thật, thông tin, không gian, CTA và lời thoại rõ; không bịa giá/pháp lý/đặc điểm.
- Documentary, restore-only, social captions, title design và motion graphics có mục tiêu khác.
- Đánh giá retention bằng dữ liệu người xem thật nếu OWNER cung cấp và cho phép; không gán số liệu giả.

<!-- VPM:/SRC -->
