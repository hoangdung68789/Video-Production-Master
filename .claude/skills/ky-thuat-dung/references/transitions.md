# Chuyển cảnh (R07 chủ trì, R10 thiết kế hiệu ứng, R09 graph, R19 tiếng)

## 1. Cốt lõi
1. **Chuyển cảnh = graph + nhòe + tiếng, cùng một đỉnh.** Ba thứ phải trùng nhau trong ±1–2 khung, nếu không sẽ thấy "dán vào".
2. **Ngắn.** Mẫu pin 1147…: zoom-xoay ở 24,29 s và whip ở 37,5 s đều ~5–6 khung (~0,2 s) ở 24/30 fps. Transition dài hơn 0,4 s trong video nhịp nhanh làm hụt beat.
3. **Có động cơ** (K32): whip theo hướng có sẵn trong shot (máy đang lia, mép tường đi qua); zoom-in khi đi vào chi tiết/phòng mới.
4. **Phần lớn là cắt thẳng.** Mẫu pin 1147…: 52 cú cắt, chỉ 2–4 transition có hiệu ứng, đặt ở chỗ đổi đoạn (chuyển khu vực nhà). Transition là dấu chấm câu, không phải dấu phẩy.
5. **Luật K04 (tối đa 1 kiểu transition) vẫn còn hiệu lực** cho job của Dũng; mẫu pin 1147… dùng 2 kiểu — muốn dùng 2 kiểu phải hỏi Dũng (đang chờ quyết định).

## 2. Bảng kiểu chuyển cảnh
| Kiểu | Dùng khi | Thông số khởi điểm | Kiểm |
|---|---|---|---|
| Cắt thẳng | mặc định | — | không có 2 shot giống nhau liền nhau |
| Cắt trên hành động | người/cửa đang chuyển động | cắt giữa chuyển động | đà liền trong graph |
| Whip pan | đổi phòng cùng hướng di chuyển | 4–6 khung; tịnh tiến ±1,0–1,5 bề rộng khung; ease_in vào giữa, ease_out ra; nhòe hướng theo tốc độ | đỉnh tốc độ ở khung giữa, ảnh khung giữa nhoè ngang |
| Zoom-in (zoom-through) | đi vào chi tiết, cảnh mới gần hơn | shot A scale 1→1,6 ease_in 3 khung; shot B 1,6→1 ease_out (`day_tha`) 3 khung; nhòe hướng tâm | nhãn shot B `giam_toc`, zoom âm lớn ở khung đầu (pin 1147… −69,8 %/s) |
| Zoom + xoay | nhấn mạnh đổi đoạn | như zoom + xoay 8–15° rồi về 0 | khung giữa |
| Hoà tan (crossfade) | thời gian trôi, cảnh chậm, kết | 0,3–0,6 s; dùng ít trong BĐS nhịp nhanh | không có khung "ma" ở cảnh nhiều chi tiết |
| Che (mask/wipe theo vật) | cột, tường, người đi qua sát máy | mép che theo vật thật | khung trích |
| Match cut | hình dạng/hướng giống nhau giữa 2 cảnh | khớp vị trí vật chính ±3 % khung | chồng 2 khung 50 % |

## 3. Cách làm

### 3.1 Whip pan + nhòe trong Remotion (cách khuyên dùng)
```jsx
// đặt ở 2 shot kề nhau trong <Series>; T = 3 khung mỗi bên
const f = useCurrentFrame(); const W = 1080; const T = 3;
// cuối shot A (khung N-T..N-1): lao ra trái, tăng tốc
const p = interpolate(f, [N - T, N - 1], [0, 1], {easing: Easing.bezier(1/3, 0, 1, 1), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const x = -p * 1.2 * W;
const v = Math.abs(x - (-interpolate(f - 1, [N - T, N - 1], [0, 1], {easing: Easing.bezier(1/3,0,1,1), extrapolateLeft:'clamp', extrapolateRight:'clamp'}) * 1.2 * W));
// nhòe ngang tỉ lệ tốc độ: CSS filter không có blur 1 chiều → dùng SVG feGaussianBlur stdDeviation="sx 0"
<svg width="0" height="0"><filter id="whip"><feGaussianBlur stdDeviation={`${v * 0.35} 0`} /></filter></svg>
<AbsoluteFill style={{transform: `translateX(${x}px)`, filter: 'url(#whip)'}}><OffthreadVideo src={staticFile('a.mp4')} /></AbsoluteFill>
// đầu shot B: vào từ phải, ease_out (day_tha), nhòe giảm dần
```
Hệ số nhòe 0,35 × tốc độ (px/khung) là điểm khởi đầu **chưa kiểm** trên footage thật → dựng thử, trích khung giữa, chỉnh tới khi khớp độ nhoè ở `khung/chuyen_37s.png` của mẫu.

### 3.2 FFmpeg xfade (nhanh, khi không cần nhòe theo tốc độ)
```
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=slideleft:duration=0.2:offset=<dài_a-0.2>,format=yuv420p" -an ra.mp4
```
Các kiểu có sẵn: fade, slideleft/right, smoothleft, zoomin, circleopen, hblur, … `xfade` không có easing tuỳ biến và không nhòe theo chuyển động → chỉ dùng cho bản nháp hoặc hoà tan. Hai đầu vào phải cùng kích thước, fps, timebase.

### 3.3 Zoom-through bằng Python (ảnh tĩnh/kiểm nhanh)
`graph_ease.py push` cho từng nửa: nửa A `--ease ease_in --tu 1 --den 1.6 --giay 0.1 --expo`, nửa B `--ease day_tha --tu 1.6 --den 1 --giay 0.1 --expo`, rồi nối. Thêm nhòe hướng tâm bằng cách trộn 4–6 bản scale lệch nhau (không có filter zoom-blur sẵn trong FFmpeg).

## 4. Phối với lớp khác
- **Beat:** khung giữa transition (đỉnh tốc độ) = onset mạnh.
- **SFX (R19):** whoosh bắt đầu ~2–4 khung trước, đỉnh tại khung giữa. Pin 1147…: năng lượng >4 kHz vọt 14,1× ở 6,12 s và 8,6× ở 30,12 s ngay cú cắt (nghi whoosh, **chưa nghe xác nhận**).
- **Chữ:** không có chữ trong 0,2 s transition; chữ của cảnh mới hiện sau khi camera đã "thả".

## 5. Đo kiểm
- `do_graph_chuyen_dong.py` trên bản dựng: transition phải ra 1 điểm cắt + shot sau có `dinh_tai` ở khung đầu, nhãn `giam_toc`.
- Trích từng khung quanh transition (`ffmpeg -ss <t-0.15> -i ra.mp4 -frames:v 9 k_%02d.png`), ghép cạnh khung mẫu cùng loại.

## 6. Lỗi hay gặp
- Whip không có động cơ (lia ngược hướng chuyển động trong shot).
- Hiệu ứng chuyển cảnh mỗi cú cắt.
- Nhòe cố định không theo tốc độ → khung đầu/cuối transition cũng mờ.

## 7. Nguồn
- Pin 1147…: `PHAN_TICH.md` L03, L05, L06; `khung/chuyen_24s.png`, `khung/chuyen_37s.png`.
- FFmpeg filters doc: `xfade`, `gblur`, `dblur`.
- Remotion docs: `<Series>`, `interpolate`, `OffthreadVideo`; SVG `feGaussianBlur` stdDeviation 2 giá trị (MDN).
- Bài học K04, K32 trong `HO_SO_KIEN_THUC.md`.
