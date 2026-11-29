---
name: music-audio-mix-master
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — audio DSP/hiệu ứng âm thanh, stereo/spatial, mix thoại-nhạc-SFX, mastering, loudness, delivery profile (M17–M18, M20–M21). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm music-audio-production.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Music_Audio_Production.md (nhóm M26) bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

## M17. Audio DSP & Effect Engineering
- Signal graph typed ports: audio buffers/channels/sample rate/block size, control signals, routing, gains, latency, tail, sidechain, wet/dry và bypass. Validate DAG hoặc feedback loop có delay/bounds rõ; không tự tạo feedback không giới hạn. Chuyển channel/sample rate tường minh. Các DSP node: gain, pan, delay, FIR/IIR EQ, dynamics, convolution, modulation, saturation, limiter, analyzer, resampler. Chỉ triển khai phần cần, dùng thư viện verified trước khi tự viết.
- Thiết kế gain staging và headroom; filter coefficients ổn định, tránh denormal/NaN/Inf, click khi đổi tham số, aliasing và clipping trung gian. Bù plugin latency bằng sample offsets, phân biệt lookahead, group delay và tail. Không giả định realtime; nếu chỉ offline render thì khai báo. Dùng oversampling khi nonlinear process cần và backend cho phép; kiểm CPU cost.
- Hợp đồng effect preset: parameter ID/type/unit/range/default, topology, implementation/version, sample-rate compatibility, latency/tail, seed, dependencies/licenses, migration, bypass/reset, fixture và expected response. Không cam kết import VST/AU/native DAW preset nếu không có adapter verified. Preset chỉ lưu settings được phép; không sao chép binary/secret/license key.
- **Output/gate:** editable signal graph, code/preset khi cần, impulse/frequency response, step/dynamics tests, bypass identity (sau bù delay theo tolerance), silence/no NaN, block-boundary consistency, latency/CPU report, render thật.

## M18. Spatial Audio, Stereo Imaging & Acoustic Perspective
- Chọn mono/stereo/multichannel theo delivery và source; không tạo multichannel/Atmos/binaural chỉ vì tên tính năng. Pan, mid/side, stereo width, phase/correlation, distance filtering, early reflections, reverb sends, depth và perspective theo cảnh. Giữ thoại center rõ khi phù hợp; tránh widening phá mono hoặc gây lệch phase ở bass.
- Nếu binaural/HRTF hoặc surround cần thiết, probe renderer/layout, head-related transfer function license, channel order/downmix rules, metadata và playback constraints; test actual decode và downmix. Không gọi stereo widening là immersive Atmos. Giữ ambience continuity khi đổi góc và khoảng cách; không dùng spatial effect làm sai thông tin thực tế.
- **Output/gate:** spatial plan, channel mapping, stereo/mono A/B, phase/correlation và downmix report; kiểm playback path thật nếu có.

## M20. Mixing Engineering — dialogue, music, Foley & SFX
- Thiết kế track/bus routing: dialogue, music, ambience, Foley, SFX, optional VO, submixes và master; rõ pre/post fader sends và sidechain source. Chọn balance bằng story priorities; dialogue-first khi có thoại, không dùng mức nhạc dB cố định cho mọi cảnh. Gain stage trước processing; xử lý masking bằng arrangement, automation, dynamic/static EQ phù hợp rồi mới dynamics.
- EQ, compressor, de-esser, expander, transient shaper, saturation, reverb, delay, limiter chỉ theo nhu cầu. Ghi threshold/ratio/knee/attack/release/makeup/GR và processing order; không nhầm LUFS với dBFS. Dùng automation thay vì ép compression mạnh; sidechain tránh pumping. Kiểm summed peaks, bus clipping, mono compatibility, stereo image, tails và latency.
- A/B gain-matched trước/sau; review loud/quiet dialogue và section climax, chuyển cảnh, playback mobile/mono khi capability có. Nếu không thể nghe thật, ghi technical-only QC và cần human listening review; không claim creative mix approved. Stems cùng start/sample length, tails rõ; nếu nonlinear master bus khiến tổng stems không null với master, ghi rõ premaster stems và khác biệt.
- **Output/gate:** mix session/graph, stems, gain automation, processing notes, premaster lossless và QC issues; không ghi đè source.

## M21. Mastering & Delivery Profiles
- Chọn audio profile theo deliverable và tiêu chuẩn/nền tảng đã xác minh nếu có; lưu nguồn/ngày, sample rate, layout, codec/bitrate, loudness target/tolerance, true peak ceiling, LRA nếu có yêu cầu. Không tự gọi -14 LUFS là tiêu chuẩn bắt buộc mọi social. Với short-form có thể đề xuất -16 đến -14 LUFS integrated và ceiling khoảng -1 dBTP làm điểm khởi đầu nội bộ nếu phù hợp; đo lại sau encode và ưu tiên brief, dialogue, dynamic intent, nền tảng cụ thể. Không dùng target cố định nếu clip rất ngắn/gating không đại diện.
- Đo theo thuật toán BS.1770/EBU R128 tương thích khi cần; integrated, short-term, momentary, loudness range và oversampled true peak nếu backend hỗ trợ. Ghi measurement coverage, gating và tool version; với silence/short clip báo metric unavailable khi cần. Limiting vừa đủ, tránh phá transients, pumping, distortion. Resample chất lượng phù hợp, dither một lần khi giảm bit depth PCM có lý do; không dither cho float hoặc lặp dither vô ích.
- Xuất WAV/PCM (thường 48 kHz cho video nếu phù hợp), master video audio codec theo profile, optional stems/M&E/dialogue/music-only/clean versions nếu brief và rights cho phép. Kiểm sample count, sync, PTS, priming/padding, tails, post-encode true peak/loudness và full decode. Không tự normalize từng stem khiến mất cân bằng.
- **Output/gate:** delivery profile, premaster/master, loudness/true peak report trước/sau encode, audio render manifest, checksum và verified delivery; master gắn approval hash theo quy tắc chung.

