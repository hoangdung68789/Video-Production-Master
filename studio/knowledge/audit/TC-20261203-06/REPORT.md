# TC-20261203-06 — Skill kỹ thuật dựng theo vai — READY_FOR_OWNER_REVIEW

Yêu cầu: tìm hiểu graph và các vai khác thành kỹ thuật dựng có cách làm; phân tích mẫu theo ngăn xếp lớp, cốt lõi, công thức; tạo skill cho AI và sub-agent. Bổ sung giữa chừng (03/12/2026): thêm animation, tự rà các kỹ thuật còn thiếu; tên file .md bằng tiếng Anh, nội dung tiếng Việt. Bổ sung 03/12 tối: **Typography** — cấu trúc, toàn bộ thành phần và công cụ để tạo chữ giống ảnh/video mẫu (Dũng: màu/hiệu ứng chữ hay bị hiểu thành màu cơ bản). Làm 11 mẫu còn lại.

## Đã làm
| Việc | File | Bằng chứng |
|---|---|---|
| Skill mới (router + quy trình dựng giống mẫu 6 bước) | `.claude/skills/ky-thuat-dung/SKILL.md` | — |
| 13 file kỹ thuật theo vai (mục đích → thông số → lệnh → đo kiểm → nguồn) | `references/graph-easing, cutting-rhythm, transitions, text-captions, motion-icons, animation, effects-vfx, color, audio, speech-editing, footage-restoration, export-qc, layer-sync .md` | — |
| Thư viện đường cong + speed ramp | `studio/scripts/graph_ease.py` | `test_graph_ease.py`: 6 test (toán + dựng → đo khớp nhãn) |
| Lệnh FFmpeg trong các file | — | 15/15 chạy được: `smoke_ffmpeg.txt`; phát hiện + sửa lỗi xuất không gắn nhãn BT.709 |
| Code Remotion (graph; chữ từng ký tự; icon spring; stagger; cung; whip nhòe) | `references/remotion-graph-demo.jsx`, `remotion-techniques-demo.jsx` | `toolkit/out/graph-thu.mp4` (đo khớp Python, zoom TB 21,06 %/s), `toolkit/out/ky-thuat-thu.mp4`, `references/images/remotion-techniques-frames.png` |
| Phiếu phân tích mẫu: + Ngăn xếp lớp, Cốt lõi, Công thức dựng lại | `studio/knowledge/mau/PHAN_TICH_MAU.md`, `kiem_phan_tich_mau.py` | `test_phan_tich_mau.py` 11/11 |
| Phân tích lại pin 1147… theo kiểu công thức: 12 lớp, 5 điều cốt lõi, 10 bước | `studio/knowledge/mau-da-phan-tich/1147010598889097231/PHAN_TICH.md` | máy kiểm PASS |
| Hook giao sub-agent trỏ file kỹ thuật theo mã vai | `studio/scripts/hook_luat.py` (KY_THUAT) | chạy thử R09+R19 → 4 file đúng |
| Bản đồ Typography 11 thành phần (nhận ra → đo → làm → AE/CapCut/PS → kiểm), số đo 14 dòng chữ thật, quy trình bóc chữ 6 bước | `references/typography.md` | — |
| Công cụ bóc chữ (màu, tương phản, cỡ, đậm, viền, quầng; ứng viên font) | `studio/scripts/boc_chu.py` | `--tu-kiem` ok; đo 14 vùng → `mau-da-phan-tich/typo/boc_chu_10_khung.json` |
| Demo dựng lại 8 kỹ thuật chữ từ mẫu (neon, hộp phụ đề, lấp ảnh, kim loại sau người, mờ→nét, serif giãn, khối 3D, chồng nhiều màu) | `references/remotion-typography-demo.jsx` (= `toolkit/graph-thu/typo.jsx`) | `toolkit/out/typo-thu.mp4`, `references/images/typography-demo-frames.png` (soát khung; sửa tràn chữ TESSA) |
| 11 phiếu mẫu còn lại + sửa 1147 (onset → beat librosa, có đối chứng ngẫu nhiên) | `studio/knowledge/mau-da-phan-tich/*/PHAN_TICH.md`, `README.md` | máy kiểm 12/12 PASS |
| Đo màu/âm/nhịp cắt có đối chứng ngẫu nhiên | `studio/scripts/do_mau_am.py` | tự kiểm `gop` ok; chạy 12 mẫu |
| Sửa câu onset → beat | `references/cutting-rhythm.md`, `layer-sync.md` | — |
| Router + thẻ luật | `.claude/skills/video-studio/SKILL.md` (5.900 ký tự), `studio/THE_LUAT.md` | — |

## Kiểm
Lần 2 (04/12): verify canonical PASS (5/0/0) · smoke chạy hết (listen_review N/A như trước) · test_notebook 23/23 · scripts 34/34 · boc_chu, do_mau_am, kiem_vai_tro tự kiểm ok · 12/12 phiếu PASS. Lần 1: bootstrap PASS (2/0/1 warn) · scripts 17/17 · kiem_vai_tro tự kiểm ok · don_ban_cu tự kiểm ok.

## Chưa kiểm / giới hạn
- Hiệu ứng kính (feDisplacementMap), rembg cho mái nhà, parallax 2.5D, morph SVG, hệ số nhòe 0,35 trên footage thật — ghi "chưa kiểm" trong file.
- Lệnh chạy được ≠ đẹp trên footage thật: thông số phải chỉnh theo mẫu Dũng chọn, đo lại.
- Pin 1147…: lớp icon (5) và SFX (A3) chưa xác nhận bằng khung/tai.
- Dò font của `boc_chu.py` trên khung thật chưa tin được (lẫn font CJK/trang trí); phiếu ghi nhóm kiểu nhìn bằng mắt, không ghi tên font. Tra tên font online (WhatTheFont…) phải hỏi Dũng vì gửi ảnh ra ngoài.
- Chữ khối 3D bằng CSS chỉ đúng khi máy đứng; mẫu 991 cần track 3D (chưa kiểm). Tách người bằng GrabCut chỉ dùng được vùng đầu/vai; chưa có model rembg.
- Nhiều bài học "MỚI (đề xuất)" trong các phiếu chưa thành mã K — chờ Dũng duyệt.
- Tên file hệ thống có sẵn (THE_LUAT.md, PHAN_TICH_MAU.md, HUONG_DAN_HE_THONG.md…) giữ nguyên vì hook/lệnh trỏ tới.
- Không sửa `studio/os/**`, studio.db, footage, sản phẩm đã giao; chưa commit.
