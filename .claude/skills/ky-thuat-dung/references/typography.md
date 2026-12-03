# Typography — cấu trúc, thành phần, công cụ để làm chữ giống ảnh/video mẫu (R13, R14, R29; phối R09, R12, R15, R19)

> Dũng gọi chung mọi chữ dùng trong ảnh và video dựng là **Typography**. File này trả lời: chữ trong mẫu gồm những phần nào, đo mỗi phần ra sao, làm lại bằng công cụ nào, kiểm thế nào là giống.
> Lý thuyết sâu (T01–T19) ở skill `typography-text-design`; file này là phần **làm được, có số đo, có code đã chạy**.

## 0. Lỗi hay gặp phải tránh
Khi Dũng nói "màu chữ", "hiệu ứng chữ", AI thường hiểu là **chọn 1 màu phẳng** (trắng, vàng…) rồi tự áp. Sai. "Màu chữ" trong mẫu gần như luôn là **một ngăn xếp**: kiểu lấp (phẳng / gradient / ảnh / kim loại / kính / neon) + viền + bóng + quầng sáng + cách hoà vào cảnh + chuyển động. Trước khi làm:
1. Bóc đủ 11 thành phần ở mục 1 cho **từng loại chữ** trong mẫu (chữ khoá, chữ nối, phụ đề, nhãn, CTA), ghi số đo.
2. Không thay bằng màu "cơ bản" hay kiểu quen tay. Chỗ chưa bóc được thì ghi "chưa đo được" và hỏi Dũng, không đoán.
3. Dựng thử 1 màn, đặt **cạnh khung mẫu** cùng thời điểm, đo lại (mục 3), rồi mới dùng cho cả video.

## 1. Bản đồ 11 thành phần của một chữ

| # | Thành phần | Nhận ra trong mẫu (nhìn / đo gì) | Làm (Remotion CSS — đã chạy) | Tương đương AE / CapCut / Photoshop |
|---|---|---|---|---|
| 1 | **Vai chữ (copy)** | Chữ khoá mang cảm xúc/con số vs chữ nối (the, to, for a) vs phụ đề vs nhãn/CTA. Chữ trên màn thường **diễn giải** lời, không chép (774: lời "This house" → chữ "THIS HOME") | Tách danh sách màn chữ từ `loi.json`: mỗi màn 1 chữ khoá + 0–3 chữ nối | — |
| 2 | **Kiểu chữ (typeface)** | Nhóm: sans đặc hẹp (Impact, Bebas), sans hình học đậm (Poppins, Montserrat), serif hiển thị (Didone, Trajan), serif nghiêng / script làm chữ nối. Xem: chân serif, độ rộng, chữ a/g/R, góc nghiêng | `@font-face` từ file trong `public/` (FontFace + `delayRender`) | Character panel / CapCut "Font" / PS Character |
| 3 | **Thứ bậc + cỡ + chồng** | Đo `cao_khung_%` từng dòng (`boc_chu.py`). Mẫu: chữ khoá 7–13 % chiều cao khung, chữ nối 2–4 %, phụ đề ~3,4 % | Chữ khoá to, chữ nối 35–45 % cỡ; `lineHeight: 1`, dòng chồng sát | Scale / Text box |
| 4 | **Khoảng cách: tracking, leading, hoa/thường** | Tracking giãn (442 TESSA ~0,3 em) = sang, tĩnh; tracking âm (1100 "the") = khối đặc | `letterSpacing` (+ `marginRight` bù để giữ tâm), `textTransform` | Tracking / Leading |
| 5 | **Kiểu lấp (fill)** | Phẳng / gradient / ảnh / kim loại / kính / neon. Đo màu: `boc_chu.py` → `mau_chu`; nhìn biên chữ có đổi màu theo chiều dọc → gradient | Phẳng: `color`. Gradient/kim loại/ảnh: `backgroundImage` + `WebkitBackgroundClip:'text'` + `color:'transparent'` | Gradient Overlay, Fill with image (clipping mask), CapCut "Style" |
| 6 | **Viền, bóng, quầng sáng, đùn khối 3D** | `boc_chu.py` → `vien` (màu vành 1–3 px), `quang.loai` (quầng sáng / bóng tối) + `rong_px` | Glow: nhiều `textShadow` cùng màu chữ, bán kính tăng dần. Bóng: `drop-shadow`. Đùn khối: 10–20 `textShadow` lệch 1 px, tối dần | Layer Style (Stroke, Outer Glow, Drop Shadow, Bevel) / AE Glow / CapCut Shadow-Glow |
| 7 | **Hoà vào cảnh** | Chữ sau người/vật (vật đè lên chữ), chữ bám phối cảnh mặt đất, nền làm tối/mờ để chữ nổi | Sau người: ảnh người đã tách nền đặt **trên** lớp chữ. Phối cảnh: `perspective` + `rotateX/rotateY` | AE Roto Brush + track camera 3D / CapCut "Remove BG" + chồng lớp |
| 8 | **Đơn vị chuyển động** | Từng ký tự / từng từ / cả dòng; đo lệch vào giữa các từ (khung) | Tách chữ thành `span` rồi lệch `frame - i*k` (xem `animation.md`, `remotion-techniques-demo.jsx`) | AE Text Animator + Range Selector / GSAP SplitText / CapCut "In animation" |
| 9 | **Hiệu ứng trên chữ** | Mờ → nét, lộ dần (mask), vệt sáng lướt, chớp, nhòe chuyển động | `filter: blur()`, `clipPath: inset()`, gradient vệt sáng dịch theo khung | AE Fast Box Blur, Linear Wipe, CC Light Sweep |
| 10 | **Hệ phụ đề** | Hộp nền (màu, bo góc, lề), chữ hiện theo từ, từ đang nói đổi màu hay không | Hộp `background` + `borderRadius` + `padding`, từ hiện theo mốc `loi.json` | CapCut Auto captions + style / Premiere Essential Graphics |
| 11 | **Đồng bộ** | Chữ khoá hiện ≤0,4 s sau khi nói từ đó (đo trên 3 mẫu), giữ ~1 s; SFX ở chữ quan trọng | Mốc từ faster_whisper (`text-captions.md` 3.1) | — |

