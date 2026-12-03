# Phiếu phân tích video mẫu — Luxury reels, chữ kinetic từng từ (pin 1100004277771101481)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json, ../typo/boc_chu_10_khung.json. Giới hạn: 10,88 s là vật tiền cảnh lướt qua
(không phải cú cắt, xem ../chuyen_canh_8_mau.png); số shot đo theo chuyển động cả khung. -->

**Video:** `studio/knowledge/mau-da-phan-tich/1100004277771101481/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/1100004277771101481/ · **sha256:** 8b03c5c09e4b
**Thời lượng / khổ / fps:** 32,9 s · 720×1280 (9:16) · 29,97
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_1100_*.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–19 s | Người môi giới đi bộ nói (gimbal lùi trước mặt) từ sân trước ra hồ bơi; hook "Want to get in touch with us? Amazing." | khung/tong_quan.png, loi.json | R06 | FFmpeg cắt |
| 19–29 s | Hướng dẫn liên hệ: thẻ giao diện DM Instagram "SEND US A MESSAGE", giao diện gọi điện số 865.555.0955, icon kẻ caro | khung/19.00s.png, khung/22.00s.png, khung/28.00s.png | R06 | Remotion UI card |
| 30–33 s | End card: logo REALTY EXECUTIVES, ảnh, tên trên nền mờ | khung/31.00s.png | R01 | Remotion |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–33 s | 12 shot gộp, trung vị 1,89 s (0,1–7,54 s); 5 cắt thẳng, 6 transition nhiều khung | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–33 s | Cắt theo câu nói, không khoá beat: cắt → beat 0,15 s vs ngẫu nhiên 0,127 s | do_mau_am.txt | R08 | cut list theo loi.json |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–33 s | Shot ≥0,5 s: giam_toc 6/10, tang_toc 2, deu 1; zoom trung vị 2,3 %/s (gimbal lùi đều) | graph/shots.json | R09 | — (camera thật) |
| 18,79 s | Đỉnh 203,3 %w/s nhãn giam_toc: vào shot bằng lao nhanh rồi dừng | graph/shots.json, khung/cat_18.75.png | R09 | Remotion translate ease-out mạnh |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 19–22 s | Thẻ UI Instagram DM, giao diện gọi điện; icon nét (điện thoại, thư rác, bữa tối) theo lời | khung/19.00s.png, khung/22.00s.png | R09 | Remotion + Lucide icon |
| 28–29 s | Icon hoạ tiết kẻ caro | khung/28.00s.png | R09 | SVG |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 25,3 s | Chữ "the" đặt **sau đầu người** (người đè lên chữ) | ../typo/khung_chu_1100_25.3.png | R12 | tách người (rotoscope; demo dùng GrabCut) |
| 8,3 s | Chữ "hours" mờ mềm, quầng sáng 26 px | ../typo/khung_chu_1100_8.3.png, ../typo/boc_chu_10_khung.json | R11 | blur + textShadow |
| 10,88 s | Vật tiền cảnh (cột/cây) lướt qua che khung — dùng như transition tự nhiên | ../chuyen_canh_8_mau.png | R10 | cắt giấu dưới vật che |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 10,88 s | Che bằng vật tiền cảnh 7 khung (đo ra "transition", thật là vật lướt) | graph/shots.json, khung/cat_10.88.png | R07 | cắt dưới vật che |
| 22,49; 24,29 s | Transition 6–7 khung vào/ra thẻ UI | graph/shots.json, khung/cat_22.49.png | R07 | Remotion |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–29 s | Không có phụ đề chạy liên tục; chỉ có chữ khoá theo từ (L08) và chữ nhỏ ở ngực (vd "messages." ~33 % cao) | khung/13.00s.png | R13 | Remotion |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–2 s | Chữ to hiện đúng từ khoá: serif "TOUCH" (lời 0,52 s), sans rộng "AMAZING" (1,44 s), condensed "HERE'S" sau đầu | loi.json, khung/01.00s.png | R14 | Remotion theo mốc từ |
| 25,3 s | "the" sans tròn cực đậm, **kim loại vàng** #CBC198 (viền #9A9564, quầng 30 px), cao 10,9 % khung, sau đầu, tracking âm | ../typo/khung_chu_1100_25.3.png, ../typo/boc_chu_10_khung.json | R14 | gradient 4 điểm + vệt sáng (remotion-typography-demo.jsx) |
| 8,3 s | "hours" trắng ấm #E7DCD8, sans tròn đậm 6 % cao, mờ mềm, ở ngực (~50 % cao) | ../typo/khung_chu_1100_8.3.png | R14 | blur 14→0 + scale |
| 4–16 s | Mỗi màn 1–3 chữ, **mỗi chữ khoá một kiểu riêng** (serif / rộng / hẹp / kim loại / kính), chữ nối nhỏ trắng | khung/04.00s.png, khung/16.00s.png | R14 | typography.md mục 1 |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–33 s | Ngoại thất nắng, bão hoà TB 91 (cao nhất nhóm BĐS), sáng TB 120. k-means #151E13 26 %, #7B7460 22 %, #4A5032 18 %, #D1CBBF 17 %, #A0A29B 17 % | do_mau_am.txt | R15 | FFmpeg eq saturation |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–33 s | Lời + nhạc ~129 BPM; −14,6 LUFS, LRA 3,3 LU | do_mau_am.txt | R21 | loudnorm |
| 10,61; 26,09 s | Cao tần vọt 8,8× và 12× ở chỗ chuyển → nghi whoosh (chưa nghe tai) | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 6 | End card logo + tên | 30–33 s | ký tên | nền footage mờ + logo | lớp 1 | R01 |
| 5 | Thẻ UI (DM, gọi điện) + icon | 19–29 s | chỉ đúng cách liên hệ | UI card trượt vào 6–7 khung | A1 | R09 |
| 4 | Người tách nền (đè lên chữ) | 25,3 s | đặt chữ vào chiều sâu | mask người mỗi khung | lớp 1 | R12 |
| 3 | Chữ khoá kinetic | 0–29 s | nhấn từ khoá của lời | mỗi chữ một kiểu, 6–11 % cao khung, hiện ≤0,4 s sau lời | A1 | R14 |
| 2 | Chữ nối nhỏ ở ngực | 0–29 s | đọc nối câu | trắng, ~3 % cao | A1 | R13 |
| 1 | Footage walk-and-talk | 0–30 s | nội dung | gimbal lùi đều 2,3 %/s, shot trung vị 1,89 s | A1 | R05 |
| A1 | Lời | 0–29 s | trục nội dung | loi.json | — | R20 |
| A2 | Nhạc | 0–33 s | năng lượng | ~129 BPM | — | R16 |
| A3 | SFX whoosh (nghi) | 10,61; 26,09 s | nhấn chuyển | cao tần 8,8–12× | lớp 5 | R19 |

**Tổng số lớp:** 6 lớp hình + 3 lớp âm thanh = 9.

## Cốt lõi
1. **Mỗi chữ khoá là một "nhân vật" riêng:** serif, sans rộng, hẹp, kim loại, mờ — đổi kiểu theo nghĩa từ, không khoá 1 font.
2. **Chữ ở trong cảnh:** chữ lớn đặt sau đầu người (người đè lên), chữ nhỏ ở ngực, không hộp nền.
3. **Camera chỉ đi đều, năng lượng nằm ở chữ:** gimbal 2,3 %/s, chữ đổi mỗi 0,5–1 s.
4. **Phần thông tin dùng giao diện quen thuộc (DM, cuộc gọi)** để người xem biết làm gì tiếp.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Quay walk-and-talk gimbal lùi | tốc đều, chủ thể giữa khung | footage-restoration.md | zoom TB ≈ 2–3 %/s, nhãn deu/giam_toc |
| 2 | Mốc từ, chọn 1 từ khoá mỗi 0,5–1 s | word_timestamps | text-captions.md 3.1 | chữ trễ lời 0–0,4 s (K10) |
| 3 | Gán kiểu cho từng chữ khoá | serif / rộng / hẹp / kim loại / mờ; cao 6–11 % | typography.md mục 1 + 4 | boc_chu cao % lệch ≤ 10 % |
| 4 | Chữ sau người | tách người mỗi khung, chữ kẹp giữa | typography.md mục 4 (kim loại sau người) | đầu che đúng phần chữ trên khung cạnh mẫu |
| 5 | Thẻ UI liên hệ | trượt vào 6–7 khung, ease-out | motion-icons.md | khung 19–22 s cạnh mẫu |
| 6 | Mix | −14,6 LUFS theo mẫu hoặc K35 | audio.md | ebur128 |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 25,3 s | L08 + L05 + L01 | Chữ kim loại "the" to sau đầu người: chữ, mask và người nói cùng một khối, mắt nhìn mặt rồi tới chữ | ../typo/khung_chu_1100_25.3.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Chữ khoá đổi kiểu theo nghĩa từ (kim loại cho từ "sang", mờ cho từ "thời gian") thay vì 1 kiểu cả bài | R14 | MỚI (đề xuất) | 8,3 s; 25,3 s |
| Chữ đặt sau người nói tạo chiều sâu | R12 | K37 | 25,3 s |
| Vật tiền cảnh lướt qua dùng để giấu cú chuyển | R07 | MỚI (đề xuất) | 10,88 s |
