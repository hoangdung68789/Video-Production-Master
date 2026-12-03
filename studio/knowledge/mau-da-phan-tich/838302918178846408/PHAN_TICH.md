# Phiếu phân tích video mẫu — Cinematic listing + agent (Sona Visual, pin 838302918178846408)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json. Lời chỉ có ở 4–12 s; không có chữ trên hình (khung/tong_quan.png). -->

**Video:** `studio/knowledge/mau-da-phan-tich/838302918178846408/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/838302918178846408/ · **sha256:** 97665753709b
**Thời lượng / khổ / fps:** 64,63 s · 720×1280 (9:16) · 29,97
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–4 s | Mở từ đen → ngoại thất | khung/00.00s.png, khung/02.00s.png | R06 | FFmpeg fade |
| 4–12 s | Người môi giới giới thiệu trong bếp: "Welcome to my newest listing in Varsity…" | loi.json, khung/06.00s.png | R06 | FFmpeg |
| 12–64,6 s | Tour nội thất dài bằng gimbal góc siêu rộng, không lời, nhạc dẫn | khung/tong_quan.png | R06 | FFmpeg |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–64,6 s | 42 shot, trung vị 1,57 s (0,03–7,57 s), 39 cắt thẳng, 2 transition | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 12–64,6 s | Không bám beat librosa: 0,22 vs ngẫu nhiên 0,167 s, lệch có dấu −0,213 s (cắt sau beat ~0,2 s) — có thể lệch pha beat của librosa, cần soát tai | do_mau_am.txt | R08 | cutting-rhythm.md |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 12–64,6 s | Đều: shot ≥0,5 s có deu 26/40, dung_yen 7; zoom trung vị 8,9 %/s — gimbal tiến/lùi đều suốt tour | graph/shots.json | R09 | footage gimbal |
| 13,65; 53,99 s | Zoom −57 và +56 %/s: hai cú lao lùi/tiến mạnh nhất | graph/shots.json | R09 | footage |

## L04 Motion graphics, icon, đồ hoạ
Không dùng: khung/tong_quan.png không có icon hay đồ hoạ ở mọi giây 0–64 s.

## L05 Effects, VFX
Không dùng: không thấy blur, grain, light leak hay mask trên khung trích; hình sạch kiểu điện ảnh.

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0,07 s | Mở từ đen 5 khung | graph/shots.json, khung/cat_00.07.png | R07 | fade |
| 33,17 s | Transition 2 khung; còn lại toàn cắt thẳng | graph/shots.json | R07 | FFmpeg |

## L07 Caption, phụ đề
Không dùng: không có phụ đề trên hình kể cả đoạn có lời 4–12 s (khung/06.00s.png, khung/10.00s.png).

## L08 Typography, chữ động
Không dùng: không có chữ trên hình ở mọi khung trích (khung/tong_quan.png); mẫu dùng để học nhịp tour, không học chữ.

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–64,6 s | Trung tính, bão hoà 51, sáng 145. k-means #B3ADB0 25 %, gỗ #5A4B4A 22 %, #907E78 21 %, #D9DBE3 17 %, tối #201A17 15 % | do_mau_am.txt | R15 | curves |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–64,6 s | Nhạc ~112 BPM dẫn cả bài, lời chỉ 4–12 s; −13,1 LUFS (to nhất nhóm BĐS), LRA 3,6 LU | do_mau_am.txt, loi.json | R21 | loudnorm |
| 12,86–61,71 s | 8 đỉnh cao tần 21–25× trung vị cách đều — nhiều khả năng là hi-hat/crash của nhạc (chưa nghe tai) | do_mau_am.txt | R19 | — |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 2 | Người giới thiệu | 4–12 s | tạo người thật đứng sau listing | bếp, máy đứng | A1 | R05 |
| 1 | Tour gimbal siêu rộng | 0–64,6 s | cho người xem "đi" trong nhà | deu, zoom 8,9 %/s, shot 1,57 s | A2 | R07 |
| A1 | Lời | 4–12 s | giới thiệu | loi.json | — | R20 |
| A2 | Nhạc | 0–64,6 s | dẫn nhịp tour | ~112 BPM, −13,1 LUFS | — | R16 |

**Tổng số lớp:** 2 lớp hình + 2 lớp âm thanh = 4.

## Cốt lõi
1. **Tour liền mạch bằng gimbal đều:** 26/40 shot nhãn deu, cắt thẳng 39/42 — chuyển động máy thay cho hiệu ứng.
2. **Người thật chỉ 8 s đầu** rồi nhường cho nhà và nhạc.
3. **Nhạc to, không chữ:** −13,1 LUFS, hình sạch hoàn toàn.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Quay gimbal siêu rộng, tốc đều | tiến/lùi đều | footage-restoration.md (chống rung nếu cần) | do_graph: deu chiếm đa số |
| 2 | Chọn đoạn 1–2 s mỗi shot | trung vị ~1,6 s | cutting-rhythm.md | trung vị shot |
| 3 | Cắt thẳng nối hướng chuyển động | cùng chiều máy hai shot | transitions.md | không có transition hiệu ứng |
| 4 | Mix nhạc chủ đạo | ~−13 LUFS theo mẫu hoặc K35 | audio.md | ebur128 |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 12–64,6 s | L02 + L03 + L10 | Cắt thẳng giữa các shot gimbal cùng chiều đều, nhạc dẫn: chuỗi shot đọc như một chuyển động dài | graph/shots.json, khung/tong_quan.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Tour không chữ: nối các shot gimbal cùng chiều bằng cắt thẳng | R07 | K30 | 12–64,6 s |
| Đỉnh cao tần đều đặn có thể là nhạc, phải nghe tai trước khi coi là SFX | R19 | MỚI (đề xuất) | 12,86–61,71 s |
