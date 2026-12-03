# Phiếu phân tích video mẫu — "If you're a realtor, here's how to get more views…" (Tessabella)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json, ../typo/boc_chu_10_khung.json. -->

**Video:** `studio/knowledge/mau-da-phan-tich/442337994671654973/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/442337994671654973/ · **sha256:** 88e5f81fb9cc
**Thời lượng / khổ / fps:** 43,38 s · 720×1280 (9:16) · 23,976
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_4423_1.3.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–3 s | Mở: tiêu đề serif "I AM / TESSA" trên trời, người đứng nhỏ trên sân thượng (lời "Hey guys, I'm Tessa") | ../typo/khung_chu_4423_1.3.png, loi.json | R06 | Remotion |
| 3–43 s | Hai người dẫn đối thoại, xen shot toàn cảnh siêu rộng, cú lao drone FPV vào bếp 11–12 s | khung/tong_quan.png | R06 | FFmpeg |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–43 s | 13 shot, trung vị 2,75 s (0,25–8,17 s), 9 cắt thẳng, 3 transition | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–43 s | **Cắt bám beat:** cắt → beat 0,069 s so với ngẫu nhiên 0,122 s; lệch có dấu +0,069 s (cắt trước beat librosa) | do_mau_am.txt | R08 | cutting-rhythm.md |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–43 s | Shot ≥0,5 s: deu 6, giam_toc 2, nhanh_cham_nhanh 2; zoom trung vị 3,0 %/s (máy trôi chậm) | graph/shots.json | R09 | — |
| 10,3 s | Đỉnh 110,9 %w/s nhãn giam_toc ngay trước cú lao FPV | graph/shots.json, khung/cat_10.26.png | R09 | footage drone FPV |

## L04 Motion graphics, icon, đồ hoạ
Không dùng: khung/tong_quan.png không thấy icon hay đồ hoạ động; chỉ có chữ tiêu đề và phụ đề.

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 11–12 s | Nhòe zoom hướng tâm khi FPV lao vào bếp | ../chuyen_canh_8_mau.png | R10 | zoom blur |
| 13–43 s | Khung đối thoại có vật tiền cảnh mờ (bokeh) che một phần — chiều sâu khi quay | khung/20.00s.png | R05 | quay qua vật tiền cảnh |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 11,05–12,18 s | Lao FPV xuyên vào nội thất, 6 + 8 khung nhòe hướng tâm, cao tần 15,8× tại 12,19 s (nghi whoosh) | graph/shots.json, ../chuyen_canh_8_mau.png, do_mau_am.txt | R07 | footage FPV + zoom blur + SFX |
| 2,75 s | Transition 3 khung từ tiêu đề vào đoạn nói | graph/shots.json, khung/cat_02.75.png | R07 | FFmpeg xfade |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 3–43 s | Phụ đề rất nhỏ, chữ hoa trắng giãn rộng, 1 dòng ở ~55–60 % cao, không hộp, không highlight — phụ đề "kín đáo" kiểu thời trang | khung/20.00s.png, khung/30.00s.png | R13 | Remotion letterSpacing 0,2 em |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 1,3 s | "TESSA" serif hoa kiểu Trajan, đen #141416 trên trời #DBE8EF (tương phản 14,7), cao 10,2 % khung, tracking ~0,3 em; "I AM" serif nhỏ phía trên | ../typo/khung_chu_4423_1.3.png, ../typo/boc_chu_10_khung.json | R14 | Georgia hoa + letterSpacing (remotion-typography-demo.jsx, cảnh Serif giãn) |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–43 s | Trung tính bão hoà thấp nhất nhóm (TB 43), sáng TB 134. k-means #AFACAC 25 %, #181513 21 %, #857D77 19 %, #D7DCDF 18 %, #5C4D3F 17 % | do_mau_am.txt | R15 | eq saturation giảm |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–43 s | Lời 2 người + nhạc ~123 BPM; −14,1 LUFS, LRA 5,4 LU | do_mau_am.txt | R21 | loudnorm |
| 12,19 s; 33,17 s | Cao tần 15,8× (cú lao FPV) và 33,4× (chưa xác định nguồn) | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 5 | Tiêu đề serif "I AM TESSA" | 0–2,75 s | giới thiệu thương hiệu cá nhân kiểu tạp chí | serif hoa đen tracking 0,3 em trên trời, 10 % cao | lớp 1 có trời trống | R14 |
| 4 | Phụ đề hoa nhỏ giãn | 3–43 s | đọc lời mà không phá hình | trắng nhỏ, 55–60 % cao, không hộp | A1 | R13 |
| 3 | Nhòe hướng tâm | 11–12 s | lực cho cú lao FPV | zoom blur 6–8 khung | lớp 1 | R10 |
| 2 | Vật tiền cảnh mờ | 13–43 s | chiều sâu, cảm giác điện ảnh | quay qua vật gần, khẩu lớn | — | R05 |
| 1 | Footage đối thoại + toàn cảnh + FPV | 0–43 s | nội dung | shot trung vị 2,75 s, cắt bám beat | A2 | R07 |
| A1 | Lời 2 người | 0–43 s | trục | loi.json | — | R20 |
| A2 | Nhạc | 0–43 s | lưới cắt | ~123 BPM | — | R16 |
| A3 | Whoosh (nghi) | 12,19 s | nhấn FPV | cao tần 15,8× | lớp 3 | R19 |

**Tổng số lớp:** 5 lớp hình + 3 lớp âm thanh = 8.

## Cốt lõi
1. **Ngôn ngữ tạp chí thời trang:** serif hoa tracking rộng, đen trên trời, phụ đề nhỏ kín đáo — sang nhờ "ít và giãn".
2. **Cắt bám beat dù là đối thoại** (0,069 vs ngẫu nhiên 0,122 s).
3. **Một khoảnh khắc "wow" duy nhất:** cú lao FPV xuyên vào bếp có nhòe + tiếng.
4. **Màu bão hoà thấp nhất nhóm (43):** trung tính để kiến trúc và trang phục nổi.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Beat nhạc, cắt bám beat | cắt trước beat librosa ~0,07 s | cutting-rhythm.md | do_mau_am: beat_that thấp hơn beat_ngau_nhien |
| 2 | Tiêu đề serif giãn trên trời | serif hoa, tracking 0,1→0,28 em trong 30 khung, đen #141416 | typography.md mục 4 (Serif giãn) | boc_chu tương phản ≈ 14, cao ≈ 10 % |
| 3 | Phụ đề nhỏ giãn | trắng hoa ~2,5 % cao, tracking 0,2 em, 55–60 % | text-captions.md | K03 dải 47–66 % |
| 4 | Một cú FPV + nhòe + whoosh | 6–8 khung | transitions.md, audio.md | đỉnh cao tần trùng khung giữa |
| 5 | Màu trung tính | bão hoà ~43 | color.md | do_mau_am |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 11,05–12,19 s | L06 + L05 + L10 | Lao FPV + nhòe hướng tâm + cao tần 15,8× cùng lúc: 1 cú nhấn duy nhất của video | ../chuyen_canh_8_mau.png, do_mau_am.txt |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Serif hoa tracking rộng trên trời trống cho tiêu đề thương hiệu cá nhân | R14 | MỚI (đề xuất) | 1,3 s |
| Phụ đề nhỏ không hộp vẫn nằm trong dải an toàn | R13 | K03 | 3–43 s |
| Cắt bám beat cả khi là đối thoại (lệch trước beat librosa ~0,07 s) | R08 | MỚI (đề xuất) | 0–43 s |