## 2. Số đo thật từ mẫu (14 vùng, 10 khung, `boc_chu.py`)
Nguồn: `studio/knowledge/mau-da-phan-tich/typo/boc_chu_10_khung.json`, khung `typo/khung_chu_*.png` (720×1280).

| Mẫu @ giây | Chữ | Màu chữ | Nền | Tương phản WCAG | Cao % khung | Viền | Quầng/bóng | Kỹ thuật nhìn thấy (mắt) |
|---|---|---|---|---|---|---|---|---|
| 1023 @29,5 | 500 | #2FFEA4 | #1E3923 | 9,4 | 12,8 | — | (đo hụt, mắt thấy glow) | sans đặc hẹp nghiêng, neon xanh bạc hà, nền tối + lưới |
| 1023 @29,5 | 10% | #EEFE0D | #373A1D | 10,5 | 6,8 | — | quầng sáng 22 px | cùng kiểu, vàng chanh |
| 1023 @8,2 | 2 MILLION | #32FAA4 | #1C3A25 | 9,1 | 7,8 | — | (đo hụt) | như trên |
| 1023 @8,2 | phụ đề | #1B7DE8 | #F9F9F6 | 3,9 | 3,4 | — | — | hộp trắng bo góc, sans hình học đậm xanh |
| 1086 @4,5 | HOUR | #E4DEBF | #514B3C | 6,4 | 7,7 | — | quầng sáng 12 px | serif hẹp hoa, kem, glow nhẹ, nền giấy cũ |
| 1100 @25,3 | the | #CBC198 | #394529 | 5,6 | 10,9 | #9A9564 | quầng 30 px | sans tròn cực đậm, kim loại vàng, **sau đầu người** |
| 1100 @8,3 | hours | #E7DCD8 | #643C2D | 7,0 | 6,0 | #BCA99F | quầng 26 px | sans tròn đậm trắng ấm, mờ mềm |
| 442 @1,3 | TESSA | #141416 | #DBE8EF | 14,7 | 10,2 | — | (tối) | serif hoa kiểu Trajan, tracking rất giãn, trên trời |
| 692 @1,6 | Here's | #F6F7F7 | #7C7E7B | 3,8 | 9,4 | — | bóng | sans đậm trắng + chữ nối nhỏ |
| 692 @1,6 | key | #E58213 | — | — | 6,9 | — | bóng | cam, chữ khoá |
| 692 @1,6 | luck | #E96FED | — | — | 6,3 | — | — | hồng tím, chữ khoá |
| 774 @36,3 | Buyers | #C9CC61 | #6D6745 | 3,3 | 10,9 | — | quầng 30 px | sans hẹp tròn, **lấp gradient/ảnh** |
| 774 @6,3 | PRICE OF | #6F0309 | #C2BEC5 | 6,8 | 13,0 | #8B6764 | bóng tối 10 px | sans đặc hẹp đỏ thẫm, bóng đổ |
| 991 @7,0 | 220m² | #DBD8DB | #6D6C68 | 3,7 | 8,8 | — | quầng 30 px | chữ 3D đùn khối đứng trên đất, khung neon đỏ |

