# Graph — đường cong chuyển động (R09 chủ trì, R08 nhịp, R07 khi đổi tốc độ clip)

## 1. Cốt lõi (đọc trước)
1. **Graph không phải trang trí, nó là cảm giác lực.** Cùng một zoom 1→1,3 trong 2 s: đường thẳng = máy móc; Easy Ease = máy quay có người cầm; "đẩy rồi thả" = bị hút vào; spring nảy = vui, đồ hoạ. Chọn đường cong theo cảm xúc của câu lời ở đoạn đó (K-row của vai R09), không chọn theo thói quen.
2. **Đỉnh tốc độ là điểm mắt nhìn thấy nhất → đặt nó vào beat, cú cắt, hoặc chữ quan trọng.** Graph đúng nhưng đỉnh lệch beat vẫn thấy "hụt".
3. **Có 2 loại graph:** *value graph* (giá trị theo thời gian, nhìn thấy độ cong) và *speed graph* (tốc độ theo thời gian, nhìn thấy đỉnh). Thiết kế bằng speed graph, kiểm bằng số đo tốc độ.
4. **Zoom/scale phải nội suy theo log.** Zoom tuyến tính 1→2,2 nhìn như chậm dần (đã đo: nhãn `giam_toc`); nội suy log thì mắt thấy đều (nhãn `deu`). Mọi thuộc tính nhân (scale, zoom máy, độ mờ dạng nhân) đều vậy.
5. **Ra nhanh hơn vào.** Phần tử rời khung thường dùng 60–70 % thời lượng của lúc vào (quy ước motion design; chưa đo trên mẫu Dũng chọn — đo trước khi áp).

## 2. Bảng đường cong — chọn theo mục đích
Tất cả có sẵn trong `studio/scripts/graph_ease.py` (`PRESET[...]`) và tương đương Remotion. Hình: [images/easing-curves.png](images/easing-curves.png) (giá trị trái, tốc độ phải).

| Tên PRESET | Định nghĩa | Speed graph | Dùng khi | Remotion |
|---|---|---|---|---|
| `linear` | t | phẳng | timelapse, trôi nền, chữ chạy đều; zoom nhớ dùng log | `Easing.linear` hoặc không truyền easing |
| `easy_ease` | bezier(1/3,0,2/3,1) | chuông đối xứng | push/pan "có người cầm máy", mặc định an toàn | `Easing.bezier(1/3,0,2/3,1)` |
| `ease_in` | bezier(1/3,0,1,1) | tăng dần, đỉnh ở cuối | phần tử **rời** khung, lấy đà vào cú cắt | `Easing.bezier(1/3,0,1,1)` |
| `ease_out` | bezier(0,0,2/3,1) | đỉnh đầu, chậm dần | phần tử **vào** khung, chữ đáp xuống | `Easing.bezier(0,0,2/3,1)` |
| `day_tha` | bezier(0.05,0.7,0.1,1) | đỉnh ngay khung đầu, ~25 % thời gian đã đi ~83 % quãng | sau cú cắt: hút vào cảnh mới rồi "thả" cho cảnh thở (mẫu pin 1147… mở shot ~0,2 s mạnh) | `Easing.bezier(0.05,0.7,0.1,1)` |
| `expo_out` | bezier(0.16,1,0.3,1) | gần giống day_tha, dịu hơn | UI, thẻ thông tin, icon | `Easing.bezier(0.16,1,0.3,1)` hoặc `Easing.out(Easing.exp)` |
| `css_ease` | bezier(0.25,0.1,0.25,1) | lệch về đầu | chuyển trạng thái nhỏ | `Easing.ease` |
| `back_out` | out(back(1.70158)) | vượt đích rồi về | icon/nhãn "bật" ra; không dùng cho máy quay | `Easing.out(Easing.back(1.70158))` |
| `elastic_out` | elastic(1) | dao động tắt dần (đỉnh 1,066 ở t≈0,63) | đồ hoạ vui; tránh với BĐS cao cấp | `Easing.elastic(1)` |
| `bounce_out` | bounce | nảy 3–4 lần | gần như không dùng trong BĐS | `Easing.bounce` |
| `steps4` | 4 bậc | bậc thang | đếm số giật, stop-motion | `Math.floor` tự viết |
| `spring_mem` | spring damping 200 | như ease_out, không vượt | chữ/khung "có trọng lượng" mà không nảy | `spring({frame,fps,config:{damping:200}})` |
| `spring_nay` | spring damping 10 (mặc định Remotion) | vượt ~vài %, dao động | icon pop, sticker | `spring({frame,fps})` |

