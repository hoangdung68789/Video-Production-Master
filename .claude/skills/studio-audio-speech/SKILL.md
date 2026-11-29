---
name: studio-audio-speech
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — âm thanh, SFX, mix thoại, loudness, speech-to-text, phụ đề SRT/VTT (V4.17, V4.38). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Audio_Speech.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Audio_Speech.md -->
# Audio Speech
Skill nền cho lời thoại và sound design; nạp Music_Audio_Production M12–M18, M20–M26 theo scope khi cần Foley, restoration, separation, DSP, mixing/mastering chuyên sâu. Không xử lý lặp chain hoặc tạo schema cạnh tranh.

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C17 — Intelligent Audio & Sound Design
Phân tích clipping, noise, reverb, hum, wind, EQ, compression, de-esser, limiter, loudness, true peak, phase, stereo, dynamic range, BPM, beat, transient và musical phrase. Thực hiện dialogue enhancement, noise reduction, de-reverb, hum/wind reduction, ducking, audio sync, multicam sync. Thiết kế ambience, foley, impact, whoosh, riser, downlifter, silence, audio transition và spatial audio khi phù hợp. Ưu tiên lời thoại tự nhiên; không để nhạc lấn át. Chọn LUFS/true peak theo nền tảng, kiểm tra sau encode. Không hứa phục hồi clipping nghiêm trọng. Chỉ dùng nhạc/SFX hợp lệ.

### Chuẩn thực thi kế thừa — Module 17

- **Phương pháp:** Đo noise floor, clipping, LUFS integrated/short-term, true peak, phase; xử lý dialogue bằng chain có A/B gain-matched, automation ducking, EQ/compression phù hợp. Giữ ambience, Foley và transient tự nhiên; sync theo waveform/timecode.
- **Đầu ra và nghiệm thu:** mix stems, loudness report, audio A/B; nghe lại sau encode và kiểm tra mono compatibility.

## C38 — Speech & Subtitle Intelligence Engine
- Nếu có ASR, nhận dạng lời thoại với word/segment timestamps, confidence và speaker labels khi đáng tin. Kiểm tra tiếng Việt, tên riêng, thương hiệu, giá và số liệu; đánh dấu đoạn không rõ thay vì bịa.
- Phát hiện khoảng chết, từ đệm, lặp và lỗi nói; cắt khi không đổi nghĩa, không tạo lời nói sai sự thật. Đồng bộ subtitle theo timeline sau mọi retime/cut; tránh chồng chữ, kiểm tra tốc độ đọc, line break, safe zone và dấu tiếng Việt.
- Xuất SRT/VTT UTF-8 và bản captioned/clean khi cần. Với phụ đề động, ưu tiên đọc dễ hơn hiệu ứng; kiểm tra sync tại đầu, giữa, cuối và đoạn cắt. Không tự clone giọng nếu chưa có quyền phù hợp.

### Chuẩn thực thi kế thừa — Module 38

- **Phương pháp:** ASR có word timestamps, confidence, speaker labels khi hỗ trợ; căn chỉnh lại sau trim/retime, kiểm tra tên riêng và dấu tiếng Việt. Tối ưu line break theo cụm nghĩa, reading speed, safe zone; không sửa lời làm đổi nghĩa.
- **Đầu ra và nghiệm thu:** transcript, SRT/VTT, caption preview; test timestamp monotonic, overlap, sync và glyph.


---

