# Phiếu phân tích video mẫu — Collage kinetic typography (EarnEdits.com, pin 1086986060090383822)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json, ../typo/boc_chu_10_khung.json. Giới hạn: 18 fps; video toàn đồ hoạ nên
do_graph đếm cả lúc chữ đổi là "cắt" — số shot chỉ tham khảo. -->

**Video:** `studio/knowledge/mau-da-phan-tich/1086986060090383822/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/1086986060090383822/ · **sha256:** 71ac3c57edeb
**Thời lượng / khổ / fps:** 25,39 s · 720×1280 (9:16) · 18
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_1086_4.5.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–5 s | Hook lời: "You're not out of time. You're out of focus" — đường hầm xoắn đồng hồ, chữ serif hiển thị | loi.json, khung/02.00s.png, ../typo/khung_chu_1086_4.5.png | R06 | AE / Remotion |
| 5–22 s | Chuỗi ẩn dụ siêu thực: mảnh ghép chữ "FOCUS", cửa sổ Windows cổ bật lên, lego rơi, bàn làm việc nhìn từ trên, người ngồi bàn giữa cánh đồng | khung/tong_quan.png | R06 | collage 2.5D |
| 22–25,4 s | CTA: "EDITORS GRAB THE PROJECT FILE … EARNEDITS.COM" | khung/24.00s.png | R06 | Remotion |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–25,4 s | 10 sự kiện gộp, trung vị 0,64 s; 7/9 là chuyển nhiều khung (0,67 s × 10 khung, 5,06 s × 9 khung) — cảnh nối bằng biến hình, ít cắt thẳng | do_mau_am.txt, graph/shots.json | R08 | — |
| 0–25,4 s | Cắt → beat 0,103 vs ngẫu nhiên 0,105 s: không phân biệt được (beat dày 143,6 BPM) | do_mau_am.txt | R08 | — |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0,67 s | Zoom −226 %/s: lao vào đường hầm đồng hồ | graph/shots.json | R09 | scale log + xoay |
| 14,72 s | Đỉnh 723,5 %w/s nhanh_cham_nhanh (lego rơi) | graph/shots.json | R09 | Remotion translate |
| 0–25,4 s | Zoom trung vị 26,1 %/s — camera ảo luôn trôi | graph/shots.json | R09 | Remotion |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 4–6 s | Đồng hồ treo, kim, mảnh ghép, ngôi sao lấp lánh | ../typo/khung_chu_1086_4.5.png | R09 | ảnh cắt nền + Remotion |
| 8–14 s | Cửa sổ giao diện Windows cổ bật lên chồng nhau | khung/10.00s.png | R09 | Remotion spring |
| 15–20 s | Bàn làm việc nhìn từ trên (thảm cắt xanh, cà phê, giấy "20(26) creations") | khung/17.00s.png | R09 | collage ảnh |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–25,4 s | Grain + vignette phủ cả bài, chữ có glow kem nhẹ (quầng 12 px) | ../typo/khung_chu_1086_4.5.png, ../typo/boc_chu_10_khung.json | R11 | FFmpeg noise + vignette |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0,67 s | Lao vào đường hầm xoắn 10 khung | graph/shots.json, khung/cat_00.67.png | R07 | zoom + rotate |
| 5,06 s | Cắt vào cảnh lego rơi (9 khung chuyển) | ../chuyen_canh_8_mau.png | R07 | Remotion |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–22 s | Không có phụ đề riêng; chữ chính là lời (kinetic typography đọc lời) | khung/tong_quan.png | R13 | — |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 4,5 s | "EVERY HOUR" serif hẹp hoa, kem #E4DEBF (tương phản 6,4 trên #514B3C), cao 7,7 % khung, glow 12 px; "YOU SPEND" nhỏ hơn; "WATCHING" bị cắt mép — chữ chồng lớp, lớp sau mờ dần | ../typo/khung_chu_1086_4.5.png, ../typo/boc_chu_10_khung.json | R14 | Remotion serif + opacity theo lớp |
| 0–22 s | Kiểu "tạp chí cổ": serif tương phản cao chữ hoa + serif nhỏ, nét mảnh trên nền giấy tối | khung/tong_quan.png | R14 | typography.md mục 1 dòng 2 |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–25,4 s | Ô liu cổ: k-means #727551 31 %, #3C563C 22 %, #20211C 22 %, #A29F78 15 %, #DEDDDA 9 %; bão hoà 82, sáng 116 | do_mau_am.txt | R15 | curves + grain |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–25,4 s | Giọng đọc + nhạc 143,6 BPM; −14,2 LUFS, LRA 1,9 LU (nén mạnh) | do_mau_am.txt | R21 | loudnorm + compressor |
| 11,37; 13,19 s | Cao tần 11,1× và 10,6× ở cửa sổ bật lên (nghi tiếng click/pop) | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 6 | Grain + vignette | 0–25,4 s | thống nhất collage nhiều nguồn | noise + vignette tối mép | — | R11 |
| 5 | Lấp lánh | 4–6 s | điểm sáng hút mắt | sao 4 cánh nhấp nháy | lớp 4 | R09 |
| 4 | Chữ serif kinetic | 0–22 s | đọc lời bằng hình | serif hoa kem, glow 12 px, lớp cũ mờ dần | A1 | R14 |
| 3 | Vật collage (đồng hồ, UI, lego) | 0–22 s | ẩn dụ cho từng ý | ảnh cắt nền, spring | A1 | R09 |
| 2 | Nền giấy/đường hầm | 0–22 s | không gian | camera ảo zoom 26 %/s | — | R09 |
| A1 | Giọng đọc | 0–22 s | trục | loi.json | — | R20 |
| A2 | Nhạc | 0–25,4 s | năng lượng | 143,6 BPM, LRA 1,9 | — | R16 |
| A3 | Pop/click (nghi) | 11,37; 13,19 s | nhấn vật bật | cao tần 10–11× | lớp 3 | R19 |

**Tổng số lớp:** 5 lớp hình + 3 lớp âm thanh = 8.

## Cốt lõi
1. **Mỗi câu một ẩn dụ hình** (đồng hồ = thời gian, mảnh ghép = tập trung), chữ đọc lời đặt trong ẩn dụ đó.
2. **Một hệ chữ duy nhất (serif hoa kem + glow) xuyên suốt** giữ collage không loạn.
3. **Grain + vignette + bảng màu ô liu** biến nhiều nguồn thành một chất liệu.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Mốc từ giọng đọc, mỗi câu 1 ẩn dụ | 1 cảnh/câu | text-captions.md 3.1 | khớp L01 |
| 2 | Chữ serif hoa kem + glow | #E4DEBF, glow 12 px, 7–8 % cao | typography.md mục 1 dòng 6 | boc_chu màu, quầng |
| 3 | Vật collage spring + camera ảo trôi | zoom ~26 %/s | animation.md, graph-easing.md | do_graph zoom trung vị |
| 4 | Grain + vignette + màu ô liu | noise nhẹ | color.md, effects-vfx.md | do_mau_am k-means |
| 5 | Mix nén | LRA ~2 | audio.md | ebur128 |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 4,5 s | L08 + L04 + L05 | "EVERY HOUR YOU SPEND" đặt giữa đồng hồ và kim, lấp lánh ngay chữ, grain phủ chung | ../typo/khung_chu_1086_4.5.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Collage nhiều nguồn cần 1 hệ chữ + grain/màu chung để thành 1 chất liệu | R14 | MỚI (đề xuất) | 0–25,4 s |
| Video đồ hoạ: số cắt do_graph không tin được, phải soát khung | R25 | MỚI (đề xuất) | 0–25,4 s |
