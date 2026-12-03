# Chỉ đạo hình (art direction): phong cách, bảng màu, bố cục, style frame (R02 chủ trì; phối R01, R14, R15, R05)

> Bản 04/12/2026 (TC-20261203-06). Số đo từ 12 video mẫu: màu/độ sáng từ `do_mau_am.json`; vị trí mặt bằng OpenCV Haar (`haarcascade_frontalface_default`, 1 khung/giây).
> Màu chi tiết: color.md (R15). Chữ: typography.md (R14). File này lo **sự thống nhất của cả video**.

## 0. Hiểu nhầm hay gặp
- Chỉ đạo hình không phải chọn hiệu ứng. Nó là **bộ quy định nhìn** chung cho mọi vai: màu nào, sáng tối ra sao, chủ thể đặt ở đâu, chữ nằm vùng nào, chất liệu gì. Các vai làm theo bộ quy định này.
- Một video = một phong cách. Đổi phong cách giữa chừng chỉ khi đó là chủ ý (đổi chương, K39) và được ghi trong kế hoạch.
- Phong cách không lấy từ video cũ đã duyệt (policy OWNER-REUSE-20261203). Căn cứ: lời Dũng → mẫu Dũng chọn → mã K.

## 1. Bộ quy định nhìn (style guide) gồm 7 thành phần
| # | Thành phần | Quy định gì | Đo / kiểm bằng |
|---|---|---|---|
| 1 | Tông tổng thể | sáng TB, tương phản, bão hoà | `do_mau_am.py` (sang, tuong_phan, bao_hoa) |
| 2 | Bảng màu | 3–5 màu chính có tỉ lệ; màu nhấn lấy từ cảnh (K16), tối đa 3 tông chữ (K14) | k-means `do_mau_am.py`; `boc_chu.py` cho chữ |
| 3 | Bố cục chủ thể | vị trí mặt/vật chính theo % khung, cỡ chủ thể | Haar (mục 4) hoặc đo tay trên khung trích |
| 4 | Vùng chữ | dải đặt chữ, phụ đề (K03: chữ 14–65 % cao, phụ đề 47–66 %) | đo bbox chữ trên khung |
| 5 | Chất liệu | grain, vignette, độ nét, độ mềm | effects-vfx.md |
| 6 | Hệ đồ hoạ | độ dày nét icon, bo góc, kiểu khung (K19) | motion-icons.md |
| 7 | Style frame | 2–3 khung "sau khi dựng" mẫu cho cả video (K28) | render still Remotion |

## 2. Số đo thật từ 12 mẫu
| Pin | Loại | Bão hoà | Sáng TB | Tương phản | 3 màu lớn nhất (tỉ lệ) | Mặt: tâm x, y / cao (% khung) |
|---|---|---|---|---|---|---|
| 1023 | BĐS nói + đồ hoạ | 49 | 130 | 89 | #171817 28 %, #E9ECF0 27 %, #42403C 19 % | 54 %, 32 % / 13,0 % |
| 1100 | BĐS nói, kinetic | 91 | 120 | 66 | #151E13, #7B7460, #4A5032 | 50 %, 35 % / 6,9 % |
| 1123 | BĐS nói | 74 | 160 | 76 | #EEECDA, #24271E, #CEC5B3 | 50 %, 35 % / 7,2 % |
| 442 | BĐS nói | 43 | 134 | 73 | #AFACAC, #181513, #857D77 | 52 %, 26 % / 12,0 % |
| 774 | BĐS tour + nói | 54 | 154 | 59 | #BDB4B2, #959292, #302B22 | 53 %, 42 % / 6,2 % |
| 838 | BĐS cinematic | 51 | 145 | 67 | #B3ADB0, #5A4B4A, #907E78 | 53 %, 33 % / 5,9 % |
| 1147 | BĐS tour | 52 | 136 | 54 | #9F9F9F, #6E6457, #2C2D2C | ít mặt (3/50) |
| 692 | nói (khung portfolio) | 64 | 135 | 54 | màu lẫn nền be khung ngoài | 49 %, 35 % / 6,3 % |
| 991 | đất nền drone (AI) | 98 | 137 | 60 | #685B3D, #6F858D, #B38254 | ít mặt |
| 1086 | collage chữ | 82 | 116 | 60 | #727551, #3C563C, #20211C | ít mặt |
| 127 | sản phẩm 3D | 238 | 83 | 60 | #440007, #160001, #7E0219 | không có |
| 328 | explainer 2D | 109 | 227 | 23 | #A7CF68, #EFCC78, #FCF1DE | không có |

