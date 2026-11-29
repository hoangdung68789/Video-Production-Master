---
name: music-audio-sound-dialogue
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — sound design, Foley, biên tập thoại, lọc rè/vỡ/ồn, sửa phổ, tách stem (M12–M16). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm music-audio-production.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Music_Audio_Production.md (nhóm M26) bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

## M12. Advanced Sound Design — tạo ngôn ngữ âm thanh
- Thiết kế SFX theo story và physics: ambience, room tone, texture, whoosh, sweep, riser, downlifter, impact, stinger, transition, UI/brand accents, designed silence; phân biệt nguồn hiện trường, library và synthesized. Layer low/body/high khi cần, kiểm masking, transient stacking, phase và headroom. Không mặc định mỗi transition cần whoosh.
- Chọn attack, envelope, pitch contour, filter, saturation, distortion, convolution/reverb, delay, modulation, granular hoặc synthesis theo ý đồ và backend thật. Giữ distance/perspective, không đưa âm thanh không đúng sự kiện thực vào video tư liệu/quảng cáo theo cách gây hiểu nhầm. SFX tạo mới phải lưu source/seed/rights nếu phù hợp.
- Tạo sound cue có pre/post handles, tail, pan, gain, FX chain và timing anchor. Dùng J/L cuts, audio bridge và motif để nối không gian. Nghe/đo trong mix, không chỉ solo; loại effect gây mệt tai hoặc mất tự nhiên.
- **Output/gate:** sound design palette, SFX registry, layered source, cue map và stems/preview; kiểm temporal sync, peak/phase/tails và contextual review.

## M13. Foley & Production Sound Design
- Nhận diện vật liệu, cử chỉ, trọng lượng, tốc độ, contact points, acoustic space và camera perspective từ footage thật. Tạo/thu/chọn Foley hợp lệ, ưu tiên production sound sạch. Đồng bộ event onset và decay, dùng variation tránh machine-gun repetition; phân biệt close/detail và distant perspective.
- Với cafe: máy xay, espresso, đá, ly, hơi nước, rót nước nếu có hành động tương ứng; với nhà phố: bước chân, mở cửa, ambience vừa đủ, không thêm âm thanh làm sai lệch hiện trạng. Không giả nhận đã thu âm Foley nếu chỉ dùng sample/synthesis.
- Tách ambience beds, room tone và spot effects; tránh lặp loop lộ, crossfade phù hợp, giữ spatial consistency khi cut. Nếu môi trường có nhạc nền bản quyền lọt mic, kiểm quyền hoặc tìm phương án loại bỏ/thay hợp lệ; không hứa separation hoàn hảo.
- **Output/gate:** Foley spotting sheet, asset provenance, event timing, ambience/foley stems và rendered context QC.

## M14. Dialogue Editing, Voice & Speech Intelligence
- Ingest mic/camera sources, channel ID, sample rate, timestamps, clipping, dropouts, noise, wind, clothing rustle, plosives, sibilance, reverb và phase. Sync external recorder bằng timecode/clap/correlation phù hợp; kiểm offset và drift đầu/giữa/cuối, resample/warp nhẹ nếu clock mismatch đã xác minh. Chọn mic theo intelligibility, không chỉ loudness.
- Cắt filler, pause, breath và lỗi nói có kiểm soát; giữ ngữ nghĩa, cadence, room tone; không tạo lời nói sai. Dùng spectral repair, de-click, de-plosive, de-esser, EQ, dynamics và automation theo lỗi thật, không ép chain cố định. Giữ phát âm Việt, tên riêng, số liệu, giá; transcript không chắc phải đánh dấu và hỏi khi thiết yếu.
- Voice-over/TTS chỉ khi được phép và công cụ phù hợp; không giả giọng người thật hoặc tự clone; lưu provenance và label khi cần. Nếu chỉ có ASR, không gọi đó là voice synthesis. Caption timing lấy từ final dialogue timeline qua Audio_Speech/T13; invalidate khi edit/warp đổi.
- **Output/gate:** dialogue EDL, sync map, transcript nếu có, cleaned dialogue stem, A/B gain-matched, intelligibility notes, caption sync; không xác nhận đã nghe nếu không có playback capability.

## M15. Audio Restoration & Spectral Repair
- Chẩn đoán hum (50/60 Hz theo phổ thực), broadband noise, clipping, crackle, clicks, RF dropout, wind, room reverb, codec artifacts, DC offset và distortion. Phân biệt analog overload, digital clipping và limiter flattening; không hứa hồi phục thông tin đã mất. Bảo toàn nguồn, thử đoạn đại diện và chỉ xử lý khi lợi ích rõ.
- Dùng high/low-pass, notch/harmonic removal, spectral gating, adaptive denoise, de-reverb, declip/interpolation, de-click, transient repair hoặc model hợp lệ; đo trước/sau với cùng gain. Noise profile phải từ đoạn phù hợp; tránh musical noise, pumping, chirps, smeared speech, phase và lisping. Không dùng high-pass mặc định gây mất thân giọng; kiểm artifacts trên headphones/speaker nếu có.
- Nếu có source backup hoặc 32-bit float recorder, probe file thật và kiểm overload ở từng stage; float không cứu clipping mic/analog ADC. Chọn backup/alternate mic khi tốt hơn repair. Ghi phần irrecoverable, trade-offs và fallback; không biến silence thành bằng chứng sạch nếu thoại đã bị mất.
- **Output/gate:** defect map, restoration chain + settings, lossless intermediates, spectrogram/waveform A/B, measurements và review status.

## M16. AI Stem Separation & Source Isolation
- Chỉ chạy separation nếu license, privacy, model weights và hardware cho phép; phân loại vocal/drums/bass/other, dialogue/music/effects hoặc target phù hợp khả năng thực. Không tuyên bố isolated stems là multitrack gốc; ghi estimated/generated. Dùng offline local model khi phù hợp; external service cần quyền truyền media.
- Kiểm input sample rate/channels, segment overlap, model version/weights hash, GPU/VRAM, inference duration và resampling; không giả định model hỗ trợ mọi loại âm thanh. Giữ alignment, gain, channel layout; kiểm bleed, phase, transient smear, musical noise và reconstruction residual. Residual nhỏ không chứng minh chất lượng stem; kiểm từng stem trong context, mix lại và so A/B. Không yêu cầu tách giọng/nhạc nếu nguồn tốt hơn có sẵn.
- Nếu separation không đạt: dùng authorized stems, chỉnh EQ/ducking, chọn cue khác, dùng production sound hoặc ghi blocker. Không dùng separation để lách quyền nhạc/giọng.
- **Output/gate:** model/license manifest, estimated stems có common start/length, residual/bleed report, auditable A/B; test fixture có known stems nếu khả dụng.