Bezier tuỳ ý: `lay('bezier(x1,y1,x2,y2)')`. x1, x2 phải nằm trong [0,1] (hàm báo lỗi nếu sai).

### Đổi từ After Effects sang số bezier
- AE "Easy Ease" = tốc độ 0, influence 33,33 % hai bên → `bezier(1/3,0,2/3,1)`.
- Influence ra keyframe đầu = x1; influence vào keyframe sau = 1 − x2. Ví dụ influence 80 % vào keyframe sau, keyframe đầu linear: `bezier(0,0,0.2,1)` (dốc gắt ở đầu, rất dịu ở cuối).
- Kéo influence càng dài → phần chậm càng dài, đỉnh tốc độ càng cao (cùng quãng đường, ít thời gian để đi).

## 3. Cách làm bằng công cụ thật

### 3.1 Remotion (đã chạy, đo lại khớp) — mẫu đầy đủ: [remotion-graph-demo.jsx](remotion-graph-demo.jsx)
```jsx
import {interpolate, Easing, spring, useCurrentFrame, useVideoConfig} from 'remotion';
const f = useCurrentFrame(); const N = 60;               // 2 s ở 30 fps
// Zoom nội suy log + đẩy-thả
const zoom = Math.exp(interpolate(f, [0, N - 1], [Math.log(1), Math.log(1.3)],
  {easing: Easing.bezier(0.05, 0.7, 0.1, 1), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
// Pan Easy Ease
const x = interpolate(f, [0, N - 1], [-300, 300], {easing: Easing.bezier(1/3, 0, 2/3, 1), extrapolateRight: 'clamp'});
// Chữ vào bằng spring không nảy, trễ 6 khung
const {fps} = useVideoConfig();
const s = spring({frame: f, fps, delay: 6, config: {damping: 200}});
```
Render: `cd toolkit && npx remotion render <entry.jsx> <Comp> out/x.mp4`. Số đo bằng chứng (`toolkit/out/graph-thu-do`): shot zoom đẩy-thả `giam_toc` TB 21,06 %/s, giống hệt bản dựng bằng Python; shot pan Easy Ease `cham_nhanh_cham` đỉnh 85,33 %w/s đúng giữa shot.

### 3.2 Python + OpenCV (ảnh tĩnh/ảnh bất động sản → push-in)
```
python studio/scripts/graph_ease.py push anh.jpg ra.mp4 --ease day_tha --tu 1 --den 1.3 --giay 2 --fps 30 --expo
python studio/scripts/graph_ease.py ve <thu_muc>      # vẽ lại bảng đường cong
```
`--expo` = nội suy log. Không có `--expo` thì zoom chậm dần dù chọn `linear`.

### 3.3 FFmpeg (không có đường cong sẵn → viết biểu thức)
zoompan chỉ nhận biểu thức; tự viết Easy Ease bằng smoothstep `t*t*(3-2*t)` (gần Easy Ease, không trùng tuyệt đối):
```
ffmpeg -loop 1 -i anh.jpg -vf "scale=4320:-1,zoompan=z='exp(log(1.3)*(on/59)*(on/59)*(3-2*(on/59)))':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=60:s=1080x1920:fps=30" -frames:v 60 -pix_fmt yuv420p ra.mp4
```
Đã chạy thử 03/12/2026: lệnh trên ra 2,0 s, đo lại nhãn zoom `cham_nhanh_cham`, TB 13,22 %/s (đúng thiết kế). Phóng ảnh lên 4× trước zoompan để bớt rung do làm tròn toạ độ (lỗi zoompan hay gặp). Đường cong khác smoothstep → dùng 3.1 hoặc 3.2.

