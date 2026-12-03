# Video mẫu Pinterest đã tải để phân tích (TC-20261203-05)

Dũng cho tải 03/12/2026: "Cho tải video mẫu Pinterest để phân tích". Bản sao CHỈ để phân tích, không đưa vào video giao.
Mẫu không mặc định là chuẩn cho job (policy OWNER-REUSE-20261203): job dùng mẫu nào thì Dũng chọn.
Mỗi thư mục: `video.mp4`, `video.info.json` (yt-dlp), `graph/` (do_graph_chuyen_dong.py). Ghi chép cũ: `shared-skills/hoang-dung-bds-video-doc/references/nguon-pinterest-*.md`.

| Pin | Ghi chép cũ | Dài | Số shot (gộp transition, theo phiếu L02) | Shot trung vị | Phiếu 10 lớp |
|---|---|---|---|---|---|
| 1147010598889097231 | mẫu chọn 122.1C (= V8 534521049549183087, cùng sha256) | 50 s | 52 | 0,79 s | `1147010598889097231/PHAN_TICH.md` PASS |
| 1023161609102564837 | V2 Woodhouse Realty | 67 s | 12 | 4,88 s | PASS (04/12) |
| 1100004277771101481 | V4 Luxury reels, kinetic từng từ | 33 s | 12 | 1,89 s | PASS (04/12) |
| 1123859282030067356 | V3 Main Realty | 36 s | 17 | 1,43 s | PASS (04/12) |
| 442337994671654973 | V7 Tessabella | 43 s | 13 | 2,75 s | PASS (04/12) |
| 774267360982731721 | V1 "SOLD…" | 59 s | 24 | 1,02 s | PASS (04/12) |
| 838302918178846408 | V6 Cinematic + agent | 65 s | 42 | 1,57 s | PASS (04/12) |
| 991073461776302617 | V5 đất nền, drone | 36 s | 1 | 36,45 s (1 shot liền) | PASS (04/12) |
| 1086986060090383822 | đa thể loại: kinetic typography | 25 s | 10 | 0,64 s | PASS (04/12) |
| 127578601938602641 | đa thể loại: 3D skincare | 16 s | 12 | 1,17 s | PASS (04/12) |
| 328199891617710040 | đa thể loại: 2D vector explainer | 21 s | 4 | 4,03 s | PASS (04/12) |
| 692358142757876554 | đa thể loại: talking-head match cut | 30 s | 14 | 1,68 s | PASS (04/12) |

Số shot lấy từ dòng L02 của từng phiếu (đã gộp các khung chuyển cảnh thành 1 sự kiện, 04/12/2026). ⚠ Script đo chuyển động cả khung; với video toàn chữ/đồ hoạ trên nền phẳng (pin 1086…) số cắt có thể bị đếm thừa vì chữ đổi làm đổi histogram. Mọi số cắt nên soát bằng khung trích trước khi dùng (pin 1147…: 6/7 điểm soát là cắt thật, 5,96 s là cắt thừa).
