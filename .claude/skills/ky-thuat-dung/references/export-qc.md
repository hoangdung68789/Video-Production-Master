# Xuất và soát (R24 render/xuất, R26–R27 soát, R23 ghép)

## 1. Cốt lõi
1. **Xuất đúng thông số một lần** (K34): MP4, H.264 High, yuv420p, BT.709, 1080p ~8 Mbps (24–30 fps), AAC 48 kHz stereo 384 kbps.
2. **Người dựng không tự soát bài của mình** (luật 8); soát trên file render thật, không trên timeline.
3. **Bằng chứng là số đo và khung trích từ file thật** (luật 7). `READY_FOR_OWNER_REVIEW` ≠ `OWNER_ACCEPTED`; không tự đăng.
4. **Chỉ giữ 2 bản sửa gần nhất + ghi `NHAT_KY_SUA.md`** (luật 11).

## 2. Cách làm

### 2.1 Xuất master (FFmpeg)
```
ffmpeg -i dung.mov -vf "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709" -c:v libx264 -profile:v high -pix_fmt yuv420p -b:v 8M -maxrate 10M -bufsize 16M -r 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 384k -ar 48000 -ac 2 -movflags +faststart master.mp4
```
Đã chạy thử 03/12/2026: **không có `setparams` thì ffprobe báo `color_primaries=unknown`** dù có cờ `-color_primaries` (nguồn không gắn nhãn); có `setparams` thì ra bt709 cả 3 trường.
Remotion: `npx remotion render <entry> <Comp> out/x.mp4 --codec h264 --crf 18` rồi chạy lệnh trên nếu cần đúng bitrate/màu.

### 2.2 Soát kỹ thuật
```
ffprobe -v error -show_entries stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,color_primaries,sample_rate,channels,bit_rate -of compact master.mp4
ffmpeg -i master.mp4 -af ebur128 -f null - 2>&1 | grep -E "I:|LRA:"
ffmpeg -i master.mp4 -vf blackdetect=d=0.1,freezedetect=d=0.5 -an -f null - 2>&1 | grep -E "black_|freeze_"
```

### 2.3 Soát nội dung (R26–R27)
- `do_graph_chuyen_dong.py master.mp4` → số cắt, độ dài shot, nhãn graph so với kế hoạch/bảng đồng bộ.
- Trích khung tại mọi mốc nhấn trong bảng đồng bộ (layer-sync.md) + khung đầu/cuối mỗi transition.
- `python studio/scripts/kiem_vai_tro.py` → `kiem_vai_tro.json` PASS trước khi gửi (luật 8, hook chặn).
- So bản sửa với bản trước: chỉ vùng được yêu cầu thay đổi (CORE mục 3; `ssim` trên đoạn ngoài phạm vi ≥ 0,98 khi mã hoá lại — ngưỡng đặt trước khi đo).

## 3. Nguồn
- K34, K35; CORE mục 3, 6.2, 7; THE_LUAT luật 7, 8, 11.
- FFmpeg docs: libx264 options, `-movflags +faststart`, `blackdetect`, `freezedetect`, `ssim`, `ebur128`.