**Rút ra (số đo, không phải luật):**
- 8 mẫu BĐS: bão hoà **43–91** (thấp–vừa), sáng TB **120–160**, mảng lớn trung tính/trầm. Khớp K17.
- Người nói: tâm mặt ở **x 49–54 %** (giữa khung), **y 26–42 %** (phần trên khung). Mặt cao **6–13 %** khung. Vùng giữa–dưới khung để trống cho phụ đề (K03 47–66 %).
- Mẫu khác thể loại khác hẳn: sản phẩm 3D bão hoà 238 đơn sắc; explainer sáng 227, tương phản 23. → Bộ quy định nhìn phải theo **thể loại + mẫu Dũng chọn**, không lấy một bộ chung.

## 3. Cách làm
1. **Đầu vào:** brief, mẫu tham chiếu Dũng chọn (luật 10), bảng footage. Không có mẫu → hỏi, không lấy file gần nhất.
2. **Đo mẫu:** đặt video vào thư mục `<id>/video.mp4`, chạy `python studio/scripts/do_graph_chuyen_dong.py <id>/video.mp4 --out <id>/graph` rồi `python studio/scripts/do_mau_am.py <id>` (cần `graph/shots.json`) → tông, bảng màu trong `do_mau_am.json` mục `mau`; đo mặt/chủ thể (mục 4); đo chữ bằng `boc_chu.py`.
3. **Đo footage của job** bằng cùng lệnh → biết khoảng cách footage ↔ mẫu (footage tối hơn, bão hoà cao hơn…).
4. **Viết bộ quy định nhìn** đủ 7 thành phần (mục 1), mỗi dòng ghi nguồn: lời Dũng / mẫu nào / mã K. Không có căn cứ → ghi "chưa có căn cứ đã học" và hỏi (luật 6).
5. **Làm 2–3 style frame** trên footage thật của job: khung có chữ, màu, vị trí như bản dựng (K28). Render still (đã chạy 04/12): `cd toolkit && npx remotion still <file.jsx> <Comp> out/style.png --frame=<n>`.
6. **Trình Dũng:** khung mẫu cạnh style frame + bảng số đo. Dũng duyệt → gửi bộ quy định cho mọi vai (layer-sync.md).
7. **Trong khi dựng:** mỗi preview đo lại tông và bảng màu; lệch quá 15 % so với quy định → báo vai liên quan.

## 4. Đo bố cục chủ thể (đã chạy trên 12 mẫu)
```python
casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
fs = casc.detectMultiScale(gray, 1.1, 6, minSize=(int(W*0.06),)*2)   # mỗi 1 s lấy 1 khung
# lấy mặt lớn nhất → tâm x,y và chiều cao theo % khung; báo trung vị
```
Giới hạn: Haar chỉ bắt mặt nhìn thẳng; mặt nghiêng, nhỏ (< 6 % rộng) bị bỏ sót (774 chỉ bắt 29/59 khung). Dùng làm số tham khảo, soát mắt khung trích.

## 5. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Job mới có mẫu | đo mẫu → bộ quy định nhìn → style frame → duyệt, **trước** khi dựng |
| Footage nhiều nguồn khác màu | quy định tông đích; R15 kéo mọi clip về tông đó (color.md); grain chung (effects-vfx.md) |
| Người nói | mặt ở 1/3 trên, giữa khung; chữ không đè mặt; phụ đề dải 47–66 % |
| Tour không người | quy định đường dọc thẳng (K30), nhãn phòng cùng font/vị trí (K33) |
| Video nhiều chương | mỗi chương 1 màu nền/tông, giữ hệ chữ và đồ hoạ (K39) |

## 6. Kiểm trước khi giao
- Có bộ quy định nhìn 7 thành phần, mỗi dòng có nguồn.
- Style frame đã được Dũng duyệt trước khi dựng hàng loạt.
- Preview cuối: sáng TB, bão hoà lệch ≤ 15 % so với quy định; chữ trong vùng K03; mặt không bị chữ đè.
- Không dùng mẫu card AI bị cấm (OWNER-VIDEO-STYLE-20261201).
