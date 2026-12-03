# Phiếu phân tích video mẫu — "Motion inspiration - cellCosmet" 3D sản phẩm (MotionDesigners.Pro)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt. Không có lời (loi.json rỗng). -->

**Video:** `studio/knowledge/mau-da-phan-tich/127578601938602641/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/127578601938602641/ · **sha256:** 9204b827d069
**Thời lượng / khổ / fps:** 16 s · 720×1280 (9:16) · 30
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–5 s | Cận macro lọ serum, nhãn có hình phân tử nét mảnh | khung/02.00s.png | R06 | Blender MCP |
| 5–13 s | Máy lặn qua nắp lọ vào chất lỏng đỏ, bọt khí; 4 chữ công dụng lần lượt (Revitalisation², Moisture², Firmness², Radiance²) | ../chuyen_canh_8_mau.png, khung/07.00s.png, khung/10.00s.png | R06 | Blender + Remotion |
| 13–16 s | Hero shot lọ trên bệ, khung lục giác neon; nhãn "UltraCell Intensive-XT", logo | khung/14.00s.png | R01 | Blender |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–16 s | 12 sự kiện, trung vị 1,17 s (0,33–2,8 s), 7 cắt thẳng, 4 chuyển nhiều khung | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–16 s | Bám beat: 0,101 vs ngẫu nhiên 0,129 s (136 BPM) | do_mau_am.txt | R08 | cutting-rhythm.md |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 8,5 s | Zoom +145 %/s (lao vào bọt) | graph/shots.json | R09 | camera Blender, ease in-out |
| 0–16 s | Zoom trung vị 26,8 %/s; shot ≥0,5 s: deu 4, tang_toc 3 — camera 3D luôn tiến | graph/shots.json | R09 | Blender keyframe |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–5 s | Hình cấu trúc phân tử nét mảnh trên nhãn | khung/02.00s.png | R09 | SVG line |
| 13–16 s | Khung lục giác neon quanh bệ | khung/14.00s.png | R09 | Blender emission |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 5–13 s | Bọt khí trong chất lỏng, chiều sâu trường ảnh nông (DOF) | khung/07.00s.png | R11 | Blender particles + DOF |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 5,13 s | Máy lao xuyên nắp lọ vào chất lỏng 11 khung — transition "đi xuyên vật" | ../chuyen_canh_8_mau.png, graph/shots.json | R07 | camera Blender đi xuyên |
| 8,27; 11,0 s | Chuyển 8 khung giữa các cảnh chữ | graph/shots.json, khung/cat_08.27.png | R07 | Blender/Remotion |

## L07 Caption, phụ đề
Không dùng: video không có lời; chữ trên hình là nhãn công dụng (L08), không phải phụ đề.

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 5–13 s | 1 từ nhỏ trắng giữa khung mỗi cảnh, sans mảnh, chỉ số trên "²" kiểu khoa học; chữ nhỏ (~3 % cao) để sản phẩm là nhân vật chính | khung/07.00s.png, khung/10.00s.png | R14 | Remotion, sup |
| 13–16 s | Nhãn sản phẩm "UltraCell Intensive-XT" trên cùng + logo | khung/14.00s.png | R14 | Remotion |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–16 s | Đơn sắc đỏ: bão hoà 238 (gần tối đa), sáng 83. k-means #440007 36 %, #160001 30 %, #7E0219 22 %, #C13C56 9 %, #DAB7BB 3 % | do_mau_am.txt | R15 | render đơn sắc / colorize |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–16 s | Nhạc ~136 BPM, không lời; −14,9 LUFS, LRA 3,8 LU | do_mau_am.txt | R21 | loudnorm |
| 10,59 s | Cao tần 14,6× (nghi SFX bọt/whoosh, chưa nghe tai) | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 4 | Chữ công dụng nhỏ | 5–13 s | 4 lợi ích, mỗi cảnh 1 | trắng nhỏ ~3 % cao, chỉ số ² | A1 beat | R14 |
| 3 | Đồ hoạ phân tử / lục giác | 0–5; 13–16 s | ngôn ngữ khoa học | nét mảnh, neon | lớp 1 | R09 |
| 2 | Bọt + DOF | 5–13 s | chất liệu sản phẩm | particles, DOF nông | lớp 1 | R11 |
| 1 | Render 3D lọ, camera đi xuyên | 0–16 s | sản phẩm là nhân vật | zoom TB 26,8 %/s, đơn sắc đỏ | A1 | R05 |
| A1 | Nhạc | 0–16 s | lưới cắt | 136 BPM, cắt bám beat | — | R16 |
| A2 | SFX (nghi) | 10,59 s | nhấn | cao tần 14,6× | lớp 2 | R19 |

**Tổng số lớp:** 4 lớp hình + 2 lớp âm thanh = 6.

## Cốt lõi
1. **Một màu duy nhất (đỏ đậm, bão hoà 238)** làm nhận diện sản phẩm.
2. **Camera đi xuyên vật để chuyển cảnh** (nắp lọ → chất lỏng), không dùng transition phẳng.
3. **Chữ nhỏ, 1 từ/cảnh**, sản phẩm chiếm khung; cắt bám beat 136 BPM.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Beat nhạc, 1 cảnh/2–3 beat | 136 BPM | cutting-rhythm.md | beat_that thấp hơn ngẫu nhiên |
| 2 | Camera 3D tiến liên tục, đi xuyên vật | zoom ~27 %/s | graph-easing.md, Blender MCP | do_graph zoom trung vị |
| 3 | Chữ công dụng nhỏ giữa khung | ~3 % cao, trắng, ² | typography.md | cao % lệch ≤ 10 % |
| 4 | Màu đơn sắc | k-means 3 tông đỏ chiếm ≥85 % | color.md | do_mau_am |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 5,13 s | L06 + L03 + L05 | Máy lao xuyên nắp vào chất lỏng, bọt bung ra, chữ công dụng đầu tiên xuất hiện sau đó | ../chuyen_canh_8_mau.png, khung/07.00s.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Chuyển cảnh "đi xuyên vật" khi camera 3D tiến liên tục | R07 | MỚI (đề xuất) | 5,13 s |
| Màu đơn sắc làm nhận diện; chữ nhỏ để sản phẩm chính | R15 | K17 | 0–16 s |
