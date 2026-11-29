# Tài nguyên cho 28 vai (lập 29/11/2026)

Số tệp đếm từ `studio/assets/catalog.json`: 10 862 tệp, có cả bản trùng giữa các bộ.
- Tra cứu: `python -B -m studio.assets.catalog search '<từ>' --kind <nhóm> --limit 5`.
- Lấy đường dẫn và sha256: lệnh `show`.
- Công cụ: xem bảng "Bộ công cụ" trong skill `video-studio`.
- Mã K: xem `HO_SO_KIEN_THUC.md`.

**Vai không có ô "Kho" là vai dùng quy trình và công cụ, không dùng tệp media.**

| Vai | Kho `Tài nguyên edit` (nhóm, số tệp, từ khoá tra) | Công cụ có sẵn | Kiến thức |
|---|---|---|---|
| R01 Giám đốc sáng tạo | — | mẫu Pinterest trong `references/` | K05, K06, K21 |
| R02 Chỉ đạo hình | `safe-zone` 3 tệp (TikTok) | Pinterest, `specimen.jpg` | K17, K33 |
| R03 Kỹ thuật | — | `studio/core/capabilities.json`, FFmpeg, Remotion (READY), HyperFrames CLI | `capabilities.json` |
| R04 Phân tích footage | — | ffprobe, `kb60/khung_sau_dung.py` (đo sáng, Haar mặt), whisper large-v3 | MEMORY "Lời 0069", "clip 0054" |
| R05 Quay phim | — | Pinterest Q1, Q2 | K30, K31 |
| R06 Kịch bản | — | `KICH_BAN_60s.md` | K01, K02, K31 |
| R07 Dựng | `transition` 65 (Transition Film) | FFmpeg | K02, K04, K26, K32 |
| R08 Nhịp, retime | — | Remotion, GSAP, `motion-design-skill` | K02 |
| R09 Motion | `overlay` 56 (2D ANIMATED), 23 (ANIMATED ICON); `toolkit` Lottie và Rive | Remotion, GSAP, Lottie | K16, K19–K22 |
| R10 Thiết kế hiệu ứng | `transition` 65; `background` 12 (Leaks BG) | `effect-design-engineering` | K04, K32 |
| R11 Kỹ sư hiệu ứng | — | three.js, Postprocessing, Satori (chưa dựng thử) | chưa có bài |
| R12 VFX, che mờ | — | OpenCV (so khớp mẫu đa tỉ lệ ở `khung_sau_dung.py`) | K27 |
| R13 Nội dung chữ | — | — | K10, K13 |
| R14 Typography | `font` 881 tệp, đã kiểm 189/777 font đủ dấu | fontTools | K07–K13 |
| R15 Màu | `lut` 1460, trong đó `01_BDS-UuTien` 109 tệp (A_TuNhien-NoiThat 75, B_SangAm-NgoaiThat 34) | k-means đo màu, FFmpeg lut3d | K14–K18, K33 |
| R16–R18 Nhạc | `music` 1718 (Cinematic 168, Quảng cáo 127, Cảm xúc 106, Chill & Vlog 64…); nhóm `reference` có 184 tệp, phần lớn là README hoặc giấy phép đi kèm các gói nhạc | FFmpeg, MAP | K25 |
| R19 SFX | `sfx` 6413 (whoosh 236, Riser 207, Làm Nổi Bật Thông Tin 29, Pop 19, Highlight 15, GLEAM 12, UI 66…); đỉnh đã đo ở MEMORY | argmax đỉnh | K23, K24 |
| R20 Lời | — | whisper large-v3; whisperX chưa cài | K26 |
| R21 Mix | — | FFmpeg (sidechain, loudnorm) | K25 |
| R22 Mastering | — | FFmpeg ebur128 | K35 |
| R23 Ghép | — | `plan_rev2.py`, các script `khung_*` | K28 |
| R24 Render | — | FFmpeg, ffprobe | K34 (mã XUAT1) |
| R25 Nghiên cứu mẫu | — | trình duyệt + JS tua khung (skill §7), yt-dlp | quy trình §7 |
| R26 Soát tuân thủ | — | `kiem_vai_tro.py`, `studio/runtime/test_*` | mọi mã kiểm |
| R27 Soát chuyên gia | — | khung `tong_hop.jpg`, so A/B | các dòng "soát mắt" |
| R28 Điều phối | — | `orchestrator.py`, `a5_controller.py`, `hook_luat.py` | K29 |

