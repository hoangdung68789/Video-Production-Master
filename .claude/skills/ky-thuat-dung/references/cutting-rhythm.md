# Nhịp cắt (R08 chủ trì nhịp, R07 dựng, R06 khung câu chuyện)

## 1. Cốt lõi
1. **Nhịp là lưới thời gian của cả video.** Đo beat nhạc và mốc lời trước, rồi mới chọn shot. Không chọn shot đẹp rồi "nhét" vào nhạc.
2. **Độ dài shot đổi theo đoạn cảm xúc, không đều cả bài.** Mẫu pin 1147…: hook giữ 5,17 s (để người dẫn nói câu mở), đoạn tour 21–45 s cắt đều 0,83 s = 1 beat 72 BPM, kết chậm lại cho lời mời.
3. **Cắt hơi trước beat, không đúng beat.** Mẫu pin 1147… cắt ~0,1 s trước **beat librosa** (lệch có dấu trung vị +0,099 s; khoảng cắt → beat 0,149 s so với mốc ngẫu nhiên 0,215 s). Không lấy onset làm căn cứ: onset mạnh dày ~3,5/s nên mốc ngẫu nhiên cũng gần onset như cú cắt thật (0,102 vs 0,102 s). Mắt cần ~2–3 khung để nhận cảnh mới, nên cảnh mới "đã có mặt" khi tai nghe beat. 4/12 mẫu đã đo cắt bám beat (1147, 442, 692, 127); các mẫu còn lại cắt theo lời.
4. **Lời thắng nhạc.** Đoạn có lời: cắt ở khoảng nghỉ giữa câu/cụm từ, không cắt giữa từ. Nhạc chỉ quyết định nhịp ở đoạn B-roll không lời.
5. **Mỗi cú cắt phải đổi thông tin** (góc, cỡ cảnh, phòng, hướng chuyển động). Hai shot giống nhau cắt nhau = giật (jump cut) ngoài ý muốn.

## 2. Bảng độ dài shot (đo trên 12 mẫu đã tải, `studio/knowledge/mau-da-phan-tich/README.md`)
| Kiểu video | Shot trung vị đo được | Ghi chú |
|---|---|---|
| Tour BĐS nhịp nhanh, nhạc (pin 1147…) | 0,79 s | lưới beat |
| Tour BĐS "SOLD" (pin 774…) | 0,93 s | |
| Luxury reel, kinetic chữ (pin 1100…) | 1,64 s | chữ cần thời gian đọc |
| Môi giới giới thiệu (pin 1023…, 1123…, 838…) | 1,43–1,75 s | có người nói |
| Tessabella (pin 442…) | 2,21 s | sang, chậm |
| Đất nền drone (pin 991…) | ~1 shot 18,2 s | một đường bay dài |
| Talking-head match cut (pin 692…) | 1,60 s | |
Đây là số **đo**, không phải chuẩn. Job nào theo mẫu nào do Dũng chọn (policy OWNER-REUSE-20261203).

## 3. Cách làm

### 3.1 Lấy beat và onset (librosa, đã có trong venv)
```python
import librosa, numpy as np
y, sr = librosa.load('nhac.wav', sr=22050, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units='time')
onset_env = librosa.onset.onset_strength(y=y, sr=sr)
onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, units='time')
strong = [t for t in onsets if onset_env[librosa.time_to_frames(t, sr=sr)] > np.percentile(onset_env, 85)]
print(float(np.atleast_1d(tempo)[0]), beats[:8], strong[:8])
```
- Tempo librosa có thể ra nửa/gấp đôi (pin 1147…: 71,8 BPM, có thể là 144). Nghe lại hoặc so khoảng cách cắt thật để chọn.
- "Onset mạnh" (≥ phân vị 85) là điểm nên đặt cú cắt nhấn hoặc transition; beat thường là lưới cắt đều.

