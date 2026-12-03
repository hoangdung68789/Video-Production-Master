# Footage: chọn, khung dọc, chống rung, phục hồi (R04 phân tích footage, R05 quay phim, R15 màu/phục hồi, R03 pipeline)

## 1. Cốt lõi
1. **Hiểu footage trước khi dựng** (CORE mục 21): mỗi clip ghi thời lượng, fps, độ phân giải, hướng chuyển động, đoạn dùng được, lỗi. Kịch bản dựng chọn từ bảng này, không từ trí nhớ.
2. **Chọn đoạn tốt hơn là sửa đoạn xấu.** Rung, nghiêng, nhoè → tìm đoạn khác trước; chỉ phục hồi khi không có lựa chọn.
3. **Mọi phục hồi là đánh đổi** (CORE mục 22): chống rung thì cắt viền/giảm nét; khử nhiễu thì mất chi tiết. A/B và đo trước khi áp cả bài.
4. **Không ghi đè footage gốc** (Preference #60): mọi bản sửa ra thư mục làm việc của job.

## 2. Bảng chẩn đoán → cách làm
| Lỗi | Đo | Sửa | Đánh đổi |
|---|---|---|---|
| Rung tay | `do_graph_chuyen_dong.py`: tốc độ dao động, nhãn lẫn lộn trong shot tĩnh | `vidstabdetect` → `vidstabtransform` (3.2) | cắt viền ~5–10 %, có thể "trôi" |
| Đường dọc nghiêng (K30) | trích khung, đo góc cạnh tường/khung cửa | `rotate=<rad>` + crop, hoặc `perspective` cho lệch phối cảnh | cắt viền |
| Nhiễu (quay tối) | xem khung phóng 200 % vùng tối | `hqdn3d=4:3:6:4` (nhẹ, nhanh) hoặc `nlmeans=s=3` (chậm, tốt hơn) | mất chi tiết vân gỗ |
| Nhấp nháy (đèn, timelapse) | `signalstats` YAVG dao động theo khung | `deflicker=size=5:mode=am` | — |
| Khung 16:9 cần 9:16 | bố cục chủ thể | crop theo chủ thể (3.3), không crop giữa mù quáng | mất 68 % khung |
| Chậm quá 0,5× trên footage 30 fps | — | dùng footage fps cao; hoặc trộn khung (graph-easing.md §4) | nhoè |
| Méo ống rộng | đường thẳng cong ở mép | `lenscorrection=k1=-0.1:k2=0` (thử dần) | mép mềm |
| Đen/đứng hình lỗi | `blackdetect`, `freezedetect` | cắt bỏ | — |

## 3. Cách làm

### 3.1 Lập bảng footage (R04)
```
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 clip.mp4
python studio/scripts/do_graph_chuyen_dong.py clip.mp4 --out <job>/phan_tich/<clip>/graph
```
Ghi vào bảng: clip, fps, kích thước, các shot con, nhãn chuyển động, đoạn dùng được (giây vào–ra), lỗi, hướng chuyển động (để nối cắt/whip có động cơ).

### 3.2 Chống rung 2 lượt (vid.stab có sẵn)
```
ffmpeg -i in.mp4 -vf vidstabdetect=shakiness=6:accuracy=15:result=tf.trf -f null -
ffmpeg -i in.mp4 -vf vidstabtransform=input=tf.trf:smoothing=20:zoom=5,unsharp=5:5:0.6 -c:a copy on_dinh.mp4
```
`smoothing` lớn = mượt hơn nhưng "trôi"; `zoom=5` cắt viền 5 %. Đo lại bằng graph: tốc độ trong shot tĩnh phải dưới ngưỡng `TINH` (2,5 %w/s).

### 3.3 Khung dọc theo chủ thể
Nếu chủ thể đứng yên: chọn x trung tâm theo khung trích → `crop=ih*9/16:ih:<x>:0,scale=1080:1920`. Chủ thể di chuyển: đặt 3–5 keyframe x, nội suy bằng biểu thức `crop=...:x='<a>+(<b>-<a>)*t/<T>'` hoặc dựng trong Remotion (`objectPosition` animate). Pan khung dọc dùng `easy_ease` như máy quay thật.

### 3.4 Thẳng đường dọc
Đo góc θ (độ) của cạnh tường trên khung trích; `rotate=-θ*PI/180:ow=iw:oh=ih:c=black` rồi crop phóng ~(1/cos θ + sin θ·tỉ lệ khung) để hết góc đen.

## 4. Đo kiểm
- Graph trước/sau chống rung; khung trích 200 % trước/sau khử nhiễu (đặt cạnh nhau).
- `ssim` so với gốc ở đoạn không cần sửa (không được thay đổi ngoài ý muốn).

## 5. Nguồn
- FFmpeg filters doc: `vidstabdetect`, `vidstabtransform`, `deshake`, `hqdn3d`, `nlmeans`, `deflicker`, `lenscorrection`, `perspective`, `blackdetect`, `freezedetect`, `signalstats`, `ssim` (đã xác nhận có trong FFmpeg máy này 03/12/2026).
- CORE mục 21, 22; K02, K30.
