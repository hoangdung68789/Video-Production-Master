# Biên tập lời (R20 lời, R07 dựng; CORE mục 26 ED01–ED20)

## 1. Cốt lõi
1. **Lời là xương sống của video có người nói.** Cắt khoảng lặng, chỗ vấp, chỗ lặp (K26); lặp ≥3 lần trong một cảnh là lỗi (Preference #192).
2. **Cắt giữ hơi thở tự nhiên.** Để lại 0,08–0,15 s trước từ đầu và sau từ cuối cụm; cắt sát quá nghe "cụt".
3. **Không thiếu ý so với lời gốc** (K26): sau khi cắt, soát bản chép lại so với bản gốc.
4. **Không mở bằng "Và"** (K26).
5. **Hình theo lời:** cắt lời tạo jump cut trên mặt người nói → che bằng B-roll, đổi cỡ cảnh (punch-in 110–120 %), hoặc giữ jump cut có chủ ý.

## 2. Cách làm

### 2.1 Chép lời có mốc từ
faster_whisper `word_timestamps=True` (text-captions.md 3.1). Lưu `tu.json`: [{start, end, word}].

### 2.2 Tìm khoảng lặng
```
ffmpeg -i loi.wav -af silencedetect=noise=-35dB:d=0.35 -f null - 2>&1 | grep silence_
```
Ngưỡng −35 dB và 0,35 s là điểm khởi đầu; phòng ồn thì nâng ngưỡng (đo nền bằng `astats` đoạn không nói).

### 2.3 Tìm vấp, lặp, từ đệm
Trên `tu.json`: cụm từ lặp liên tiếp (so khớp 1–4 từ kế nhau), từ đệm ("à", "ờ", "thì là", "kiểu như"), từ bị cắt dở (độ dài < 0,12 s kèm từ giống ngay sau). Đánh dấu → **trình Dũng danh sách cắt** trước khi cắt nếu là bài nói của Dũng.

### 2.4 Cắt và nối
Lập danh sách đoạn giữ `[(vào, ra)]` (vào = start − 0,1; ra = end + 0,12), nối:
```
ffmpeg -i goc.mp4 -filter_complex "[0:v]select='between(t,a1,b1)+between(t,a2,b2)',setpts=N/FRAME_RATE/TB[v];[0:a]aselect='between(t,a1,b1)+between(t,a2,b2)',asetpts=N/SR/TB[a]" -map "[v]" -map "[a]" ra.mp4
```
Đã chạy thử: giữ 0–1 s + 2–2,5 s ra 1,57 s (không phải 1,5 s) vì `between` lấy cả khung ở biên — muốn đúng khung thì dùng `gte(t,a)*lt(t,b)`. Mỗi mối nối âm thanh: crossfade 10–20 ms (hoặc `afade` ngắn) để không "tạch". Nhiều đoạn → sinh biểu thức bằng Python.

### 2.5 Lấp khoảng trống
Room tone (Preference #50: file CC0 trong `studio/assets/ngoai/bigsoundbank/`, chờ Dũng nghe) ở mức rất nhỏ dưới lời, để chỗ cắt không "rơi vào chân không".

## 3. Đo kiểm
- Chép lại bản đã cắt, so với bản gốc: không mất câu mang ý (soát tay danh sách câu).
- `silencedetect` trên bản cắt: không còn lặng > 0,5 s ngoài chủ ý.
- Nghe mọi mối nối (danh sách mốc) — ghi "đã nghe" hoặc "chưa nghe", không ghi PASS khi chưa nghe.

## 4. Nguồn
- CORE mục 26 (ED01–ED20, WF19–WF23); K26; Preference #192.
- FFmpeg filters doc: `silencedetect`, `select`/`aselect`, `setpts`/`asetpts`, `afade`, `astats`.
- faster-whisper README.