### 3.2 Lập danh sách cắt
```python
LECH = 0.1                       # cắt trước beat librosa (mẫu pin 1147… +0,099 s; 442 +0,069 s) — đo lại theo mẫu Dũng chọn
MOI = 1                          # cắt mỗi 1 beat; đoạn chậm dùng 2 hoặc 4
cat = [round(b - LECH, 3) for b in beats[::MOI] if b - LECH > 0]
# đoạn có lời: dời cú cắt về khoảng nghỉ gần nhất của lời (mốc từ faster_whisper, xem text-captions.md)
```
Sau đó gán shot cho từng khoảng `[cat[i], cat[i+1])` theo khung câu chuyện (R06): mở rộng → chi tiết → người → điểm bán.

### 3.3 Dựng bằng FFmpeg (cắt thẳng)
Tạo `ds.txt` cho concat demuxer, mỗi shot cắt sẵn đúng độ dài để tránh lệch keyframe:
```
ffmpeg -ss <vào> -i shot.mp4 -t <dài> -an -c:v libx264 -crf 16 -r 30 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" s01.mp4
ffmpeg -f concat -safe 0 -i ds.txt -c copy hinh.mp4
```
Đặt `-ss` trước `-i` + mã hoá lại thì cắt chính xác khung; `-c copy` khi cắt sẽ lệch về keyframe gần nhất.

### 3.4 Dựng trong Remotion
`<Series>` với `durationInFrames = round(dài * fps)`; mốc cắt lấy từ danh sách 3.2. Làm tròn khung tích luỹ (lấy `round(cat[i]*fps)` rồi trừ nhau) để không trôi nhịp sau 30 s.

## 4. Tuỳ biến
- **Tăng tốc dần** (dồn tới cao trào): 2 beat/shot → 1 beat → nửa beat ở 3–4 shot cuối trước điểm nhấn.
- **Nín thở:** bỏ 1–2 beat không cắt ngay trước câu quan trọng, rồi cắt mạnh vào onset lớn.
- **Cắt theo hành động:** cắt lúc chuyển động đang diễn ra (cửa đang mở) thì nối shot mượt hơn cắt lúc đứng yên.

## 5. Đo kiểm
- `python studio/scripts/do_graph_chuyen_dong.py ban_dung.mp4 --out <d>/graph` → số cắt, độ dài shot, so với danh sách 3.2 (lệch ≤ 1 khung).
- Lệch cắt–beat và đối chứng ngẫu nhiên: `python studio/scripts/do_mau_am.py <thư mục có video.mp4 + graph/shots.json>` → `do_mau_am.txt` dòng "khoảng cách cắt → beat: thật … ngẫu nhiên …; lệch có dấu …". Cắt bám beat khi "thật" nhỏ hơn "ngẫu nhiên" rõ rệt; lệch có dấu (dương = cắt trước beat) gần `LECH`. So khoảng cách với onset chỉ có nghĩa khi onset thưa.
- Soát khung trích hai bên mỗi cú cắt (`cap_cat.png`): không có 2 shot gần giống nhau liền nhau.
- Giới hạn: script đếm thừa cắt ở video nhiều chữ/đồ hoạ trên nền phẳng (pin 1086…) — soát mắt.

## 6. Lỗi hay gặp
- Lấy tempo librosa làm tuyệt đối → cắt nửa nhịp cả bài.
- Cắt đều từ đầu tới cuối → mệt, không có cao trào.
- Cắt giữa từ của người nói.

## 7. Nguồn
- Số đo 12 mẫu: `studio/knowledge/mau-da-phan-tich/README.md`, pin 1147…: `PHAN_TICH.md` L02, `do_mau_am.txt`.
- librosa docs: `beat.beat_track`, `onset.onset_detect`, `onset.onset_strength`.
- FFmpeg docs: concat demuxer; ghi chú seek `-ss` trước/sau `-i`.
- Walter Murch, *In the Blink of an Eye* — thứ tự ưu tiên khi cắt (cảm xúc > câu chuyện > nhịp > …).