Đọc bảng: tương phản thấp (692 "key" 1,3) vẫn đọc được nhờ **bóng + cỡ to + nền mờ** → không chỉ nhìn số WCAG; ghi kèm cách xử lý đọc (K11).

**Giới hạn đo:** cột "font gần nhất" của `boc_chu.py` trên 14 vùng thật **không đáng tin** (lẫn font CJK, font trang trí) vì hộp chứa cả chữ bên cạnh, chữ có gradient/glow làm sai mặt nạ. Chỉ ổn khi chữ phẳng, nền đơn, hộp chặt (tự kiểm: Impact đứng đầu, IoU 0,96). Font trong bảng trên là **nhóm kiểu nhìn bằng mắt**, không phải tên font đã xác định.

## 3. Quy trình bóc chữ từ mẫu → làm lại → kiểm
1. **Chọn khung** chữ đứng yên (cuối nhịp vào), trích full-res: `ffmpeg -ss <t> -i video.mp4 -frames:v 1 khung.png`.
2. **Đo** từng dòng chữ: `python studio/scripts/boc_chu.py khung.png --vung x,y,w,h --chu "PRICE OF"` → màu chữ/nền, tương phản, cao %, độ đậm (`net_tren_cao` = nét/chiều cao chữ: 0,08 mảnh … 0,16 rất đậm), viền, quầng/bóng. Hộp chặt quanh 1 dòng, dư ~20 px nếu cần đo quầng.
3. **Định danh font:** (a) nhóm kiểu bằng mắt theo mục 1 dòng 2; (b) chạy `--chu` để lấy ứng viên font **có trên máy**; (c) cần tên chính xác → **WhatTheFont** (https://www.myfonts.com/pages/whatthefont/, Dũng cho dùng 04/12/2026) trong trình duyệt tích hợp, cách làm ở mục 3a. Chỉ gửi ảnh cắt vùng chữ của video mẫu, không gửi ảnh có thông tin riêng. Font mới cần mua/tải → xin phép.
4. **Đo chuyển động chữ:** trích 10–15 khung liên tiếp quanh lúc chữ vào (`-vf "select='between(t,a,b)',tile=..."`), đếm khung từ lúc mờ đến lúc nét, lệch giữa các từ; ghi đường cong theo `graph-easing.md`.
5. **Làm lại** 1 màn bằng code ở mục 4, cùng cỡ % và vị trí % so với khung.
6. **Kiểm:** đặt khung mẫu và khung dựng cạnh nhau; chạy `boc_chu.py` trên cả hai cùng vùng: màu lệch ≤ 25/255 mỗi kênh, cao % lệch ≤ 10 %, cùng loại quầng/bóng. Không đạt → chỉnh, đo lại. Bằng chứng ghi vào phiếu phân tích (L07/L08).

### 3a. Tra tên font bằng WhatTheFont (đã chạy 04/12/2026, 8 vùng chữ)
1. Cắt 1 dòng chữ: cao ≥ 50 px (tốt nhất 70–100), ≤ 5 MB, chữ Latin, ký tự không dính nhau. Đổi xám + nén nhỏ để tải nhanh (`studio/knowledge/mau-da-phan-tich/typo/cat_font/`).
2. Trang không cho đọc file từ máy qua `fetch` localhost → nạp ảnh bằng JS: base64 → `File` → `DataTransfer` → gán `#wtf__upload-img-input.files` → phát sự kiện `change`; chờ ~3 s, bấm nút "Identify font"; đọc kết quả từ đoạn văn bản sau "Back to Image".
3. Trang không tự thấy chữ (chữ có glow, quá ngắn) → bấm "Select Custom", kéo khung quanh dòng chữ rồi "Identify font".
4. Trang hiện dòng "Tip: Rotate your image…" = kết quả kém tin cậy.
5. Không chấp nhận cookie không cần thiết; không đăng nhập, không mua.

| Vùng (pin, khung) | 3 ứng viên đầu WhatTheFont | Độ tin | Nhận xét khi so mắt |
|---|---|---|---|
| 774 "PRICE OF" | Varial Two Bold, Chreed Light, Akkordeon Seven | trung bình | nhóm grotesk hẹp đậm; Schmalfette CP, PG Grotesque Condensed Bold cũng trong 8 đầu |
| 1023 "2 MILLION" | Brightons Black Oblique, Resolve Sans Black Condensed Italic, Entropia Black Italic | khá | đúng nhóm sans đen hẹp nghiêng |
| 442 "TESSA" | TC Wonderling Regular, Brickworks Extra, Math & Technical 15 | thấp | serif chữ hoa thưa; kết quả lẫn |
| 692 "Here's" | Vanelle Regular, Cottorway Pro Bold, Magnetum Bold | trung bình | sans tròn đậm |
| 774 "Buyers" | Headlines Unicase B/A Semi Bold (TypeThis!Studio) | khá | 4 ứng viên đầu cùng họ |
| 1086 "HOUR" | Micksenav Regular, Raiselle Condensed, Selvorith Light Semi Expanded | trung bình | serif hẹp kiểu tạp chí |
| 1100 "the" | Avenue Sans Black, Tonia Regular, Kofi | **kém** (trang cảnh báo) | chữ ngắn + glow 30 px → chọn tay vẫn yếu |
| 1023 caption | Chromatic Grotesque SemiBold, PT Root Demi Bold, Hando Bold | khá | grotesk bán đậm cho phụ đề |

- **Không ứng viên nào có trên máy** (đã tìm trong `C:\Windows\Fonts` và font người dùng). Muốn dùng đúng font → Dũng chọn mua/tải; nếu không, chọn font có sẵn cùng nhóm (mục 1 dòng 2) và ghi rõ là "thay thế".
- WhatTheFont cho **họ chữ gần đúng**, không chứng minh video mẫu dùng đúng font đó. Kiểm lại bằng `boc_chu.py` (độ đậm, độ hẹp) trước khi chốt.

## 4. Code đã chạy (Remotion 4.0.547, `toolkit/graph-thu/typo.jsx` = `remotion-typography-demo.jsx`)
Render: `cd toolkit && npx remotion render graph-thu/typo.jsx TypoThu out/typo-thu.mp4` (540×960, 8 cảnh × 54 khung). Khung kiểm: `images/typography-demo-frames.png`.

| Cảnh | Tái tạo | Điểm mấu chốt |
|---|---|---|
| Neon (1023) | `color:#32FAA4`, `textShadow: 0 0 6px a.9, 0 0 22px a.6, 0 0 44px a.35`, `skewX(-9deg)`, nền `brightness(.4)` + lưới 2 `linear-gradient` 1 px | Glow = 3 lớp cùng màu chữ, bán kính ×3–4 mỗi lớp |
| Phụ đề hộp (1023) | hộp `#F9F9F6` bo 12, chữ `#1B7DE8` Poppins Bold, từ hiện theo mốc | Hộp vào bằng spring, từ không fade, hiện ngay khi nói |
| Lấp ảnh (774) | `backgroundImage: gradient, url(khung)` + `WebkitBackgroundClip:'text'` + `drop-shadow` | Gradient bán trong suốt **chồng trên** ảnh để giữ màu chủ đạo; lộ bằng `clipPath: inset()` |
| Kim loại sau người (1100) | gradient 4 điểm `#F2E9B8 → #CBC198 → #8E8455 → #D8CFA2` + vệt sáng dịch `-60%→160%` trong 30 khung; ảnh người tách nền đặt trên | Kim loại = gradient có **vạch tối giữa** (chân trời phản chiếu) + vệt sáng; người phải đè lên chữ |
| Mờ → nét (1100) | `blur 14→0 px`, `scale 1.25→1`, glow trắng 18 px, 14 khung | Blur và scale cùng đường cong ease-out mạnh |
| Serif giãn (442) | Georgia hoa, `letterSpacing 0.10→0.28em` trong 30 khung, `marginRight` âm bằng tracking | Thiếu `marginRight` bù thì chữ lệch phải; khung 540 chỉ chứa ~68 px ở 0,28 em (đã gặp tràn ở 86 px) |
| Chữ khối 3D (991) | 14 `textShadow` `0 (i+1)px 0 hsl(40,3%,62-2.5i%)` + bóng đổ mềm; `rotateX(18deg) rotateY(-14deg)` trong `perspective:700`; khung neon `rotateX(68deg)` | Đùn khối CSS chỉ đúng khi máy quay đứng; mẫu 991 máy bay → cần track 3D (Blender MCP / three.js `TextGeometry`) |
| Chồng nhiều màu (692) | chữ khoá 60–64 px màu riêng, chữ nối 26 px trắng, spring lệch 4 khung; "2026" gradient `#4FE3F0→#2BB3A8` | Màu theo **vai chữ**, không theo thói quen; mỗi chữ khoá một màu đo từ mẫu |

Tách người cho "chữ sau người": máy chưa có model rembg → dùng `cv2.grabCut` trên hộp quanh người (đã chạy: phủ 17 % khung). GrabCut lẫn mặt đường sáng màu ở nửa dưới — chỉ dùng được khi chữ nằm ở vùng đầu/vai. Footage chuyển động cần mask mỗi khung (AE Roto Brush, CapCut Remove BG) — **chưa kiểm** trên máy này.

## 5. Công cụ (có trên máy, 04/12/2026)
| Công cụ | Dùng cho | Trạng thái |
|---|---|---|
| `studio/scripts/boc_chu.py` | đo màu, tương phản, cỡ, viền, quầng; ứng viên font | tự kiểm `--tu-kiem` ok |
| Remotion 4.0.547 | dựng mọi cảnh ở mục 4 | đã render |
| GSAP 3.15.1 + `SplitText.js` | tách ký tự/từ/dòng cho HTML | có, chưa dựng thử |
| three.js `TextGeometry` / Blender MCP | chữ 3D thật, bám camera | có, chưa dựng thử; three.js cần font JSON (máy chưa có) |
| PIL + fontTools | vẽ thử font, kiểm font có đủ dấu tiếng Việt (K09) | dùng trong `boc_chu.py` |
| FFmpeg `drawtext` | chữ phẳng đơn giản, nhãn kỹ thuật | không đủ cho gradient/kim loại/glow nhiều lớp |
| Font trên máy | ~263 font người dùng + font hệ thống (Montserrat, FZ Poppins, Playfair, UTM Impact, SVN-*, bahnschrift, georgia) | serif kiểu Trajan, Bebas/Anton, Didone **không có** → hỏi Dũng nếu mẫu cần |
| WhatTheFont (web, trình duyệt tích hợp) | tra tên/họ font từ ảnh cắt 1 dòng chữ | đã dùng 8 vùng (mục 3a) |
| Chưa có | OCR (tesseract/easyocr), rembg model, ImageMagick | cần Dũng cho phép tải nếu muốn |

## 6. Kiểm trước khi giao
- Mỗi loại chữ trong video có dòng đủ 11 thành phần (mục 1) và nguồn số đo.
- So cạnh khung mẫu bằng `boc_chu.py` (mục 3 bước 6); chữ tiếng Việt kiểm đủ dấu bằng fontTools (K09).
- Chữ không hiện sớm hơn lời (K10); vùng sáng ≥150/255 có xử lý đọc (K11); không dùng mẫu card AI bị cấm (OWNER-VIDEO-STYLE-20261201).
