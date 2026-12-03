# Nghiên cứu video mẫu: tìm, tải, đo, phân tích (R25 chủ trì; phối R01, R02, mọi vai đọc kết quả)

> Bản 04/12/2026 (TC-20261203-06). Rút từ việc thật: 12 video mẫu Pinterest đã tải và phân tích PASS (`studio/knowledge/mau-da-phan-tich/README.md`).
> Quy trình "dựng giống mẫu" 6 bước ở SKILL.md. File này lo phần **trước** đó: có mẫu đúng và số đo đúng.

## 0. Hiểu nhầm hay gặp
- Mẫu không phải chuẩn của job (policy OWNER-REUSE-20261203). Job dùng mẫu nào thì **Dũng chọn**. R25 tìm và đo; không tự chọn mẫu cho job.
- Nhìn khung mỗi 1 s là không đủ. Ghi chép cũ của pin 1147 ghi nhịp "1,5–3 s", đo máy ra trung vị 0,79 s. Luôn đo máy trước, nhìn sau.
- Số đo của máy cũng có thể sai theo loại video (mục 4). Đo xong phải soát khung trích.

## 1. Kết quả nghiên cứu một mẫu gồm 6 phần
| # | Phần | File |
|---|---|---|
| 1 | Bản sao + metadata nguồn | `<id>/video.mp4`, `video.info.json` (yt-dlp), sha256 |
| 2 | Graph chuyển động, cắt shot | `<id>/graph/shots.json`, `graph.csv` |
| 3 | Màu, âm, beat, LUFS, khung trích | `<id>/do_mau_am.json`, `do_mau_am.txt`, `khung/` |
| 4 | Lời có mốc từ | `<id>/loi.json` (faster-whisper) |
| 5 | Chữ: màu, cỡ, viền, quầng, font | `typo/boc_chu_*.json`, WhatTheFont (typography.md 3a) |
| 6 | Phiếu 10 lớp + ngăn xếp lớp + cốt lõi + công thức | `<id>/PHAN_TICH.md` (mẫu `studio/knowledge/mau/PHAN_TICH_MAU.md`), PASS `kiem_phan_tich_mau.py` |

## 2. Cách làm
1. **Tìm** (khi Dũng giao tìm mẫu): trình duyệt tích hợp (Preference #209), Pinterest/YouTube theo từ khoá thể loại + phong cách Dũng nói. Ghi mỗi ứng viên: link, thể loại, 1 dòng vì sao hợp, độ dài. Trình Dũng danh sách để chọn.
2. **Tải** chỉ khi Dũng cho phép tải (ghi câu cho phép vào README): `yt-dlp -o "<id>/video.%(ext)s" --write-info-json <link>` (yt-dlp 2026.10.26 có trên máy). Bản sao chỉ để phân tích, không đưa vào video giao.
3. **Đo theo thứ tự** (mỗi bước cần đầu ra bước trước):
   ```
   python studio/scripts/do_graph_chuyen_dong.py <id>/video.mp4 --out <id>/graph
   python studio/scripts/do_mau_am.py <id>                # cần graph/shots.json
   python -c "...faster-whisper small cpu int8, word_timestamps..."   # → <id>/loi.json (scriptwriting.md mục 5)
   python studio/scripts/boc_chu.py <khung.png> --vung x,y,w,h --chu "TEXT"
   ```
4. **Soát khung**: mở `khung/tong_quan.png` và các `khung/cat_*.png` (cặp trước|sau mỗi cú cắt). Đánh dấu cú cắt thừa/thiếu.
5. **Điền phiếu** 10 lớp, ngăn xếp lớp, cốt lõi, công thức, bài học (mã K hoặc "MỚI (đề xuất)"). Chạy `python studio/scripts/kiem_phan_tich_mau.py <id>/PHAN_TICH.md` tới PASS.
6. **Cập nhật README** của thư mục mẫu (số shot đã gộp, trung vị, trạng thái phiếu).
7. **Bài học MỚI** chỉ là đề xuất; thành mã K khi Dũng duyệt (không tự thêm K).

## 3. Thời gian thực tế
Mỗi mẫu 20–70 s: đo máy vài phút; whisper `small` CPU ~0,65 s cho mỗi 1 s âm (đo 04/12); phần chậm nhất là soát khung và viết phiếu.

## 4. Bẫy đã gặp khi đo (từ 12 mẫu)
| Loại video | Bẫy | Cách xử lý | Mẫu |
|---|---|---|---|
| Toàn đồ hoạ / chữ trên nền phẳng | `do_graph` đếm chữ đổi là "cắt" (1086: 20 cắt, gộp còn 10) | gộp chuyển nhiều khung, soát `cat_*.png` | 1086, 328 |
| Bài đăng portfolio có khung ngoài | màu k-means lẫn màu khung/nền giấy | cắt vùng video trước khi đo màu | 692 |
| Video AI sinh | nhịp cắt, chuyển động không theo luật dựng người | chỉ học ý tưởng, không lấy số nhịp làm chuẩn | 991 |
| Nhạc dày onset | so cắt với onset luôn "trùng" | so cắt với **beat** và mức ngẫu nhiên (cutting-rhythm.md) | mọi mẫu |
| Lời là bài hát | whisper ra lời bài hát, không phải lời dẫn | ghi rõ trong phiếu, L10 | 991 |
| whisper `large-v3` | mất dấu câu → không tách câu | dùng `small` khi cần câu | 1123 (thử 04/12) |
| Mặt nghiêng/nhỏ | Haar bỏ sót | số vị trí mặt chỉ tham khảo | 774 |

## 5. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Dũng gửi link mẫu | tải (nếu được phép) → đo đủ 6 phần → phiếu → trình cốt lõi |
| Dũng gửi ảnh mẫu (không video) | đo chữ/màu trên ảnh (`boc_chu.py`, k-means), bỏ phần nhịp/âm |
| Dũng nói "giống video X" mà không có file | hỏi file/link, không đoán (luật 10) |
| Cần nhiều mẫu cùng thể loại | so bảng số đo giữa mẫu; ghi điểm chung và điểm khác, không lấy trung bình làm luật |

## 6. Kiểm trước khi giao
- Đủ 6 phần cho mỗi mẫu; phiếu PASS checker.
- Mọi số trong phiếu có file bằng chứng; cú cắt đã soát khung.
- Ghi rõ giới hạn đo (bẫy mục 4) ở đầu phiếu.
