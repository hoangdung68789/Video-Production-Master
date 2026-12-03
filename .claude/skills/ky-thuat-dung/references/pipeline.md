# Pipeline kỹ thuật: nhận file, kiểm định dạng, proxy, quản lý phiên bản (R03 chủ trì; phối R24, R23)

> Bản 04/12/2026 (TC-20261203-06). Lệnh chạy thật 04/12. Xuất cuối: export-qc.md (R24, K34).

## 0. Hiểu nhầm hay gặp
- Proxy không phải lúc nào cũng có lợi. Thử 04/12: file 720p H.264 8 410 KB → proxy 540p ultrafast 6 655 KB, chỉ nhỏ đi 21 %. Proxy chỉ đáng làm với footage 4K, HEVC, 10-bit hoặc khi Remotion render chậm.
- Không sửa, không ghi đè footage gốc (#60). Mọi file trung gian để trong thư mục job.
- fps lạ là chuyện thường: mẫu có 18, 23,976, 23,976 (2997/125), 29,97, 30, 60 fps. Phải ghi fps thật của từng clip trước khi dựng, không mặc định 30.

## 1. Thành phần pipeline của một job
| # | Thành phần | Nội dung |
|---|---|---|
| 1 | Nhận file | chép (không di chuyển) vào `nguon/`; ghi sha256 |
| 2 | Kiểm định dạng | codec, độ phân giải, fps (r_frame_rate), VFR, xoay (rotation), màu (pix_fmt, color_transfer HDR), âm (codec, sample rate, kênh) |
| 3 | Chuẩn hoá | file dựng: CFR, 8-bit yuv420p, SDR, âm 48 kHz |
| 4 | Proxy (khi cần) | 540p/720p ultrafast, GOP ngắn |
| 5 | Cấu trúc thư mục | `nguon/`, `trung_gian/`, `ban_dung/`, `xuat/`, `HANDOFF.md`, `NHAT_KY_SUA.md` |
| 6 | Phiên bản | giữ 2 bản gần nhất (luật 11, `don_ban_cu.py`) |

## 2. Lệnh (đã chạy 04/12)
```
# kiểm định dạng (JSON)
ffprobe -v error -show_streams -show_format -of json clip.mp4
# VFR? so r_frame_rate với avg_frame_rate; khác nhau → VFR
# chuẩn hoá CFR + SDR 8-bit + âm 48k
ffmpeg -i clip.mov -vf "fps=30,format=yuv420p" -c:v libx264 -crf 16 -preset slow -c:a aac -ar 48000 -b:a 192k chuan.mp4
# HDR (color_transfer=arib-std-b67 hoặc smpte2084) → cần tonemap; chưa thử trên footage thật: chưa kiểm
# proxy
ffmpeg -i clip.mp4 -vf scale=-2:640 -c:v libx264 -preset ultrafast -crf 28 -g 15 -c:a aac -b:a 96k proxy.mp4   # 0,8 s cho clip 50 s 720p
```
Kiểm hàng loạt mọi clip: vòng lặp Python gọi ffprobe, in một bảng codec / WxH / fps / âm (đoạn đã dùng 04/12 để đo 12 mẫu).

## 3. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Footage iPhone HEVC HDR | ghi HDR; chuẩn hoá sang SDR có tonemap và A/B màu với R15 trước khi dựng |
| Clip VFR (điện thoại) | chuẩn hoá CFR trước khi cắt, tránh lệch tiếng |
| Clip có rotation | để ffmpeg tự xoay (mặc định), kiểm WxH sau chuẩn hoá |
| 4K nhiều clip | proxy cho Remotion preview; render cuối dùng file chuẩn hoá |
| Footage 720p H.264 | không proxy |

## 4. Kiểm
- Bảng định dạng mọi clip có trong job; sha256 file gốc không đổi.
- File dựng đều CFR, cùng fps, yuv420p, 48 kHz.
- Thư mục job chỉ còn 2 bản dựng gần nhất.
