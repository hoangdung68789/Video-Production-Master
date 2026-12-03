# Phiếu phân tích video mẫu — "Animated Explainer Video for Architecture Studio" 2D vector (Kristina ExEasy)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json. Giới hạn: đồ hoạ phẳng nên đỉnh tốc độ do_graph (1276 %w/s) là do
vật lớn bật vào khung, không phải chuyển động máy. -->

**Video:** `studio/knowledge/mau-da-phan-tich/328199891617710040/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/328199891617710040/ · **sha256:** dfb64a920b11
**Thời lượng / khổ / fps:** 21,13 s · 720×1280 (9:16) · 30
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–7,4 s | Chương 1 nền vàng cát: "If required, we'll apply for planning permission…" — icon hồ sơ bật vào lưới, dấu tích | loi.json, khung/03.00s.png | R06 | Remotion SVG |
| 7,4–16,8 s | Chương 2 nền xanh chanh: dòng thời gian nút "8 Weeks", "Appeals Period", "5 Weeks", toà nhà chính quyền, lịch | khung/10.00s.png, khung/13.00s.png | R06 | Remotion |
| 16,8–21,1 s | Chương 3 nền kem: gia đình, ngôi nhà | khung/18.00s.png | R06 | Remotion |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–21,1 s | 4 cảnh, trung vị 4,03 s; đổi chương ở 7,43 s và 16,8 s (2 khung) — nhịp do vật bật vào, không do cắt | do_mau_am.txt, graph/shots.json | R08 | — |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 14,5 s | Đỉnh 1276 %w/s nhanh_cham_nhanh: vật lớn bật vào/ra khung | graph/shots.json | R09 | spring / back ease |
| 0–21,1 s | Khung tĩnh (zoom trung vị 2,0 %/s); chuyển động nằm ở vật, không ở camera | graph/shots.json | R09 | — |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–7,4 s | Icon tài liệu bật vào theo lưới lần lượt (stagger), dấu tích vẽ nét | khung/03.00s.png, khung/05.00s.png | R09 | Remotion spring + stagger, SVG stroke-dashoffset |
| 7,4–16,8 s | Dòng thời gian: nút tròn + nhãn mốc, đường nối vẽ dần | khung/10.00s.png | R09 | Remotion line draw |
| 16,8–21,1 s | Minh hoạ gia đình, ngôi nhà phẳng | khung/18.00s.png | R09 | SVG |

## L05 Effects, VFX
Không dùng: đồ hoạ vector phẳng, không blur, glow hay grain (khung/tong_quan.png).

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 7,43 s; 16,8 s | Đổi chương bằng đổi màu nền 2 khung (vàng cát → xanh chanh → kem) | graph/shots.json, khung/cat_07.43.png, khung/cat_16.80.png | R07 | Remotion nền đổi màu |

## L07 Caption, phụ đề
Không dùng: không có phụ đề chạy theo lời; chữ chỉ là nhãn trong đồ hoạ (L08), khung/tong_quan.png.

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 7,4–16,8 s | Nhãn mốc "8 Weeks", "Appeals Period", "5 Weeks": sans tròn đậm, tối trên nền sáng, cạnh nút thời gian, hiện cùng nút | khung/10.00s.png, khung/13.00s.png | R14 | Remotion |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–21,1 s | Pastel phẳng: sáng TB 227, tương phản 23 (thấp nhất). k-means #A7CF68 44 %, #EFCC78 35 %, #FCF1DE 19 %, cam #DC9E51 1 % | do_mau_am.txt | R15 | bảng màu SVG |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–21,1 s | Giọng đọc + nhạc ~99 BPM; −17,0 LUFS, LRA 3,1 LU | do_mau_am.txt, loi.json | R21 | loudnorm |
| 5,17–17,32 s | 8 đỉnh cao tần 17–25× trung vị — trùng lúc vật bật vào (nghi pop/click, chưa nghe tai) | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 3 | Nhãn chữ | 7,4–16,8 s | đọc mốc thời gian | sans tròn đậm tối | lớp 2 | R14 |
| 2 | Icon / dòng thời gian | 0–21,1 s | minh hoạ từng bước thủ tục | spring + stagger, vẽ nét | A1 | R09 |
| 1 | Nền màu theo chương | 0–21,1 s | phân chương | vàng cát / xanh chanh / kem | A1 | R02 |
| A1 | Giọng đọc | 0–21,1 s | trục | loi.json | — | R20 |
| A2 | Nhạc | 0–21,1 s | nền | ~99 BPM | — | R16 |
| A3 | Pop (nghi) | 5,17–17,32 s | nhấn vật bật | cao tần 17–25× | lớp 2 | R19 |

**Tổng số lớp:** 3 lớp hình + 3 lớp âm thanh = 6.

## Cốt lõi
1. **Phân chương bằng màu nền** (K39), trục đồ hoạ giữ nguyên.
2. **Mỗi bước thủ tục = 1 vật bật vào + 1 tiếng pop**, stagger theo lời.
3. **Pastel sáng tương phản thấp** cho cảm giác thân thiện, dễ.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Chia chương theo lời, mỗi chương 1 màu nền | 3 chương 4–9 s | layer-sync.md | đổi nền đúng mốc |
| 2 | Icon spring + stagger theo từ | stagger 2–4 khung, back ease | animation.md, motion-icons.md | khung cạnh mẫu |
| 3 | Dòng thời gian vẽ nét | stroke-dashoffset | animation.md | — |
| 4 | Pop SFX trùng vật bật | đỉnh ±1 khung | audio.md | do_mau_am cao_tan trùng mốc |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 7,43 s | L06 + L09 + L01 | Lời chuyển sang thủ tục chờ duyệt → nền đổi sang xanh chanh, dòng thời gian bắt đầu | khung/cat_07.43.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Explainer phân chương bằng đổi nền, giữ trục đồ hoạ | R02 | K39 | 7,43 s; 16,8 s |
| Mỗi vật bật vào có tiếng pop riêng | R19 | MỚI (đề xuất) | 5,17–17,32 s |
