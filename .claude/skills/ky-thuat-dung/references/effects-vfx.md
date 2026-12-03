# Hiệu ứng thị giác (VFX) — cấu trúc, thành phần, công cụ, cách dùng, lúc dùng (R10 thiết kế, R11 kỹ sư, R12 VFX/che; phối R07, R09, R14, R15, R19)

> Bản 04/12/2026 (TC-20261203-06), mở rộng từ bản cũ (sao lưu: `studio/knowledge/audit/TC-20261203-06/backup/effects-vfx.md.truoc-0412`).
> Mọi kỹ thuật ghi "đã chạy" đều đã render thật: `toolkit/graph-thu/vfx.jsx` (= `remotion-vfx-demo.jsx`) → `toolkit/out/vfx-thu.mp4`.
> Ảnh khung đỉnh của 9 hiệu ứng: `images/vfx-demo-frames.png`.

## 0. Hiểu nhầm hay gặp
- "Hiệu ứng" không phải là thứ thêm vào cho đẹp. Mỗi hiệu ứng phải trả lời được: **vì sao có nó, ở đâu, lúc nào, mạnh bao nhiêu, kết thúc ra sao.** Không trả lời được → không dùng.
- Cùng một tên có thể là nhiều thứ khác nhau. Ví dụ "glow" có thể là quầng sáng quanh chữ, bloom của vùng sáng, hay đèn neon. Khi Dũng nói tên hiệu ứng, AI phải đối chiếu khung mẫu và hỏi lại nếu không rõ (luật 2).
- Hiệu ứng không đứng yên. Độ mạnh luôn đi theo graph **vào → đỉnh → ra** (graph-easing.md). Hiệu ứng bật/tắt cứng 1 khung là lỗi.
- **Cấm:** chớp trắng và rung khung (K04); mẫu card AI (policy OWNER-VIDEO-STYLE-20261201).

## 1. Một hiệu ứng gồm 8 thành phần
| # | Thành phần | Câu hỏi phải trả lời | Ví dụ |
|---|---|---|---|
| 1 | Động cơ (lý do) | Cái gì trong cảnh/lời/nhạc gây ra hiệu ứng? | máy lao nhanh → nhòe; chữ "xuất hiện như phép" → kính |
| 2 | Vùng tác động | Cả khung, một vật, chữ, hay vùng mask? | che biển số = vùng bbox; vignette = cả khung |
| 3 | Loại | Thuộc họ nào (mục 2)? | nhòe hướng, bloom, grain… |
| 4 | Tham số | Con số nào điều khiển độ mạnh? | blur 18 px; displacement 40; opacity 0,6 |
| 5 | Đường cong thời gian | Vào bao nhiêu khung, đỉnh ở đâu, ra bao nhiêu khung, ease gì? | 0 → 18 → 0 px trong 32 khung, ease in-out |
| 6 | Cách trộn | Hiệu ứng trộn với lớp dưới bằng chế độ nào, đậm bao nhiêu? | screen (cộng sáng), overlay (tăng tương phản), normal |
| 7 | Vị trí trong ngăn xếp lớp | Nằm trên/dưới lớp nào? | grain trên màu, dưới chữ; che riêng tư trên cùng |
| 8 | Đồng bộ | Khớp với cắt, beat, lời, SFX nào? | đỉnh nhòe = đỉnh tốc độ = đỉnh whoosh |

Thiếu thành phần 1 → bỏ hiệu ứng. Thiếu 4 hoặc 5 → chưa làm được, phải đo mẫu (mục 4).

