# Phối hợp lớp (R01 giám đốc sáng tạo, R23 ghép, R28 điều phối)

## 1. Cốt lõi
1. **Mọi lớp phục vụ một cảm xúc của cảnh** (K06) và chỉ nhấn ở khoảnh khắc nổi bật, không quá nửa số cảnh (K05).
2. **Một nguồn thời gian chung — bảng đồng bộ.** Thứ tự dựng: beat + lời → cú cắt → đỉnh graph → chữ → SFX → màu → mix. Lớp sau lấy mốc từ lớp trước, không tự đặt mốc riêng.
3. **Mỗi khoảnh khắc nhấn có ≥2 vai cùng mốc** (K21): ví dụ cú cắt + đỉnh push + chữ to + whoosh trong cùng ±2 khung.
4. **Có thứ tự trên–dưới rõ ràng** (ngăn xếp lớp) và mỗi lớp có lý do; lớp không dùng phải ghi "Không dùng: <lý do>".

## 2. Ngăn xếp lớp chuẩn của một video dọc BĐS (trên → dưới)
| z | Lớp | Vai | Thời gian | Phụ thuộc |
|---|---|---|---|---|
| 10 | Thương hiệu, logo, thẻ kết | R01, R14 | cuối | lời mời |
| 9 | Vật che trước chữ (mask) | R12 | khi chữ trong chiều sâu | lớp 8, footage |
| 8 | Chữ tiêu đề / hook | R13, R14 | theo mốc từ | lời, cú cắt |
| 7 | Icon, motion graphics | R09 | theo từ được nói | lời, beat |
| 6 | Phụ đề | R13 | theo mốc từ | lời |
| 5 | Xử lý đọc (lớp tối thích ứng, K11) | R14, R15 | dưới chữ | độ sáng vùng |
| 4 | Hiệu ứng (nhòe, vignette, grain) | R10–R12 | transition, toàn bài | graph |
| 3 | Chỉnh màu | R15 | toàn bài | footage |
| 2 | Graph khung (push, pan, ramp) | R09, R08 | mỗi shot | beat |
| 1 | Footage đã cắt | R07 | lưới cắt | beat, lời |
| A1–A4 | LỜI, NHẠC, SFX, NỀN → MASTER | R16–R22 | toàn bài | lưới cắt, đỉnh graph |

## 3. Bảng đồng bộ (làm trước khi dựng, lưu `dong_bo.csv` trong job)
| mốc (s) | beat/onset | cắt | shot | đỉnh graph | chữ | icon | SFX | cảm xúc |
|---|---|---|---|---|---|---|---|---|
| 21,73 | onset mạnh 21,83 | ✓ | phòng khách rộng | push `day_tha` đỉnh khung đầu | — | — | — | mở ra |
| 24,19 | onset 24,29 | ✓ (zoom-xoay) | bếp | đỉnh tại cắt | — | — | whoosh đỉnh 24,29 | chuyển khu |
| … | | | | | | | | |
Ví dụ dòng lấy theo số đo pin 1147…; job thật lấy từ beat/lời của job.

Sinh khung bảng bằng Python: gộp danh sách beat (cutting-rhythm.md 3.1), mốc từ (text-captions.md 3.1), danh sách cắt (cutting-rhythm.md 3.2) theo thời gian, rồi điền shot/graph/chữ/SFX.

## 4. Công thức "dựng giống mẫu" — mẫu pin 1147… (đoạn 21–45 s)
1. Lấy beat nhạc của job; cắt mỗi 1 beat, cắt sớm ~0,1 s trước beat librosa (L02; kiểm bằng do_mau_am.py, cutting-rhythm.md mục 5).
2. Mỗi shot: 0,2 s đầu chuyển động mạnh giảm tốc (`day_tha`, zoom/pan) rồi thân shot tuyến tính chậm (zoom 13–24 %/s, log) (L03).
3. Đổi khu vực nhà: 1 transition ~0,2 s (zoom-xoay hoặc whip có động cơ) + whoosh đỉnh trùng khung giữa (L06, L10) — hỏi Dũng về K04 nếu muốn 2 kiểu.
4. Không chữ trong đoạn tour nhịp nhanh, chỉ hình + nhạc (mẫu chỉ có chữ ở hook, giữa bài 13–17 s, kết).
5. Màu trung tính, bão hoà thấp (L09), mix ~−14,5 LUFS nếu theo mẫu hoặc −18 theo K35 (Dũng chọn).
6. Đo bản thử bằng `do_graph_chuyen_dong.py`: shot trung vị ≈ 0,8 s, mỗi shot nhãn `giam_toc` hoặc đỉnh ở khung đầu, lệch cắt–beat ≈ −0,1 s.

## 5. Kiểm phối hợp
- Mọi khoảnh khắc nhấn trong bảng đồng bộ có ≥2 vai cùng mốc (K21) và số khoảnh khắc nhấn ≤ nửa số cảnh (K05).
- `kiem_vai_tro.py` PASS (luật 8) trước khi gửi khung.
- Khung sau dựng (K28) tại mỗi mốc nhấn, đặt cạnh khung mẫu.

## 6. Nguồn
- Pin 1147…: `PHAN_TICH.md` mục "Phối hợp giữa các lớp".
- K05, K06, K21, K28; CORE mục 6.1 (Shared Creative Intent, handoff giữa vai); mục 24 (Timeline Intelligence, track/layer/bus).
