# Tài nguyên ngoài (tải 29/11/2026, Dũng chọn "Lucide + BigSoundBank")

Kho `Tài nguyên edit` vẫn chỉ đọc. Tệp tải từ Internet đặt ở đây. File media không đưa vào git (`.gitignore`), chỉ giữ README này.

## Room tone — BigSoundBank
| Mục | Giá trị |
|---|---|
| Tệp | `bigsoundbank/0080_paris-apartment-closed-window.mp3` |
| Nguồn | https://bigsoundbank.com/paris-apartment-closed-window-s0080.html |
| Tác giả | Joseph SARDIN |
| Giấy phép | CC0 1.0 / WTFPL, không cần ghi công, không đăng ký Content ID (đọc trên trang 29/11) |
| Nhóm UCS | AMBRoom |
| sha256 | `ca6f31ea4ef683c0116be04dc022361c6897a73b8617c8f3806bc908b1a3444e` |
| Kích thước | 5 801 275 B |
| Định dạng (ffprobe) | MP3 192 kbps, 44,1 kHz, stereo, 241,63 s |
| Độ to (ebur128) | I −27,1 LUFS, LRA 14,1 LU |

- Bản WAV: tải bằng script bị trả 403, nên lấy bản MP3 công khai mà trình phát trên trang dùng. Cần WAV thì Dũng tự bấm Download trên trang.
- LRA 14,1 LU khá cao với room tone, có thể có tiếng động lẻ. **Chưa nghe, chờ Dũng duyệt.** Dùng làm nền thì cắt đoạn yên và resample 48 kHz (K34).
- Dự phòng cùng trang: "Apartment Closed Window" 3:53, "Inside a House" 1:27, "Sound Atmosphere in a House" 1:47.

## Icon bản đồ — Lucide
| Mục | Giá trị |
|---|---|
| Gói | `lucide-static` 1.83.0 (cài `--save-exact` vào `toolkit/`) |
| SVG | `toolkit/node_modules/lucide-static/icons/*.svg` (map-pin, map-pin-house, map, navigation, building, house…) |
| Giấy phép | ISC, "Copyright (c) 2026 Lucide Icons and Contributors". Icon gốc Feather kèm thông báo MIT: giữ cả hai khi phân phối |
| Nét | `stroke="currentColor" stroke-width="2"`: đổi màu theo bảng tông của job, chỉnh độ dày cho khớp hệ chữ (K19) |

Chưa dựng thử icon trong Remotion (G07 khi job cần).
