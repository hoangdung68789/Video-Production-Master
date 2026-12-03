# Phiếu phân tích video mẫu — Talking head match cut, chồng chữ nhiều màu (pin 692358142757876554)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json, ../typo/boc_chu_10_khung.json. Giới hạn: đây là bài đăng portfolio của
người dựng — video nằm trong khung bo góc trên nền giấy cọ be + chữ "DM FOR EDIT"; khung ngoài đó KHÔNG thuộc kỹ thuật dựng,
màu k-means bị lẫn nền be. -->

**Video:** `studio/knowledge/mau-da-phan-tich/692358142757876554/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/692358142757876554/ · **sha256:** 435c16c9fa96
**Thời lượng / khổ / fps:** 30,07 s · 720×1280 (9:16) · 30
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_6923_1.6.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–2 s | Hook: "Here's the key to luck in 2026" — chữ chồng nhiều màu trên người nói | loi.json, ../typo/khung_chu_6923_1.6.png | R06 | Remotion |
| 2–20 s | Người môi giới nói, match cut cùng khung người qua nhiều địa điểm | khung/tong_quan.png | R06 | FFmpeg |
| 20–22 s | B-roll tờ rơi in | khung/21.00s.png | R06 | FFmpeg |
| 28–30 s | End card serif "AMELIA DUREN" trên xanh rêu | khung/29.00s.png | R01 | Remotion |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–30 s | 14 shot, trung vị 1,68 s (0,43–6,3 s), 8 cắt thẳng, 5 chuyển nhiều khung | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–30 s | Bám beat: 0,099 vs ngẫu nhiên 0,132 s (117,5 BPM) | do_mau_am.txt | R08 | cutting-rhythm.md |
| 2–20 s | Match cut: người giữ cùng cỡ, cùng vị trí khung, chỉ nền đổi | khung/cat_05.27.png, khung/cat_07.03.png | R07 | khớp vị trí người khi cắt |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0,7 s | Đỉnh 113 %w/s giam_toc: cú đẩy mở đầu cùng lúc chữ hook | graph/shots.json | R09 | Remotion scale ease-out |
| 0–30 s | Shot ≥0,5 s: giam_toc 5, nhanh_cham_nhanh 3; zoom trung vị 4,5 %/s | graph/shots.json | R09 | Remotion |

## L04 Motion graphics, icon, đồ hoạ
Không dùng: khung/tong_quan.png không thấy icon trong video; khung bo góc + nền giấy cọ là vỏ bài đăng portfolio, không phải đồ hoạ dựng.

## L05 Effects, VFX
Không dùng: không thấy blur, glow hay mask trong video bên trong khung (khung/tong_quan.png); chữ chỉ có bóng đổ mềm (L08).

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 19,77–21,3 s | 3 chuyển 4–6 khung vào/ra đoạn tờ rơi | graph/shots.json, khung/cat_19.77.png | R07 | xfade |
| 20,63 s | Chuyển mờ nét (defocus) | ../chuyen_canh_8_mau.png | R07 | gblur animate |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 2–28 s | Chữ chồng theo từ khoá tiếp tục: "preparation" tím, "decisively" tím đậm, ở vùng 15–35 % cao trên đầu | khung/tong_quan.png | R13 | Remotion |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 1,6 s | "Here's" sans đậm trắng #F6F7F7 cao 9,4 %; "the", "to" nhỏ trắng; "key" cam #E58213 6,9 %; "luck" hồng tím #E96FED 6,3 %; "in 2026" số gradient xanh ngọc — mọi chữ có bóng tối | ../typo/khung_chu_6923_1.6.png, ../typo/boc_chu_10_khung.json | R14 | Remotion (cảnh Chồng nhiều màu trong remotion-typography-demo.jsx) |
| 0,52–1,9 s | Chữ hiện sát lời: "key to luck" nói 0,52–0,76 s, "2026" nói 1,18 s → tất cả đã hiện ở 1,6 s | loi.json | R14 | mốc từ |
| 1,6 s | Tương phản đo thấp ("key" 1,27, "luck" 1,51 so với nền xám) nhưng vẫn đọc được nhờ cỡ to + bóng + màu bão hoà | ../typo/boc_chu_10_khung.json | R14 | typography.md mục 2 |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–30 s | Bão hoà 64, sáng 135; k-means #93806F 40 % bị lẫn nền be của khung portfolio — không dùng làm số màu của video | do_mau_am.txt | R15 | đo lại trong vùng video nếu cần |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–30 s | Lời + nhạc 117,5 BPM; −14,3 LUFS, LRA 1,8 LU (nén mạnh) | do_mau_am.txt | R21 | loudnorm |
| 2,09–13,49 s | Cao tần 12–21× trung vị — có thể là âm "s" của lời hoặc pop chữ (chưa nghe tai) | do_mau_am.txt | R19 | — |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 4 | End card serif | 28–30 s | ký tên người môi giới | serif hoa trên xanh rêu | — | R01 |
| 3 | Chữ khoá nhiều màu | 0–28 s | mỗi từ khoá một màu theo cảm xúc | sans đậm 6–9 % cao, cam/hồng/tím/xanh ngọc, bóng tối | A1 | R14 |
| 2 | Chữ nối nhỏ trắng | 0–28 s | đọc liền câu | ~2–3 % cao | lớp 3 | R13 |
| 1 | Footage người nói, match cut | 0–28 s | nội dung, cảm giác "đi khắp nơi" | người cùng vị trí, nền đổi; shot 1,68 s | A2 | R07 |
| A1 | Lời | 0–28 s | trục | loi.json | — | R20 |
| A2 | Nhạc | 0–30 s | lưới cắt | 117,5 BPM, LRA 1,8 | — | R16 |

**Tổng số lớp:** 4 lớp hình + 2 lớp âm thanh = 6 (không tính khung portfolio bên ngoài).

## Cốt lõi
1. **Màu theo từ khoá, chữ nối trắng nhỏ:** cảm xúc mỗi từ có màu riêng, chữ khoá to gấp 3 chữ nối.
2. **Match cut người nói** giữ người cố định, đổi nền theo beat — tạo năng lượng mà không mất mặt người nói.
3. **Chữ đọc được dù tương phản thấp** nhờ cỡ + bóng + bão hoà cao.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Quay nhiều địa điểm cùng khung người | người cùng cỡ/vị trí | — | chồng khung 2 shot: mặt lệch ít |
| 2 | Cắt bám beat | 117,5 BPM | cutting-rhythm.md | beat_that thấp hơn ngẫu nhiên |
| 3 | Chữ khoá nhiều màu + chữ nối trắng | 60–64 px / 26 px trên khung 540; spring lệch 4 khung | typography.md mục 4 (Chồng nhiều màu) | boc_chu màu lệch ≤ 25/255 |
| 4 | Mix nén | LRA ~2 | audio.md | ebur128 |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 0,52–1,9 s | L08 + L03 + L10 | Câu hook nói ra → chữ bật theo từng từ cùng cú đẩy máy giam_toc đỉnh 0,7 s | ../typo/khung_chu_6923_1.6.png, graph/shots.json |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Màu chữ theo cảm xúc từng từ khoá, chữ nối trắng nhỏ | R14 | K13 | 1,6 s |
| Match cut người nói qua nhiều địa điểm theo beat | R07 | MỚI (đề xuất) | 2–20 s |
| Bài đăng portfolio có khung ngoài: phải tách vùng video trước khi đo màu | R25 | MỚI (đề xuất) | 0–30 s |
