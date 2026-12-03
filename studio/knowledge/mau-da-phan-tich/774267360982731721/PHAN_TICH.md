# Phiếu phân tích video mẫu — "SOLD…" walk-and-talk (pin 774267360982731721, Alexandru)

<!-- TC-20261203-06. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích.
Số đo: graph/shots.json, do_mau_am.txt, loi.json, ../typo/boc_chu_10_khung.json. Giới hạn: 15,6 s đo ra transition 9 khung
thật ra là cú đẩy máy nhanh liên tục (../chuyen_canh_8_mau.png). -->

**Video:** `studio/knowledge/mau-da-phan-tich/774267360982731721/video.mp4`
**Nguồn:** https://www.pinterest.com/pin/774267360982731721/ · **sha256:** a55d1ce47130
**Thời lượng / khổ / fps:** 58,73 s · 720×1280 (9:16) · 30
**Graph đo:** `graph/shots.json`, `graph/graph.csv` · **Khung trích:** `khung/`, `../typo/khung_chu_7742_*.png`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–10 s | Hook kết quả: "This house sold with 50 % table in…" — người môi giới đi bộ ngoài trời, chữ "THIS HOME", "60 DAYS", "1.7 MILLION" | loi.json, khung/05.00s.png, khung/07.00s.png | R06 | FFmpeg + Remotion |
| 11–41 s | Cách làm: B-roll nội thất gimbal 11–18 s, người nói tiếp, "SOLD" khổng lồ sau người ở 40 s | khung/tong_quan.png, khung/40.00s.png | R06 | FFmpeg |
| 41–58,7 s | CTA chữ thường nhỏ 41–45 s, rồi montage drone/nội thất không chữ 46–58 s | khung/43.00s.png, khung/50.00s.png | R06 | FFmpeg |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–58,7 s | 24 shot, trung vị 1,02 s (0,27–10,57 s), 12 cắt thẳng, 11 transition | do_mau_am.txt, graph/shots.json | R08 | FFmpeg |
| 0–58,7 s | Không khoá beat: 0,161 vs ngẫu nhiên 0,125 s | do_mau_am.txt | R08 | cut list theo lời |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–58,7 s | Năng động: zoom trung vị 31,6 %/s (cao nhất nhóm BĐS); shot ≥0,5 s: giam_toc 8, tang_toc 6, deu 5 | graph/shots.json | R09 | Remotion zoom log |
| 49,47 s | Đỉnh 407,3 %w/s tang_toc (montage cuối) | graph/shots.json | R09 | speed ramp |
| 14,57 s | Zoom 106 %/s: cú đẩy máy nhanh liên tục | graph/shots.json, ../chuyen_canh_8_mau.png | R09 | footage gimbal |

