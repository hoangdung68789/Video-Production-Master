---
name: music-audio-edit-sync
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — Music Editor: beat map, cắt/tái cấu trúc nhạc, time stretch/pitch/warp/remix, dựng theo beat, beat drop, speed ramp theo nhạc, automation curve âm thanh (M07–M11). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm music-audio-production.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Music_Audio_Production.md (nhóm M26) bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

## M07. Advanced Audio Analysis & Beat Mapping
- Probe stream, channel layout, sample rate, bit depth/codec, duration, start PTS, encoder delay/padding nếu có. Đo waveform, peak/RMS, DC, clipping, silence, transient, noise floor, spectral flux, mel/STFT và tempo candidates bằng backend đã verify. Phân biệt sample peak và oversampled true peak; không gọi RMS là LUFS.
- Beat tracking: onset envelope, autocorrelation/tempogram hoặc model phù hợp, tempo hypotheses, beat/downbeat inference và manual correction. Không suy downbeat chỉ từ onset mạnh; xác minh phrase/meter bằng cue/context. Xử lý half/double BPM, variable tempo, sparse ambient, rubato, syncopation, silence và pickup. Lưu confidence/provenance cho từng anchor, không snap tự động khi không đáng tin.
- BeatMap sử dụng timestamp sample/rational tick, beat index, bar index, subdivision, downbeat, section, confidence, measured/inferred/manual, source version; cue mapping tới timeline phải qua trim/warp mapping. Graph chỉ là visualization của dữ liệu thật.
- **Output/gate:** waveform/spectrogram/beat map thật nếu công cụ hỗ trợ, benchmark fixture beat known + variable tempo, báo precision/recall và timestamp error theo tolerance task; không đặt ngưỡng tùy ý thành chuẩn ngành.

## M08. Music Editor — biên tập và tái cấu trúc nhạc
- Dựng nhạc theo phrase, cadence, groove và narrative trước khi micro-cut. Dùng intro/verse/build/drop/break/outro hoặc section thực tế; tạo cutdown theo mục tiêu thời lượng (6/10/15/20/30/60s chỉ là ví dụ). Ưu tiên phrase-preserving trim, rearrangement, loops, edit giữa transients, cadence/ending từ nguồn hợp lệ. Không ép rút gọn mọi bài nếu phá cấu trúc.
- Kiểm musical compatibility: tempo/meter, key/harmony, bass continuity, spectral/dynamic match, stereo phase, tail/reverb. Crossfade theo waveform/correlation (equal-power hoặc gain law phù hợp); tránh phasing, comb filtering, click, abrupt decay; kiểm điểm nối bằng waveform và nghe nếu có. Loop có crossfade hoặc boundary phù hợp, không cắt đuôi vô ý.
- Giữ non-destructive edit decision list: source ranges, timeline ranges, offsets, edit type, handles, fades, stretch/pitch parameters, cue IDs. Không thay nguồn gốc; tạo alternative music edit nếu treatment chưa chắc. Nếu nhạc đã lock, chỉ sửa phạm vi được phép; invalidate mix/preview phụ thuộc.
- **Output/gate:** MusicEditPlan, audition A/B, edited cue WAV hoặc tương đương lossless khi khả dụng, phrase/loop/fade QC và versioned edit source.

## M09. Time Stretch, Pitch, Warp & Remix Engineering
- Tách time stretch (thời lượng), pitch shift (cao độ), resampling (sample rate) và speed change có pitch liên động. Chọn thuật toán theo polyphonic/percussive/speech: phase vocoder, WSOLA, transient-preserving hybrid hoặc backend hợp lệ; không giả định API hỗ trợ formant preservation. Với speech ưu tiên tránh đổi nghĩa và timbre tự nhiên.
- Dùng warp map monotonic timeline→source với anchor rõ, xử lý segment ratio, variable tempo, source bounds và delay compensation. Chỉ reverse/freeze khi chủ đích và backend hỗ trợ. Nếu loop/rearrange không monotonic toàn bản, dùng clip mapping độc lập. Kiểm clicks, transient smear, phasiness, warble, formant artifacts; hạn chế stretch mạnh theo nghe/test, không tuyên bố lossless.
- Remix theo quyền sử dụng và stem quality: đổi arrangement, instrumental/underscores hoặc cue density; không tự tạo derivative trái quyền. So sánh với phương án cắt phrase hoặc track khác trước khi warp cực đoan.
- **Output/gate:** warp map, pitch/stretch report, expected sample counts, latency compensation, actual A/B; kiểm anchor endpoints, no NaN/Inf, transient/timing fidelity.

## M10. Music–Picture Synchronization & Rhythm Editing
- Lập hit-point map: cut, action onset, peak motion, stop, reveal, impact, text entry, CTA, dialogue boundaries. Phân biệt exact sync, anticipatory cue, delayed payoff, counterpoint và intentional off-beat; không cắt mọi beat. Chọn anchor ưu tiên theo ngữ nghĩa và motion continuity. Nhạc có thể dẫn dựng hoặc follow picture; lock policy rõ theo giai đoạn.
- Đồng bộ frame/sample bằng rational FPS và integer sample positions; quy định rounding tại frame boundary, tránh tích lũy drift. Ví dụ ở 48 kHz và 30000/1001 fps, tính vị trí sample từ frame index bằng rational mapping thay vì cộng một số sample/frame đã làm tròn. Lưu cả target và actual error. Bù audio filter latency và encoder delay dựa vào probe/test, không dựa suy đoán.
- Speed ramp: sử dụng time-remap riêng của Graph_Editor, chọn điểm nhấn từ beat map, khớp acceleration/deceleration hoặc peak action theo chủ đích; giữ source bounds, cadence và optical-flow QC. Không bắt retime audio hiện trường cùng ratio khi dùng music bed; tách Foley/ambience/production sound và tái sync hợp lý. Phối hợp Typography/Effect để chữ và impact không tranh thoại hoặc làm mất khả năng đọc.
- **Output/gate:** audiovisual cue sheet, frame/sample hit map, timeline diff, graph + rendered A/B đoạn quan trọng, sync error report; intentional offset ghi lý do.

## M11. Audio Graph Editor — automation & curve engineering
- Hỗ trợ gain (dB hoặc linear, ghi đơn vị), pan (law/coordinates), filter cutoff (Hz), Q, wet/dry, sends, pitch/tempo khi backend hỗ trợ, compressor sidechain parameters phù hợp. Tách automation control rate khỏi sample rate; tránh zipper noise bằng smoothing/interpolation phù hợp, không làm chậm hit point ngoài tolerance. Không interpolate enum/boolean như giá trị liên tục.
- Dùng hold, linear, cubic Bézier, exponential/log, envelope attack/hold/release, asymmetric fade và custom curves; quy định interpolation domain, clamps và endpoints. dB→amplitude = 10^(dB/20); xử lý mute/-infinity bằng sentinel hoặc zero amplitude, không đưa Inf vào validator. Pan law cần phù hợp backend, không mặc định mọi DAW giống nhau. Kiểm overshoot, discontinuity, discontinuous derivatives nếu liên quan, clicks và headroom.
- Sidechain/ducking: detect speech/activity, attack/release/hysteresis/lookahead theo cue, tránh pumping; ưu tiên manual automation khi detector không ổn. Bù latency, kiểm phrase boundaries, không nén mất transient mong muốn. Tách fader automation, compressor GR và perceived loudness.
- **Output/gate:** AudioAutomationCurve có domain/units, keyframes, sampling/interpolation, plots với trục/đơn vị, gain trace, rendered A/B; unit tests endpoints, parameter range, no NaN, silence boundary và sync.

