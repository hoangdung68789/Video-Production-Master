# Phiếu phân tích video mẫu — "Woodhouse Realty - Agent Talks" (Woodhouse Realty)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích, không dùng làm asset.
Số đo: graph/shots.json (do_graph_chuyen_dong.py), do_mau_am.txt (do_mau_am.py), loi.json (faster_whisper small, CPU int8),
../typo/boc_chu_10_khung.json (boc_chu.py). Giới hạn: script đo chuyển động cả khung nên đếm thiếu cú cắt giữa cảnh người nói và cảnh đồ hoạ tối
(đo 12 shot gộp, mắt thấy ~20 trên khung/tong_quan.png). -->

**Video:** `studio/knowledge/mau-da-phan-tich/1023161609102564837/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/1023161609102564837/ · **sha256:** 811bab4edd99
**Thời lượng / khổ / fps:** 67,23 s · 720×1280 (9:16) · 23,976
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_1023_*.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–57 s | Người môi giới nói trước máy (nội thất sáng, ngồi sofa) xen B-roll nhà làm tối + lưới; nội dung giải thích tiền trả trước (5 %, 10 %, 500.000 tới 2 triệu) | khung/tong_quan.png, loi.json | R06 | FFmpeg cắt + Remotion |
| 57–60 s | CTA: nút "Follow" + con trỏ bấm | khung/58.00s.png | R06 | Remotion |
| 60,85–67 s | Kết thương hiệu: logo kính 3D xoay rồi chữ "Woodhouse Realty – Real Estate Beyond Walls" | khung/62.00s.png, khung/65.00s.png | R01 | Remotion / AE |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–67 s | 12 shot sau gộp transition (mắt thấy ~20), trung vị 4,88 s, ngắn nhất 0,25 s, dài nhất 11,93 s; 4 cắt thẳng, 7 transition nhiều khung | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–57 s | Cắt theo lời (đổi cảnh ở chỗ đổi ý), **không theo beat**: cắt → beat 0,185 s, mốc ngẫu nhiên 0,159 s | do_mau_am.txt | R08 | cut list theo loi.json |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 31,66 s | Transition slice/wipe ngang: đỉnh 316,5 %w/s, nhãn tang_toc (4 khung) | graph/shots.json, ../chuyen_canh_8_mau.png | R09 | Remotion clipPath theo dải |
| 60,48 s | Logo kính: zoom TB −138,5 %/s (lùi xa nhanh) | graph/shots.json, khung/61.00s.png | R09 | Remotion scale log |
| 0–67 s | Người nói gần như đứng yên (zoom trung vị 2,9 %/s); năng lượng nằm ở chữ và đồ hoạ, không ở camera | graph/shots.json | R09 | — |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 8,2 s | Icon nhà 3D trong vòng tròn trắng, 2 mũi tên cong trắng hai bên chỉ lên (minh hoạ "tăng giá") | ../typo/khung_chu_1023_8.2.png | R09 | Remotion SVG + spring |
| 8–45 s | Lưới trắng mảnh phủ B-roll đã làm tối ~60 % | ../typo/khung_chu_1023_29.5.png | R09 | 2 linear-gradient 1 px (remotion-typography-demo.jsx) |
| 57–60 s | Nút Follow + con trỏ bấm | khung/58.00s.png | R09 | Remotion |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–1 s | Mở bằng zoom-blur hướng tâm | khung/00.00s.png | R10 | zoom blur Remotion/AE |
| 8–45 s | Glow màu chữ quanh số neon (đo 1023 @29,5 "10%": quầng sáng 22 px) | ../typo/boc_chu_10_khung.json | R11 | textShadow 3 lớp |
| 60,66–65,6 s | Logo kính 3D có lấp lánh; cao tần >4 kHz vọt 34–51× trung vị liên tục (nghi tiếng lấp lánh) | do_mau_am.txt, khung/62.00s.png | R11 | AE/Blender + SFX |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 31,7 s; 40,41 s | Slice wipe: khung cắt thành dải ngang trượt lệch nhau, 4 khung | ../chuyen_canh_8_mau.png, graph/shots.json | R07 | Remotion nhiều dải clipPath lệch stagger |
| 8,34; 17,81; 48,17 s | Transition 2–3 khung (nhòe/zoom ngắn) | graph/shots.json, khung/cat_08.34.png | R07 | FFmpeg xfade ngắn |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–57 s | Hộp trắng bo góc #F9F9F6 ở ~70 % chiều cao, chữ xanh #1B7DE8 sans hình học đậm (cao 3,4 % khung), 1 dòng 3–6 từ, từ hiện theo lời | ../typo/khung_chu_1023_8.2.png, ../typo/boc_chu_10_khung.json | R13 | Remotion (cảnh "Phụ đề hộp" trong remotion-typography-demo.jsx) |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 8,2 s | "2 MILLION" sans đặc hẹp nghiêng #32FAA4 cao 7,8 % khung, glow cùng màu; "500,000" cùng kiểu dưới icon | ../typo/khung_chu_1023_8.2.png, ../typo/boc_chu_10_khung.json | R14 | Impact-kiểu + skewX(-9°) + 3 lớp textShadow |
| 29,5 s | Chồng 3 tầng: "5%" vàng #EEFE0D, "500" xanh 12,8 % khung, "10%" vàng 6,8 % (quầng 22 px) — màu theo vai số: % vàng, tiền xanh | ../typo/khung_chu_1023_29.5.png | R14 | Remotion |
| 1 s | Chữ hiện ở từ khoá "discuss" (lời 0,62 s → chữ 1 s, trễ ~0,4 s) | loi.json, khung/01.00s.png | R14 | mốc từ loi.json |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–67 s | Trung tính, bão hoà TB 49, sáng TB 130, tương phản 89. k-means #171817 28 %, #E9ECF0 27 %, #42403C 19 %, #858071 14 %, xanh xám #A3C3A8 12 % | do_mau_am.txt | R15 | FFmpeg eq/curves |
| 8–45 s | B-roll làm tối mạnh để đồ hoạ neon nổi (nền đo #1C3A25 quanh chữ) | ../typo/boc_chu_10_khung.json | R15 | brightness 0,4 |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–67 s | Lời người nói là trục; nhạc nền ~95,7 BPM; tích hợp −16,9 LUFS, LRA 5,5 LU | do_mau_am.txt, audio.wav | R21 | FFmpeg loudnorm |
| 60,66–65,6 s | Chuỗi tiếng lấp lánh cao tần (34–51×) đi cùng logo kính | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
<!-- Đếm ở mốc 8,2 s (dày nhất) và 60–67 s (kết). -->
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 8 | Logo kính 3D + tagline | 60,85–67 s | ký tên thương hiệu | 3D kính xoay, zoom −138 %/s, lấp lánh | A3 | R01 |
| 7 | CTA Follow + con trỏ | 57–60 s | kêu gọi theo dõi | nút + con trỏ bấm | lớp 1 | R09 |
| 6 | Phụ đề hộp trắng | 0–57 s | đọc lời không cần tiếng | hộp #F9F9F6 bo góc ~70 % cao, chữ #1B7DE8 | A1 mốc từ | R13 |
| 5 | Số/chữ khoá neon | 8–45 s | biến con số khô thành điểm nhấn | sans đặc nghiêng, #32FAA4 / #EEFE0D, glow 3 lớp, 7–13 % cao khung | A1 | R14 |
| 4 | Icon nhà + mũi tên cong | 8,2 s | minh hoạ ý "giá tăng" | vòng tròn trắng, icon 3D, mũi tên trắng | lớp 5 | R09 |
| 3 | Lưới trắng mảnh | 8–45 s | cảm giác "bảng tính, tài chính" | lưới 1 px trắng ~20 % | lớp 2 | R09 |
| 2 | Lớp làm tối B-roll | 8–45 s | để neon đọc được | brightness ~0,4 | lớp 1 | R15 |
| 1 | Footage người nói + B-roll | cả bài | nội dung | trung vị shot 4,88 s, camera đứng | A1 | R07 |
| A1 | Lời | 0–57 s | trục nội dung | loi.json | — | R20 |
| A2 | Nhạc nền | cả bài | nền năng lượng | 95,7 BPM, không khoá cắt | — | R16 |
| A3 | SFX lấp lánh | 60,66–65,6 s | chất "cao cấp" cho logo | cao tần 34–51× | lớp 8 | R19 |

**Tổng số lớp:** 8 lớp hình + 3 lớp âm thanh = 11.

## Cốt lõi
1. **Talking head giải thích tài chính, đồ hoạ làm thay bảng số:** con số được nói ra hiện thành chữ neon to (7–13 % khung), màu theo loại số (% vàng, tiền xanh).
2. **Nền phải chết để chữ sống:** B-roll tối ~60 % + lưới mảnh, nên neon đạt tương phản 9–10 (boc_chu).
3. **Cắt theo ý của lời, không theo nhạc:** shot dài (trung vị 4,88 s), cắt → beat không gần hơn ngẫu nhiên.
4. **Phụ đề là hệ riêng, tách khỏi chữ khoá:** hộp trắng chữ xanh cố định ~70 % cao, chữ khoá neon nằm trên.
5. **Kết bằng thương hiệu có âm thanh riêng:** 6 s logo kính + lấp lánh.

## Công thức dựng lại
<!-- File kỹ thuật: .claude/skills/ky-thuat-dung/references/. Thông số của mẫu này; Dũng chọn mẫu cho job (OWNER-REUSE-20261203). -->
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Chép lời lấy mốc từ, đánh dấu từ chứa số | word_timestamps | text-captions.md 3.1 | mọi con số có mốc |
| 2 | Cắt theo ý | shot 3–8 s, cắt ở khoảng nghỉ lời | speech-editing.md, cutting-rhythm.md | trung vị shot ≈ 4,9 s |
| 3 | B-roll minh hoạ: làm tối + lưới | brightness 0,4; lưới 1 px trắng 20 %, ô 54 px trên khung 540 | typography.md mục 4 (Neon) | boc_chu nền ≈ #1C3A25 |
| 4 | Số neon theo từ | sans đặc nghiêng −9°, #32FAA4 / #EEFE0D, glow 6/22/44 px | typography.md mục 4, remotion-typography-demo.jsx | màu lệch ≤ 25/255; chữ trễ lời ≤ 0,4 s |
| 5 | Phụ đề hộp | #F9F9F6 bo 12, chữ #1B7DE8 ~3,4 % cao, ~70 % chiều cao | typography.md mục 4 (Phụ đề hộp) | cùng vị trí % trên khung cạnh mẫu |
| 6 | Slice wipe ở 2 chỗ đổi đoạn | 4 khung, dải ngang lệch stagger | transitions.md | đỉnh tốc độ ở khung giữa |
| 7 | Kết logo + SFX | 6 s, lấp lánh cao tần | audio.md | ebur128 tổng ≈ −17 LUFS hoặc mức Dũng chọn (K35) |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 8,2 s | L07 + L08 + L04 + L09 | Lời "500,000 up to 2 million" → phụ đề hộp đọc lời, số neon to ghi điểm, icon + mũi tên nói "tăng", nền tối giữ tương phản | ../typo/khung_chu_1023_8.2.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Con số trong lời → chữ neon to, màu theo loại số; nền làm tối + lưới để đạt tương phản ≥9 | R14 | MỚI (đề xuất) | 8,2 s; 29,5 s |
| Phụ đề hộp và chữ khoá là 2 hệ khác nhau, không trộn kiểu | R13 | K13 | 8,2 s |
| Chữ khoá hiện trễ lời ~0,4 s, không sớm | R14 | K10 | 1 s |
