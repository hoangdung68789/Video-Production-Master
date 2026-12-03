# Quay phim và đọc footage theo góc máy: khung hình, chuyển động máy, chống rung (R05 chủ trì; phối R02, R04, R07)

> Bản 04/12/2026 (TC-20261203-06). Studio thường **nhận footage đã quay**. Việc chính của R05 là đọc, chọn và xử lý góc máy; khi Dũng sắp quay thì viết danh sách cảnh (mục 5).
> Nhãn chuyển động từ `do_graph_chuyen_dong.py`; thử chống rung chạy 04/12 trên `1147…/video.mp4`.

## 0. Hiểu nhầm hay gặp
- Chống rung không phải lúc nào cũng tốt. Thử 04/12 trên shot dừng yên 13,3–17,8 s của 1147: rung trung vị **0,043 px → 0,081 px** sau `deshake`, dịch tối đa 2,41 → 4,66 px. Bộ lọc **làm rung thêm** ở shot vốn ổn. Phải đo trước, chỉ chống rung khi rung đo được cao.
- `vidstab` **không có** trong FFmpeg máy này. Chỉ có `deshake` (yếu hơn). Rung nặng thì thử cắt bỏ đoạn rung hoặc tìm đoạn khác (footage-restoration.md: chọn đoạn tốt hơn sửa đoạn xấu).
- Khung dọc 9:16 từ footage ngang: chủ thể phải nằm trong vùng cắt ở **mọi khung**, không chỉ khung đầu.

## 1. Thành phần đọc một shot
| # | Thành phần | Giá trị | Đo bằng |
|---|---|---|---|
| 1 | Cỡ cảnh | toàn / trung / cận / chi tiết | nhìn khung; cỡ mặt % khung (Haar, art-direction.md) |
| 2 | Góc | ngang mắt / thấp / cao / drone | nhìn khung |
| 3 | Chuyển động máy | dừng yên, đều, tăng tốc, giảm tốc, nhanh-chậm-nhanh | `nhan_toc_do`, `nhan_zoom` trong `graph/shots.json` |
| 4 | Đường dọc | thẳng hay nghiêng (K30) | đo góc cạnh dọc (footage-restoration.md) |
| 5 | Độ rung | rung trung vị (px) | đoạn đo mục 3 |
| 6 | Ánh sáng | cửa sổ cháy, tối, ám màu | histogram, `do_mau_am.py` |
| 7 | Điểm vào / ra dùng được | khung đầu và cuối không giật | khung trích |

## 2. Số đo chuyển động máy của mẫu
Đếm nhãn tốc độ các shot (bỏ shot quá ngắn):
- Tour BĐS 1147: đều 22, tăng tốc 12, giảm tốc 12, dừng yên 2 → máy **luôn chuyển động mượt**.
- Cinematic 838: đều 26, dừng yên 7 → gimbal đều, ít đổi tốc.
- Người nói 1123: đều 6, dừng yên 5 → máy gần như đứng yên, chuyển động do zoom dựng.
- Kinetic 1100: giảm tốc 7 → nhiều cú "vào nhanh rồi dừng" (ease-out, graph-easing.md).
Mọi mẫu Pinterest là bản nén lại 720×1280 H.264, nên không đo được độ nét gốc.

## 3. Cách làm
1. **Đo toàn bộ footage**: `python studio/scripts/do_graph_chuyen_dong.py <clip> --out <clip>_graph` → nhãn chuyển động từng shot.
2. **Đo rung** những shot cầm tay (phaseCorrelate khung-khung, trừ trung bình trượt 9 khung, lấy trung vị độ lệch; cắt bỏ viền 10 %):
   ```python
   d.append(cv2.phaseCorrelate(prev, g)[0])          # g: xám, 360x640, bỏ viền
   j = d - convolve(d, ones(9)/9)                    # phần rung = lệch khỏi đường đi mượt
   rung = median(hypot(j[:,0], j[:,1]))
   ```
   Ngưỡng: chưa có căn cứ đo trên footage rung thật của studio. Ghi số, so A/B bằng mắt, rồi quyết định.
3. **Chống rung nếu cần**: `ffmpeg -i in.mp4 -vf "deshake=rx=32:ry=32,crop=iw*0.92:ih*0.92,scale=720:1280" out.mp4` (đã chạy, 4,5 s mất ~3 s). **Đo lại rung sau lọc**; nếu không giảm thì bỏ.
4. **Khung dọc từ footage ngang**: bám chủ thể bằng TrackerMIL (effects-vfx.md mục 6) → tâm cắt trượt mượt (trung bình trượt) → `crop` theo biểu thức thời gian. Soát khung đầu, giữa, cuối.
5. **Thẳng đường dọc** (K30): footage-restoration.md.
6. Ghi bảng footage: shot, cỡ, góc, chuyển động, rung, đoạn dùng được → R07 cắt.

## 4. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Tour BĐS gimbal đều | giữ chuyển động gốc; cắt ở lúc máy đang chạy để nối chuyển động (match cut K38) |
| Shot dừng yên quá tĩnh | zoom dựng chậm 2–5 %/s (graph-easing.md), không chống rung |
| Cầm tay rung | đo; rung cao → deshake + crop, A/B; không hết → bỏ đoạn đó |
| Drone (991) | đoạn dài 3–6 s, giảm tốc ở cuối; thẳng đường chân trời |
| Phòng 2–4 s mỗi cảnh (K33) | chọn đoạn có chuyển động rõ nhất trong 2–4 s |

## 5. Khi Dũng sắp quay: danh sách cảnh
Mỗi dòng: phòng/cảnh, cỡ, góc, chuyển động (đi tới, lia, nâng), độ dài quay (≥ 6 s để còn chỗ cắt), giờ ánh sáng, ghi chú (tắt đèn ám màu, mở rèm). Quay dọc 9:16 nếu chỉ giao Reels; quay ngang 4K nếu cần cả hai khung.

## 6. Kiểm
- Mọi shot dùng có nhãn chuyển động và đoạn dùng được.
- Shot đã chống rung có số rung trước/sau và rung giảm thật.
- Khung dọc: chủ thể trong khung ở đầu, giữa, cuối mỗi shot.