## 2. Bản đồ 7 họ hiệu ứng
| Họ | Hiệu ứng | Mục đích | Dùng khi | Không dùng khi | Tên trong AE / CapCut | Công cụ trên máy | Trạng thái |
|---|---|---|---|---|---|---|---|
| **Nhòe** | nhòe hướng (motion blur) | che khoảng trống khi lao nhanh, tạo cảm giác lực | whip, trượt khung, vật bay nhanh | cảnh chậm, cảm xúc lắng | Directional Blur, Motion Tile / Blur "Motion" | SVG `feGaussianBlur stdDeviation="σx 0"`; FFmpeg `dblur` | **đã chạy** |
| | nhòe phóng (zoom/radial blur) | lao vào/ra một điểm, nhấn mạnh | punch-in theo beat, chuyển cảnh lao vào | khung đã sáng (làm cháy sáng) | Radial Blur (Zoom) / Zoom Blur | 8 bản phóng chồng nhau (mục 3) | **đã chạy** |
| | mờ nét (defocus, rack focus) | đổi cảnh mềm, dời chú ý | chuyển ý nhẹ, đưa mắt từ nền sang chữ | nhịp nhanh dồn dập | Camera Lens Blur / Blur | CSS `blur()`; FFmpeg `gblur` | **đã chạy** |
| | nhòe đều nền | tách chữ khỏi nền rối | chữ dài cần đọc | nền đã đơn giản | Gaussian Blur | FFmpeg `gblur=sigma=8` | **đã chạy** |
| **Ánh sáng** | glow / bloom | vùng sáng toả, cảm giác sang, mơ | đèn, nắng, neon, chữ phát sáng | khung đã cháy sáng | Glow / Bloom | screen + blur (mục 3); FFmpeg split+gblur+blend | **đã chạy** |
| | light leak | ấm, hoài niệm, mở đầu mềm | hook, chuyển chương, lifestyle | nội dung kỹ thuật, số liệu | Light Leak overlay / "Leak" | gradient + screen (mục 3) | **đã chạy** |
| | vignette | dồn mắt vào giữa | gần như mọi cảnh, rất nhẹ | khung có chữ sát mép | Vignette | FFmpeg `vignette=PI/5`; CSS radial-gradient | **đã chạy** |
| | lens flare | nắng lóa thật | máy quay ngược nắng | không có nguồn sáng trong cảnh | Lens Flare / Optical Flares | chưa có công cụ | chưa có |
| **Bề mặt** | grain (hạt phim) | thống nhất footage khác nguồn, chất phim | ghép nhiều nguồn, collage (mẫu 1086) | footage đã nhiễu | Noise / Film Grain | SVG `feTurbulence` đổi seed mỗi khung; FFmpeg `noise` | **đã chạy** |
| | tách màu (chromatic aberration) | cảm giác ống kính, giật mạnh | đỉnh chuyển cảnh nhanh, 3–6 khung | kéo dài cả cảnh, chữ cần đọc | RGB Split / Chromatic | SVG feColorMatrix + feOffset; FFmpeg `chromashift` | **đã chạy** |
| | glitch | lỗi số, công nghệ | chủ đề công nghệ, Dũng chọn | BĐS sang trọng (mặc định) | Glitch | chưa dựng | chưa có |
| **Biến dạng** | kính / nước (displacement) | chữ hiện như qua kính, kỳ ảo | chữ vào, nhấn từ khoá (mẫu 1147) | chữ dài, phụ đề | Displacement Map / Turbulent Displace | SVG `feTurbulence` + `feDisplacementMap` | **đã chạy** |
| **Che / tách lớp** | che riêng tư bám vật | luật K27 (biển số, số nhà, người lạ) | luôn, khi có thông tin riêng | — | Mask + Blur / Mosaic | Remotion clipPath + blur (mục 3); FFmpeg crop+gblur+overlay; OpenCV `TrackerMIL` | **đã chạy** |
| | chữ/đồ hoạ sau vật | chiều sâu (K37) | chữ to sau người, sau mái | mask không sạch | Roto Brush / Remove BG | GrabCut (typography.md mục 4) | đã chạy với người |
| **3D / không gian** | đồ hoạ bám mặt đất, camera track | thông tin gắn vào không gian thật (mẫu 991) | flycam BĐS, ranh đất, diện tích | máy rung mạnh | 3D Camera Tracker | Blender MCP; three.js | chưa kiểm |
| **Thời gian** | speed ramp, frame blend, freeze | nhịp, nhấn khoảnh khắc | xem graph-easing.md | — | Time Remap / Speed Curve | `graph_ease.py remap` | đã chạy |

## 3. Code đã chạy (Remotion 4.0.547, 540×960, 30 fps, 9 cảnh × 45 khung)
Số đo trích từ video render thật (`toolkit/out/vfx-thu.mp4`, 405 khung). "Laplacian" là độ nét (càng nhỏ càng mờ). Cả khung đều có thanh nhãn chữ nét, nên Laplacian giảm ít hơn thực tế ở vùng ảnh.