## L04 Motion graphics, icon, đồ hoạ
Không dùng: khung/tong_quan.png không thấy icon hay đồ hoạ; toàn bộ đồ hoạ là chữ (L08).

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 40 s | "SOLD" đỏ khổng lồ đặt **sau người** | khung/40.00s.png | R12 | tách người + chữ kẹp giữa |
| 26,2 s | Mặt nạ chữ "S" khổng lồ làm cửa sổ chuyển cảnh | ../chuyen_canh_8_mau.png | R10 | Remotion mask chữ scale lên |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 25,57–26,2 s | Letter-mask "S": cảnh sau hiện trong lòng chữ, chữ phóng to tới tràn khung (3 lần 2 khung đo được) | ../chuyen_canh_8_mau.png, graph/shots.json | R07 | Remotion clipPath/mask bằng chữ, scale log |
| 10,57; 46,47 s | Transition 6 và 9 khung (đẩy nhanh + nhòe) | graph/shots.json, khung/cat_10.57.png | R07 | zoom blur |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 41–45 s | CTA chữ thường trắng nhỏ ~1 dòng; ngoài ra không có phụ đề chạy | khung/43.00s.png | R13 | Remotion |
| 0–10 s | Chữ trên màn **diễn giải** lời: nói "This house" → chữ "THIS HOME" | loi.json, khung/03.00s.png | R13 | biên tập chữ theo ý |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 6,3 s | "for a" serif nghiêng nhỏ trắng; "RECORD-BREAKING" sans hẹp nghiêng trắng; "PRICE OF" sans đặc hẹp đỏ thẫm #6F0309 (viền #8B6764, bóng tối 10 px), cao 13 % khung | ../typo/khung_chu_7742_6.3.png, ../typo/boc_chu_10_khung.json | R14 | Impact-kiểu + drop-shadow |
| 36,3 s | "Buyers" sans hẹp tròn, **lấp gradient/ảnh** (#C9CC61 → tối), cao 10,9 %, quầng 30 px; chữ nối "a ose" nghiêng nhỏ | ../typo/khung_chu_7742_36.3.png | R14 | background-clip:text (demo cảnh Lấp ảnh) |
| 4,35–7,23 s | Chữ khoá hiện ≤0,4 s sau lời: "60 days" nói 4,35 s → chữ 5 s; "1.7 million" 6,61 s → 7 s | loi.json, khung/05.00s.png, khung/07.00s.png | R14 | mốc từ |
| 0–40 s | Bảng màu theo vai: đỏ = kết quả (THIS HOME, 60 DAYS, SOLD), xanh nhạt = số tiền (1.7 MILLION), xanh lá = PROPERTIES, trắng = chữ nối | khung/tong_quan.png | R14 | typography.md mục 1 |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–58,7 s | Sáng (TB 154), bão hoà 54. k-means #BDB4B2 33 %, #959292 23 %, #302B22 17 %, #716751 17 %, #E4E1E4 10 % | do_mau_am.txt | R15 | curves |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–58,7 s | Lời + nhạc ~129 BPM; −14,3 LUFS, LRA 6,7 LU (rộng nhất nhóm: đoạn cuối nhạc lên) | do_mau_am.txt | R21 | loudnorm |
| 11,59; 12,49 s | Cao tần 17,3× và 16,1× ở các transition đầu đoạn B-roll | do_mau_am.txt | R19 | kho SFX |

## Ngăn xếp lớp
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 6 | Mặt nạ chữ "S" | 25,57–26,2 s | chuyển cảnh mang thông điệp SOLD | mask chữ scale log tới tràn khung | lớp 1 cả hai cảnh | R10 |
| 5 | Người tách nền đè chữ | 40 s | chữ "SOLD" nằm sau người | mask người | lớp 1 | R12 |
| 4 | Chữ khoá màu theo vai | 0–41 s | nhấn kết quả, số tiền | sans đặc hẹp 10–13 % cao, đỏ/xanh/lá; bóng tối 10 px | A1 | R14 |
| 3 | Chữ nối nghiêng nhỏ | 0–41 s | nối câu, tạo tương phản kiểu | serif/script nghiêng trắng 2–3 % | lớp 4 | R14 |
| 2 | CTA chữ thường | 41–45 s | kêu gọi | trắng nhỏ | A1 | R13 |
| 1 | Footage walk-and-talk + B-roll + drone | 0–58,7 s | nội dung | zoom TB 31,6 %/s, shot trung vị 1,02 s | A1 | R07 |
| A1 | Lời | 0–45 s | trục | loi.json | — | R20 |
| A2 | Nhạc | 0–58,7 s | năng lượng, đẩy cao ở montage cuối | ~129 BPM, LRA 6,7 | — | R16 |
| A3 | Whoosh (nghi) | 11,59; 12,49 s | nhấn transition | cao tần 16–17× | lớp 1 | R19 |

**Tổng số lớp:** 6 lớp hình + 3 lớp âm thanh = 9.

## Cốt lõi
1. **Kết quả trước, cách làm sau:** 10 s đầu là con số thành tích (60 ngày, 1,7 triệu, SOLD).
2. **Màu chữ theo vai thông tin:** đỏ = kết quả, xanh = tiền, trắng = nối; chữ khoá sans đặc hẹp to 10–13 % khung.
3. **Chữ trên màn biên tập lại lời** (THIS HOME thay "This house"), không chép nguyên văn.
4. **Chuyển cảnh mang chữ:** mặt nạ chữ "S" nối với thông điệp SOLD.
5. **Camera luôn chuyển động** (zoom 31,6 %/s) nên chữ không cần hiệu ứng phức tạp.

## Công thức dựng lại
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Viết lại câu hook thành 3–4 chữ khoá kết quả | 1 ý/màn | text-captions.md | chữ trễ lời 0,3–0,6 s |
| 2 | Gán màu theo vai | đỏ #6F0309-kiểu cho kết quả, xanh nhạt cho tiền, trắng nối | typography.md mục 1 dòng 5 | boc_chu màu lệch ≤ 25/255 |
| 3 | Chữ khoá sans đặc hẹp + chữ nối nghiêng | 10–13 % / 2–3 % cao, bóng tối 10 px | typography.md mục 4 | cao % lệch ≤ 10 % |
| 4 | Chữ lấp ảnh cho 1 từ nhấn | gradient chồng ảnh | typography.md mục 4 (Lấp ảnh) | khung cạnh mẫu 36,3 s |
| 5 | Mặt nạ chữ "S" | scale 1→20 log, 6–8 khung | transitions.md | khung giữa thấy cảnh sau trong chữ |
| 6 | Montage cuối không chữ | shot 0,5–1 s, speed ramp | cutting-rhythm.md, graph-easing.md | đỉnh tốc độ cao ở montage |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 4,35–7,23 s | L08 + L10 + L03 | "60 days", "1.7 million" nói ra → chữ đỏ/xanh to hiện ≤0,4 s sau, camera đang đẩy tới | loi.json, khung/05.00s.png, khung/07.00s.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Màu chữ gán theo vai thông tin (kết quả / tiền / nối), không theo sở thích | R14 | MỚI (đề xuất) | 0–40 s |
| Chữ khoá hiện sau lời 0,3–0,6 s | R14 | K10 | 4,35–7,23 s |
| Transition mặt nạ chữ nối với thông điệp | R10 | MỚI (đề xuất) | 26,2 s |
| Chữ to sau người | R12 | K37 | 40 s |