## 4. Speed ramp (đổi tốc độ clip) — R07 + R09
**Mục đích:** nhấn một khoảnh khắc (chậm lại ở chi tiết đẹp), hoặc nối hai shot bằng đà (nhanh vào cú cắt).
**Thiết kế:** vẽ hồ sơ tốc độ `giây_ra:tốc_độ`, ví dụ `0:2,0.9:2,1.1:0.3,1.9:0.3,2.1:2` = chạy 2× → hãm trong 0,2 s → 0,3× trong 0,8 s → tăng lại. Đoạn chuyển tốc độ đi theo đường cong (`--ease`).
```
python studio/scripts/graph_ease.py remap clip.mp4 ra.mp4 --toc "0:2,0.9:2,1.1:0.3,1.9:0.3,2.1:2" --ease easy_ease
```
- Mặc định trộn 2 khung kề (Frame Mix của AE) khi rơi giữa khung; `--khong-tron` để giữ khung cứng (Frame Sampling, nhìn giật kiểu "stutter").
- Chậm dưới ~0,5× với footage 30 fps sẽ thấy lặp/nhoè. Có footage 60/120 fps thì dùng nó cho đoạn chậm. Nội suy chuyển động (`ffmpeg -vf minterpolate=fps=60:mi_mode=mci`) dễ vỡ ở mép vật và vật che nhau — **chưa kiểm** trên footage BĐS; luôn A/B với Frame Mix.
- Bằng chứng (`test_graph_ease.py`): hồ sơ trên đo lại được nhãn `nhanh_cham_nhanh`, đoạn chậm 1,0–2,0 s đúng vị trí thiết kế.

## 5. Phối với các lớp khác
| Ghép với | Quy tắc làm | Kiểm |
|---|---|---|
| Beat nhạc (R16–R18) | đỉnh tốc độ của push/whip trùng beat ±1 khung; mẫu pin 1147… cắt ~0,1 s trước onset mạnh | so `dinh_tai` trong `shots.json` với danh sách beat librosa |
| Cú cắt (R07) | shot trước `ease_in` vào cắt, shot sau `day_tha`/`ease_out` ra khỏi cắt → đà liền | đồ thị `graph.png` không có hố tốc độ ở điểm cắt |
| Chữ (R13, R14) | chữ hiện khi camera đã "thả" (sau ~25–40 % shot), không hiện lúc camera đang ở đỉnh tốc độ | khung trích ở mốc chữ hiện: ảnh không nhoè |
| SFX (R19) | whoosh đặt sao cho đỉnh năng lượng trùng đỉnh tốc độ | phổ cao tần đỉnh ±2 khung với `dinh_tai` |
| Nhoè (R10) | độ nhoè tỉ lệ tốc độ (xem effects-vfx.md), không cố định | khung giữa transition |

## 6. Đo kiểm (bắt buộc trước khi nộp)
```
python studio/scripts/do_graph_chuyen_dong.py ban_dung.mp4 --out <thu_muc>/graph
```
Đọc `shots.json`: mỗi shot có `nhan_toc_do`, `nhan_zoom`, `dinh_tai`, `doan_cham`. Nhãn phải khớp đường cong đã chọn:
| Đã dùng | Nhãn mong đợi |
|---|---|
| easy_ease (pan hoặc zoom log) | `cham_nhanh_cham` |
| ease_in | `tang_toc` |
| day_tha / ease_out / expo_out | `giam_toc` |
| linear + zoom log | `deu` |
| speed ramp nhanh-chậm-nhanh | `nhanh_cham_nhanh` + `doan_cham` đúng giây |
Giới hạn: script đo **cả khung**; chuyển động của chữ, icon, layer nhỏ không đo được → kiểm bằng khung trích dày (0,04 s).

## 7. Lỗi hay gặp
- Zoom tuyến tính không log → thấy chậm dần ở cuối (đo được).
- Easing giống nhau cho mọi layer → cả màn "cùng thở", trông máy móc. Lệch nhau 2–4 khung (stagger) và khác đường cong theo vai.
- Đỉnh tốc độ rơi lúc chữ đang hiện → chữ khó đọc.
- preview-v2 cũ (job đã giao) đo ra chuyển động tuyến tính vì không gắn easing — ví dụ lỗi, không phải mẫu.

## 8. Nguồn
- Adobe After Effects Help: "Speed graph", "Easy Ease" (influence 33,33 %), "Frame blending" (Frame Mix / Pixel Motion).
- Remotion docs: `Easing` (bezier, back, elastic, bounce, in/out/inOut), `spring()` (damping 10, mass 1, stiffness 100 mặc định; overshootClamping; delay; durationInFrames).
- GSAP docs: ExpoScaleEase (lý do nội suy scale theo log).
- Đo trên máy: `studio/scripts/test_graph_ease.py` (16 test, 03/12/2026), `toolkit/out/graph-thu-do/shots.json`.