| # | Hiệu ứng | Cách làm | Tham số + graph | Đo ở đỉnh (đầu → đỉnh) | Ghi chú |
|---|---|---|---|---|---|
| 1 | Nhòe hướng | trượt `translateX` + `feGaussianBlur stdDeviation={0.35·v} 0` | v = px/khung tính từ đạo hàm vị trí; ease in-out 14 khung | Laplacian 297 → 242 | nhòe tự lớn/nhỏ theo tốc độ, không cần keyframe riêng |
| 2 | Nhòe phóng | ảnh gốc scale 1→1,25 + 8 bản scale thêm 2,5 %/bản, opacity 0,22, screen | đỉnh khung 20 | sáng TB 107 → **167 (+56 %)** | screen làm cháy sáng → dùng normal blend hoặc opacity ≤ 0,12 |
| 3 | Mờ nét chuyển cảnh | `blur(18·k)` + brightness +15 % + scale +4 %, đổi ảnh ở đỉnh | k: 0→1→0 trong 32 khung | Laplacian 340 → 227 | đổi ảnh đúng khung mờ nhất nên mắt không thấy cú cắt |
| 4 | Kính / nước trên chữ | `feTurbulence fractalNoise 0.02 0.06` → `feDisplacementMap` | scale 40 → 0 trong 12 khung, ease-out cubic | chữ méo → sắc lại | chữ phải sắc đúng lúc nói xong âm đầu |
| 5 | Bloom | bản sáng `brightness 1.4 contrast 3 blur 14` chồng screen | opacity 0 → 0,8 → 0 | sáng TB 107 → **149 (+39 %)** | khung mẫu đã sáng → giảm opacity ≤ 0,4 |
| 6 | Light leak | radial-gradient cam #FF963C → đỏ, screen | trôi −30 % → 110 % ngang; opacity 0→1→0 | sáng TB 107 → 120 | vệt phải trôi, không đứng yên |
| 7 | Tách màu | tách R/G/B bằng `feColorMatrix`, R `feOffset +d`, B `−d`, trộn screen | d 0 → 8 → 0 px trong 24 khung | lệch R−B TB 28,9 → 37,8 | chỉ 3–6 khung ở đỉnh chuyển cảnh |
| 8 | Vignette + grain | radial-gradient tối 0,65 ở mép + `feTurbulence baseFrequency 0.9`, seed đổi mỗi khung, overlay 0,45 | cố định cả cảnh | sáng 99 → 99 | grain phải đổi mỗi khung, không thì thành vết bẩn đứng yên |
| 9 | Che bám vật | bản blur 20 cắt bằng `clipPath inset` theo bbox nội suy 3 keyframe, mở rộng 15 % | bbox 138×81 | ngoài bbox không đổi (Laplacian 374 → 370) | vật thật dùng toạ độ từ tracker (mục 6) |

## 4. FFmpeg (đã chạy 04/12/2026 trên khung mẫu 1100 @13 s)
```
ffmpeg -i in -vf "dblur=angle=0:radius=20" out        # nhòe hướng (0 = ngang)
ffmpeg -i in -vf "gblur=sigma=8" out                   # nhòe đều
ffmpeg -i in -vf "vignette=PI/5" out                   # vignette (PI/6 nhẹ … PI/4 mạnh)
ffmpeg -i in -vf "noise=alls=6:allf=t" out             # grain đổi theo thời gian
ffmpeg -i in -vf "chromashift=crh=6:cbh=-6" out        # tách màu R +6, B −6 px
ffmpeg -i in -filter_complex "split[a][b];[b]gblur=sigma=14,curves=all='0/0 0.6/0.2 1/1'[g];[a][g]blend=all_mode=screen:all_opacity=0.6" out   # bloom: chỉ vùng sáng toả
ffmpeg -i in -vf "split[a][b];[b]crop=W:H:X:Y,gblur=sigma=20[c];[a][c]overlay=X:Y" out   # che vùng tĩnh
```
FFmpeg hợp với hiệu ứng **cả khung, cố định** (grain, vignette). Hiệu ứng có graph theo khung (nhòe theo tốc độ, kính trên chữ, che bám vật) → làm trong Remotion.