## Còn thiếu (chưa có trong kho, chưa tìm nguồn ngoài)
- ~~Icon bản đồ~~: đã có Lucide (29/11, xem dưới).
- Room tone: đã có 1 tệp BigSoundBank (29/11, chờ Dũng nghe). Tiếng môi trường đô thị Việt Nam vẫn thiếu. `sfx` Môi Trường & Thiên Nhiên có 27 tệp, chưa nghe.
- Công cụ lọc ồn lời: chưa có.
- Gói khung kiểu Before/After.

Không tự tải tài nguyên ngoài. Khi cần, đề xuất cho Dũng trước.

## Đã tải (29/11, Dũng chọn "Lucide + BigSoundBank")
- Icon: `lucide-static` 1.83.0 trong `toolkit/`, SVG ở `toolkit/node_modules/lucide-static/icons/`. ISC + MIT (Feather).
- Room tone: `studio/assets/ngoai/bigsoundbank/0080_paris-apartment-closed-window.mp3` (CC0, MP3 44,1 kHz, −27,1 LUFS, LRA 14,1). Chờ Dũng nghe.
- Nguồn, sha256, số đo: `studio/assets/ngoai/README.md`.

## Đề xuất nguồn ngoài (29/11; mục 1 mỗi bảng đã tải)
Điều khoản đọc trên trang chính thức ngày 29/11/2026.

### Icon bản đồ (R09, K19, K31)
| # | Nguồn | Giấy phép (đã đọc) | Hợp K19? | Cách đưa vào |
|---|---|---|---|---|
| 1 (nên dùng) | Lucide, bộ SVG `map-pin`, `map`, `navigation` (https://lucide.dev) | ISC, dùng thương mại được. Icon gốc từ Feather kèm thông báo MIT: giữ cả 2 thông báo | Có. Vector, đổi được màu và độ dày nét (mặc định 2 px) cho khớp hệ chữ | Cài `lucide-static` vào `toolkit/` (npm cục bộ). Làm chuyển động trong Remotion |
| 2 | LottieFiles, mục miễn phí "map pin", "location pin" (https://lottiefiles.com/free-animations/map-pin) | Lottie Simple License: dùng thương mại được, không bắt buộc ghi công. Phân phối lại phải giữ cùng điều khoản | Một phần. Có sẵn chuyển động, nhưng phải sửa màu và nét trong JSON. Mỗi file do người khác tải lên, chất lượng không đều | `lottie-web` đã có trong `toolkit/` |

### Room tone, âm nền (R19, R21)
| # | Nguồn | Giấy phép (đã đọc) | Ghi chú |
|---|---|---|---|
| 1 (nên dùng) | BigSoundBank (https://bigsoundbank.com), ví dụ "Paris Apartment, Closed Window" (4:02, stereo, nhãn Room Tone) | CC0 1.0 / WTFPL, dùng thương mại không giới hạn, không cần ghi công. Âm được ghi "Free and royalty-free" **không đăng ký Content ID** | Ít rủi ro bị nhận bản quyền khi đăng Facebook hoặc TikTok |
| 2 | Freesound, lọc giấy phép CC0 | Phải kiểm từng file (nhiều file là CC-BY, cần ghi công) | Nhiều bản ghi căn hộ, phòng yên tĩnh |
| 3 | Pixabay Sound Effects | Không cần ghi công. Cấm bán hoặc phân phối lại nguyên file. Bản giấy phép đầy đủ (pixabay.com/service/terms) chưa đọc | Dự phòng |
| — | Mixkit | Chưa đọc được văn bản giấy phép SFX (trang chỉ là mục lục) | Chưa đề xuất |

Sau khi tải:
- Ghi nguồn, giấy phép, sha256 vào hồ sơ job.
- Dũng nghe duyệt (Claude không nghe được).
- Chạy `catalog build` nếu đưa vào kho.
