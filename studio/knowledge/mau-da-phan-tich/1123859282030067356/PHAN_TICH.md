# Phiếu phân tích video mẫu — Main Realty Dubai (pin 1123859282030067356)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json. Mẫu không có chữ trên hình (soát khung/tong_quan.png từng giây). -->

**Video:** `studio/knowledge/mau-da-phan-tich/1123859282030067356/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/1123859282030067356/ · **sha256:** 8ef1b86cd031
**Thời lượng / khổ / fps:** 36,53 s · 720×1280 (9:16) · 30
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–3 s | Hook bằng lời: "Developers know one thing. Location means everything" — người môi giới mặc vest trong phòng trưng bày | loi.json, khung/01.00s.png | R06 | FFmpeg |
| 3–34 s | Xen kẽ: người nói (tĩnh/chậm) với ảnh phối cảnh dự án (hồ bơi, sân thượng) và stock Dubai (máy bay, skyline, golf, marina) minh hoạ đúng từng ý vị trí | khung/tong_quan.png | R06 | FFmpeg cut list theo lời |
| 34–36,5 s | Logo trên thẻ màu kem | khung/35.00s.png | R01 | Remotion |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | 17 shot, trung vị 1,43 s (0,7–5 s), 15 cắt thẳng, 1 transition 2 khung (13,07 s) | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–36,5 s | Cắt theo cụm từ của lời (B-roll đổi đúng tên địa điểm), không theo beat: 0,197 vs ngẫu nhiên 0,156 s | do_mau_am.txt, loi.json | R08 | cut list |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | Rất tĩnh: shot ≥0,5 s có deu 6, dung_yen 5, tang_toc 3; zoom trung vị 2,1 %/s; đỉnh cả bài chỉ 22,4 %w/s @ 23,47 s | graph/shots.json | R09 | — (dựng không thêm chuyển động) |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 34–36,5 s | Chỉ có logo trên thẻ kem; không icon, không đồ hoạ khác | khung/35.00s.png | R09 | Remotion |

## L05 Effects, VFX
Không dùng: soát khung/tong_quan.png từng giây không thấy blur, glow, grain hay mask; hình là footage và render sạch.

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 13,07 s | Transition duy nhất 2 khung; còn lại cắt thẳng | graph/shots.json, khung/cat_13.07.png | R07 | FFmpeg xfade 2 khung |

## L07 Caption, phụ đề
Không dùng: không có phụ đề trên hình ở mọi khung 0–36 s (khung/tong_quan.png); thông điệp truyền bằng lời và B-roll.

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 34–36,5 s | Chữ duy nhất là logo thương hiệu trên thẻ kem | khung/35.00s.png | R14 | ảnh logo |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | Sáng ấm (sáng TB 160, cao nhất nhóm BĐS), bão hoà TB 74. k-means kem #EEECDA 24 %, tối #24271E 22 %, be #CEC5B3 22 %, nâu vàng #A39475 16 %, #5F5D50 16 % | do_mau_am.txt | R15 | curves nâng sáng + ấm |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–36,5 s | Lời là chính, nhạc nền ~95,7 BPM; −18,0 LUFS, LRA 3,0 LU (nhẹ nhất nhóm) | do_mau_am.txt | R21 | loudnorm |
| 3,66–32,53 s | 8 đỉnh cao tần 14–19× trung vị — có thể là âm "s" của lời (chưa nghe tai, không kết luận SFX) | do_mau_am.txt | R19 | — |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 3 | Logo trên thẻ kem | 34–36,5 s | ký tên | thẻ màu kem đồng tông video | — | R01 |
| 2 | B-roll minh hoạ địa điểm | 3–34 s | chứng minh từng ý "vị trí" | cắt đúng danh từ trong lời, shot 0,7–2 s | A1 | R07 |
| 1 | Người nói vest, phòng trưng bày | 0–34 s | uy tín | máy đứng/chậm, sáng ấm | A1 | R05 |
| A1 | Lời | 0–34 s | trục | loi.json | — | R20 |
| A2 | Nhạc nền | 0–36,5 s | nền | ~95,7 BPM, nhỏ dưới lời | — | R16 |

**Tổng số lớp:** 3 lớp hình + 2 lớp âm thanh = 5.

## Cốt lõi
1. **Tối giản có chủ đích:** không chữ, không hiệu ứng; uy tín đến từ người nói vest + hình dự án sáng sủa.
2. **B-roll là bằng chứng của lời:** mỗi địa danh nói ra có một shot 0,7–2 s minh hoạ.
3. **Âm lượng thấp, LRA hẹp (−18 LUFS, 3 LU):** cảm giác bình tĩnh, cao cấp.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Mốc từ, đánh dấu danh từ địa điểm | word_timestamps | text-captions.md 3.1 | mỗi địa điểm có mốc |
| 2 | Cut list: chèn B-roll đúng danh từ | shot 0,7–2 s; người nói 2–5 s | cutting-rhythm.md, speech-editing.md | trung vị ≈ 1,4 s |
| 3 | Không thêm chuyển động máy ảo | zoom 0–2 %/s | graph-easing.md | do_graph: dung_yen/deu chiếm đa số |
| 4 | Màu sáng ấm | sáng TB ~160, bão hoà ~74 | color.md | do_mau_am |
| 5 | Mix nhẹ | ~−18 LUFS, LRA ~3 | audio.md | ebur128 |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 1,66–3,02 s | L01 + L02 + L10 | "Location means everything" → cắt sang B-roll vị trí ngay sau từ "everything" | loi.json, khung/03.00s.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Video dự án cao cấp có thể không dùng chữ; khi đó B-roll phải minh hoạ đúng từng danh từ của lời | R07 | MỚI (đề xuất) | 3–34 s |
| Màu sáng ấm, tương phản vừa cho dự án cao cấp | R15 | K17 | 0–36,5 s |