## 5. Lúc nào dùng gì (tình huống → hiệu ứng)
| Tình huống trong video | Hiệu ứng hợp | Mẫu đã đo | Lưu ý |
|---|---|---|---|
| Chuyển cảnh nhanh theo beat | nhòe hướng hoặc nhòe phóng, đỉnh = beat, + whoosh | 1147 (whip), 774 | ≤ 8 khung |
| Chuyển ý nhẹ, cảm xúc lắng | mờ nét (defocus) | 692 @20,63 s | 15–30 khung |
| Hook mở đầu cần ấm, cuốn | light leak nhẹ + vignette | — | chỉ ở mở đầu, như riser (Preference #42) |
| Ghép footage nhiều nguồn, collage | grain + vignette + một bảng màu | 1086 | áp sau chỉnh màu |
| Chữ khoá cần "xuất hiện đặc biệt" | kính / nước, hoặc mờ → nét | 1147, 1100 | 1 lần/đoạn, không mọi chữ |
| Đèn, neon, nắng, cảnh đêm sang | glow / bloom | 991 (neon đỏ), 127 | vùng sáng thật trong cảnh |
| Thông tin lô đất trên flycam | đồ hoạ bám mặt đất (track) | 991 | cần track camera |
| Có biển số, số nhà, người lạ | che bám vật (bắt buộc, K27) | — | kiểm mỗi 0,2 s không lộ |
| Chữ to tạo chiều sâu | chữ sau người/vật | 1100 | mask sạch mép |
| Nội dung số liệu, pháp lý, giá | **không** hiệu ứng nặng; chỉ vignette nhẹ | — | đọc rõ là ưu tiên |

## 6. Che có chuyển động (R12)
1. Trích khung đầu/giữa/cuối đoạn có vật cần che.
2. Toạ độ bbox: (a) tracker OpenCV `cv2.TrackerMIL_create()` — **có trên máy** (opencv 4.14; thử trên mẫu 1100 @12,5 s: báo bám được 30/30 khung, bbox trôi (300,360) → (291,319); chưa soát mắt độ khớp). `TrackerCSRT` **không có** trong bản này. (b) Hoặc ghi tay 3–5 keyframe rồi nội suy (cảnh 9 ở mục 3).
3. Mở rộng bbox 15 %, blur ≥ 20 hoặc pixelate; áp theo từng khung.
4. Kiểm: trích mỗi 0,2 s qua đoạn, không khung nào lộ chữ số.

## 7. Quy trình bóc hiệu ứng từ video mẫu → làm lại → kiểm
1. **Tìm khung đỉnh:** chạy `do_graph_chuyen_dong.py` (đỉnh tốc độ/zoom) và trích 10–15 khung liên tiếp quanh lúc hiệu ứng xảy ra.
2. **Gọi tên** theo bảng mục 2, ghi đủ 8 thành phần (mục 1). Không gọi được tên → mô tả bằng lời + ảnh, hỏi Dũng.
3. **Đo:** số khung vào/ra; độ nét bằng Laplacian; độ sáng TB; lệch kênh màu (tách màu); vị trí vùng tác động theo % khung.
4. **Làm lại** bằng code mục 3/4 với tham số đo được.
5. **Kiểm:** khung đỉnh của bản dựng cạnh khung mẫu; số đo lệch ≤ 15 %; độ nét vùng chữ sau hiệu ứng về lại mức trước hiệu ứng; sáng TB không vượt mẫu quá 10 % (tránh cháy sáng như cảnh 2 và 5).
6. Ghi vào phiếu phân tích dòng L05.

## 8. Phối với lớp khác
- Nhòe chuyển cảnh: đỉnh nhòe = đỉnh tốc độ = đỉnh whoosh (transitions.md, audio.md).
- Kính trên chữ: chữ sắc lại đúng lúc từ đó nói xong âm đầu (text-captions.md).
- Thứ tự lớp: footage → chỉnh màu (color.md) → grain/vignette → đồ hoạ/chữ → che riêng tư (trên cùng).

## 9. Kiểm trước khi giao
- Mỗi hiệu ứng có đủ 8 thành phần, có lý do gắn với nội dung (Preference #41: chỉ nhấn ở khoảnh khắc nổi bật).
- Không chớp trắng, không rung (K04); không cháy sáng (sáng TB tăng ≤ 10 % so với khung không hiệu ứng, trừ khi mẫu cũng vậy).
- Chữ sau hiệu ứng đọc được (Laplacian vùng chữ về mức gốc).
- Che riêng tư đủ khung (K27).

## 10. Nguồn
- FFmpeg filters doc: `gblur`, `dblur`, `vignette`, `noise`, `chromashift`, `blend`, `curves`, `overlay`, `crop`, `split`.
- MDN SVG filter primitives: `feGaussianBlur`, `feTurbulence`, `feDisplacementMap`, `feColorMatrix`, `feOffset`, `feBlend`; CSS `mix-blend-mode`.
- OpenCV Tracking API (`TrackerMIL`).
- Video mẫu: phiếu L05 của 1147, 1086, 991, 127, 692 (`studio/knowledge/mau-da-phan-tich/`); K04, K27, K37.
