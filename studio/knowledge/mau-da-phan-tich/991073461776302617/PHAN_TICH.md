# Phiếu phân tích video mẫu — Đất nền drone, chữ 3D bám mặt đất (Scenedrone, pin 991073461776302617)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, ../typo/boc_chu_10_khung.json. Giới hạn: video do AI sinh (tiến trình xây dựng, ngày→đêm
liền một cú máy); loi.json chỉ là lời bài hát tiếng Tây Ban Nha, không phải lời dẫn. -->

**Video:** `studio/knowledge/mau-da-phan-tich/991073461776302617/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/991073461776302617/ · **sha256:** a4a543a8472c
**Thời lượng / khổ / fps:** 36,48 s · 720×1280 (9:16) · 60
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_9910_7.0.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–8 s | Drone bay tới lô đất trống; viền neon đỏ khoanh lô, chữ 3D "220m²" đứng trên đất | khung/03.00s.png, ../typo/khung_chu_9910_7.0.png | R06 | Blender MCP / AE camera track |
| 8–30 s | Một cú máy liên tục: móng → khung → nhà hoàn thiện; hologram nhà khung dây neon đỏ ban đêm 12–13 s | khung/12.00s.png, khung/tong_quan.png | R06 | AI video / 3D |
| 30–36,5 s | Nhà hoàn thiện ban đêm, gia đình ở hồ bơi, nội thất đêm | khung/33.00s.png | R06 | AI video |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,45 s | Gần như 1 shot liền (36,45 s); không có cú cắt — thời gian kể bằng biến đổi trong cùng cú máy | graph/shots.json, do_mau_am.txt | R08 | — |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,45 s | Nhãn nhanh_cham_nhanh, đỉnh 96,2 %w/s @ 12,93 s (đúng lúc hologram đêm); zoom TB ~0,2 %/s — máy quỹ đạo quanh lô đất, không zoom | graph/shots.json | R09 | camera quỹ đạo Blender |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 3–9 s | Viền chữ nhật neon đỏ nằm phẳng trên mặt đất khoanh lô, bám phối cảnh khi máy bay | ../typo/khung_chu_9910_7.0.png | R09 | track mặt phẳng + đường neon |
| 12–13 s | Nhà khung dây neon đỏ (hologram) | khung/12.00s.png | R09 | Blender wireframe + emission |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 3–13 s | Glow đỏ cho viền và hologram (đèn neon) | ../typo/khung_chu_9910_7.0.png, khung/12.00s.png | R11 | emission + glow |
| 8–36 s | Biến đổi thời gian (đất trống → nhà, ngày → đêm) trong 1 cú máy — sinh bằng AI | khung/tong_quan.png | R11 | AI video gen (Dũng chọn công cụ) |

## L06 Transition
Không dùng: không có cú cắt hay transition; mọi thay đổi diễn ra trong cùng một cú máy (graph/shots.json chỉ 1 shot).

## L07 Caption, phụ đề
Không dùng: không có phụ đề ở mọi khung (khung/tong_quan.png); âm thanh là bài hát.

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 3–9 s | "220m²" chữ 3D đùn khối đứng thẳng trên lô đất, mặt trắng xám #DBD8DB, cạnh tối dần, cao 8,8 % khung, nằm trong phối cảnh camera, quầng 30 px | ../typo/khung_chu_9910_7.0.png, ../typo/boc_chu_10_khung.json | R14 | three.js TextGeometry / Blender text extrude + track; demo CSS (cảnh Chữ khối 3D) chỉ đúng khi máy đứng |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | Bão hoà 98 (đất cam đỏ, cỏ), sáng 137. k-means #685B3D 24 %, trời #6F858D 21 %, đất #B38254 20 %, #242522 19 %, #CECECA 16 %; điểm nhấn đỏ neon | do_mau_am.txt | R15 | — |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | Bài hát Tây Ban Nha có lời ~117,5 BPM; −9,8 LUFS (rất to), LRA 2,7 LU | do_mau_am.txt, loi.json | R21 | loudnorm (không theo mức này nếu Dũng không chọn, K35) |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 4 | Chữ 3D "220m²" | 3–9 s | diện tích là thông tin bán chính | chữ đùn khối, đứng trên đất, bám camera | lớp 1 + track | R14 |
| 3 | Viền neon đỏ lô đất | 3–9 s | khoanh đúng ranh lô | đường phát sáng nằm phẳng mặt đất | track mặt phẳng | R09 |
| 2 | Hologram nhà khung dây | 12–13 s | cho thấy nhà sẽ xây | wireframe đỏ phát sáng | lớp 1 | R11 |
| 1 | Cú máy drone liền (AI) | 0–36,5 s | kể tiến trình đất → nhà | 1 shot, nhanh_cham_nhanh, đỉnh 96 %w/s | — | R05 |
| A1 | Bài hát | 0–36,5 s | cảm xúc | ~117,5 BPM, −9,8 LUFS | — | R16 |

**Tổng số lớp:** 4 lớp hình + 1 lớp âm thanh = 5.

## Cốt lõi
1. **Thông tin gắn vào không gian thật:** diện tích là chữ 3D đứng trên chính lô đất, ranh lô là viền neon trên mặt đất.
2. **Một cú máy kể cả câu chuyện** (đất trống → nhà → cuộc sống), không cắt.
3. **Một màu nhấn duy nhất (đỏ neon)** cho mọi đồ hoạ trên nền tự nhiên.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Footage drone quỹ đạo quanh lô | 1 cú liền, không zoom | footage-restoration.md | do_graph: 1 shot |
| 2 | Track camera 3D | điểm bám trên mặt đất | effects-vfx.md (chưa kiểm trên máy) | chữ không trượt khi máy bay |
| 3 | Viền neon + chữ 3D | đỏ phát sáng; chữ đùn 14 lớp, cao ~9 % khung | typography.md mục 4 (Chữ khối 3D), Blender MCP | boc_chu màu chữ ≈ #DBD8DB |
| 4 | Tiến trình xây (nếu Dũng muốn dùng AI) | chọn công cụ với Dũng | — | khung so cạnh mẫu |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 3–9 s | L08 + L04 + L03 | Chữ 3D và viền neon cùng bám mặt đất khi máy quỹ đạo, đọc như vật thật trên lô | ../typo/khung_chu_9910_7.0.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Thông số lô đất (diện tích, ranh) đặt thành vật 3D bám mặt đất thay vì chữ phẳng | R14 | MỚI (đề xuất) | 3–9 s |
| Video AI sinh: dùng để học ý tưởng, không lấy số đo nhịp cắt làm chuẩn | R25 | MỚI (đề xuất) | 0–36,5 s |
