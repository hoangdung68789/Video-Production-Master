# Âm thanh (R16–R18 nhạc, R19 SFX, R20 lời, R21 mix, R22 mastering)

## 1. Cốt lõi
1. **Nhạc quyết định lưới thời gian** (cutting-rhythm.md); chọn/cắt nhạc trước khi dựng hình.
2. **Mỗi SFX có lý do và khoá vào một mốc hình** (K24): đỉnh file SFX trùng đỉnh graph / cú cắt / chữ nhấn ±1 khung. Riser, SFX hồi hộp chỉ trong 3 s đầu (K23).
3. **Lời thắng nhạc:** nhạc nhường lời bằng ducking (K25); cắt khoảng lặng, vấp, lặp trong lời (K26).
4. **Đo độ to, không nghe áng chừng:** mục tiêu theo K35 (lời/hỗn hợp ~−18 LUFS, nhạc thuần −16 LUFS; chưa có chuẩn chính thức Reels/TikTok). Mẫu pin 1147… đo −14,5 LUFS, LRA 7,7 LU — to hơn K35; job theo mẫu nào do Dũng chọn.

## 2. Ngăn xếp âm thanh (bus)
| Bus | Nội dung | Vai | Xử lý |
|---|---|---|---|
| LỜI | người dẫn/voice | R20 | lọc thấp 80 Hz, khử ồn nếu cần, nén nhẹ |
| NHẠC | nhạc nền | R16–R18 | ducking theo LỜI |
| SFX | whoosh, tick, chạm | R19 | đặt theo mốc hình |
| NỀN | room tone, không khí | R19 | rất nhỏ, lấp khoảng lặng sau khi cắt lời |
| MASTER | tổng | R21, R22 | loudnorm 2 lượt, giới hạn đỉnh |

## 3. Cách làm

### 3.1 Đo mẫu / bản dựng
```
ffmpeg -hide_banner -i x.mp4 -af ebur128 -f null - 2>&1 | findstr /C:"I:" /C:"LRA:"
```
(Git Bash: thay `findstr` bằng `grep -E "I:|LRA:"`.)

### 3.2 Tìm vị trí SFX trong mẫu (năng lượng cao tần)
```python
import librosa, numpy as np
y, sr = librosa.load('audio.wav', sr=22050); S = np.abs(librosa.stft(y, n_fft=1024, hop_length=256))
f = librosa.fft_frequencies(sr=sr, n_fft=1024); e = S[f > 4000].sum(0)
t = librosa.frames_to_time(np.arange(len(e)), sr=sr, hop_length=256)
dinh = [(round(t[i], 2), round(e[i] / np.median(e), 1)) for i in np.argsort(e)[::-1][:20]]
```
Đỉnh gấp >4× trung vị ngay tại cú cắt → nghi whoosh (pin 1147…: 6,12 s 14,1×; 30,12 s 8,6×). Đây là **nghi vấn**, phải nghe tai trước khi ghi là bài học.

### 3.3 Đặt SFX đúng đỉnh
Đo vị trí đỉnh của file SFX (`np.argmax(np.abs(y))/sr`), rồi `adelay = mốc_hình − đỉnh_sfx`:
```
ffmpeg -i hinh.mp4 -i whoosh.wav -filter_complex "[1:a]adelay=<ms>|<ms>,volume=0.7[s];[0:a][s]amix=inputs=2:normalize=0[a]" -map 0:v -map "[a]" -c:v copy ra.mp4
```
`normalize=0` để amix không tự hạ âm lượng các nguồn.

### 3.4 Ducking nhạc theo lời
```
ffmpeg -i nhac.wav -i loi.wav -filter_complex "[1:a]asplit[sc][l];[0:a][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[n];[n][l]amix=inputs=2:normalize=0[a]" -map "[a]" mix.wav
```
Khởi điểm: threshold 0,03, ratio 8, attack 20 ms, release 300 ms → nhạc giảm ~6–10 dB khi có lời (**đo lại** bằng ebur128 trên đoạn có lời/không lời).

### 3.5 Chuẩn độ to (2 lượt loudnorm)
```
ffmpeg -i mix.wav -af loudnorm=I=-18:TP=-1.5:LRA=11:print_format=json -f null -
ffmpeg -i mix.wav -af loudnorm=I=-18:TP=-1.5:LRA=11:measured_I=<..>:measured_TP=<..>:measured_LRA=<..>:measured_thresh=<..>:offset=<..>:linear=true -ar 48000 master.wav
```
Lượt 1 đo, lượt 2 áp tuyến tính. TP −1,5 là điểm khởi đầu chung, **chưa có nguồn chính thức** cho nền tảng (K35).

### 3.6 Nối nhạc khi cắt ngắn
Cắt ở beat (cutting-rhythm.md), nối 2 đoạn bằng `acrossfade=d=0.05` để không "tạch"; đuôi nhạc `afade=t=out:st=<cuối−1.5>:d=1.5`.

## 4. Đo kiểm
- ebur128 bản master: I trong ±1 LU mục tiêu Dũng duyệt.
- SFX: khoảng cách đỉnh cao tần (3.2 chạy trên bản dựng) tới mốc hình ≤ 1 khung.
- Ducking: độ to nhạc đoạn có lời thấp hơn đoạn không lời 6–10 dB.
- `kiem_vai_tro.py` mã SFX1–SFX3, NHAC1, LOI1, LOI2.

## 5. Lỗi hay gặp
- Riser giữa video (Dũng đã chê giây 16–17, K23).
- SFX đặt theo đầu file thay vì theo đỉnh file → lệch 2–5 khung.
- amix mặc định tự chia âm lượng → cả bài nhỏ đi.

## 6. Nguồn
- FFmpeg filters doc: `ebur128`, `loudnorm` (hướng dẫn 2 lượt), `sidechaincompress`, `amix`, `adelay`, `acrossfade`, `afade`.
- ITU-R BS.1770 (LUFS); EBU R128.
- librosa docs: `stft`, `fft_frequencies`.
- Pin 1147…: `do_mau_am.txt`, `PHAN_TICH.md` L10. K23–K26, K35; skill `music-audio-*` cho chi tiết từng vai.
