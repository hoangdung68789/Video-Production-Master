# Nguồn quan sát — Pinterest 28/11/2026 (REFERENCE_ONLY)

**Cách lấy dữ liệu:**
- Dũng tự đăng nhập Pinterest trong trình duyệt. AI không vượt đăng nhập.
- Mỗi video được tua bằng `currentTime` và vẽ thành bảng khung (contact sheet), cách 1–2,5 s một khung. Ảnh chụp bảng khung nằm trong log phiên Claude.
- Không nghe tiếng, không tải video về.

**Giới hạn:**
- Shot ngắn hơn bước lấy mẫu sẽ bị lọt.
- Vị trí % được ước lượng bằng mắt trên ô ~90 px, sai số khoảng ±5% chiều cao.
- Mẫu gồm 8 video, đều là nội dung quốc tế. Tìm bằng tiếng Việt không ra pin tiếng Việt nào.

| # | Pin | Dài | Kiểu | Quan sát chính |
|---|---|---|---|---|
| V1 | [774267360982731721](https://www.pinterest.com/pin/774267360982731721/) "SOLD…" | 58,8 s | Người dẫn đi-và-nói + chữ từ khoá | 0–9 s: hook chữ hiện từng từ, chữ hoa đậm, 2 màu (trắng + đỏ), ở 20–45% chiều cao, người đứng trước chữ. Sau đó cứ 3–5 s lại có 1 cụm từ khoá to đặt cạnh người (trái/phải thân), không đè mặt. 10,8–16,8 s: B-roll nội thất có lời đọc đè (voice-over). Kết: 3 câu CTA nhỏ, chữ thường, ở ~62–70% chiều cao, người đi về phía camera; có cảnh drone. Đổi cảnh khoảng mỗi 1,5–3 s. |
| V2 | [1023161609102564837](https://www.pinterest.com/pin/1023161609102564837/) Woodhouse Realty | 67,2 s | Người dẫn ngồi + MG số liệu | Phụ đề hộp trắng chữ xanh, cố định ở ~63–66% chiều cao, theo cụm, có ở mọi khung có lời. Số và từ khoá to màu neon (xanh chanh/cyan) đặt ngang ngực, 50–65% chiều cao. Mỗi 3–7 s cắt sang cảnh MG toàn màn hình (lưới, icon, số tiền) hoặc B-roll/stock. Logo kết ~5 s. |
| V3 | [1123859282030067356](https://www.pinterest.com/pin/1123859282030067356/) Main Realty "Location…" | 36,5 s | Người dẫn + dựng nhanh tiện ích/vị trí | Không có chữ đè. Khối người dẫn dài 4–8 s, có đẩy cận dần (push-in) trong một cú máy. B-roll tiện ích và vị trí (sân bay, skyline, golf, bến du thuyền) mỗi shot ~1 s. Logo kết ~3,2 s. |
| V4 | [1100004277771101481](https://www.pinterest.com/pin/1100004277771101481/) Luxury reels (mẫu biên tập) | 32,9 s | Đi-và-nói + kinetic từng từ | Từ to 1–2 chữ ở 20–35% chiều cao, cạnh đầu, có chữ nằm sau người. Có hình vẽ tay (ngoặc, mũi tên) và UI giả (tin nhắn, cuộc gọi). Có 1 chuyển cảnh bằng blur toàn khung. Cắt cận (punch-in) giữa câu. Kết bằng thẻ hồ sơ người dẫn ~3 s. |
| V5 | [991073461776302617](https://www.pinterest.com/pin/991073461776302617/) "apresentar seu terreno" | 36,5 s | Đất nền, drone, không người dẫn | Drone bay vòng quanh lô đất. Viền lô màu đỏ bám mặt đất (planar track) từ 1,8 đến 10,8 s. Chữ diện tích "220 m²" dựng khối 3D đặt trên lô (4,8–7,8 s). Có nhà wireframe phát sáng, nhà "mọc lên" (dựng 3D/AI) và cảnh ngày chuyển đêm. |
| V6 | [838302918178846408](https://www.pinterest.com/pin/838302918178846408/) Cinematic + agent | 64,6 s | Tour điện ảnh | Mở bằng cảnh ngoại thất. Người dẫn giới thiệu ~6 s. Sau đó toàn B-roll gimbal, ~2,5 s mỗi shot. Không có chữ. |
| V7 | [442337994671654973](https://www.pinterest.com/pin/442337994671654973/) Tessabella | 43,4 s | 2 người dẫn xen kẽ | Hook là tiêu đề serif ở góc trên-trái trên cảnh rộng (0–1,5 s). Phụ đề nhỏ chữ hoa ở 47–55% chiều cao, 2–3 từ. Cắt xen 2 người mỗi 1,5–4,5 s, đổi cỡ cảnh rộng/cận. Có 1 chuyển cảnh whip-blur bằng cảnh drone. Mô tả pin nêu 5 ý: hook trong 3 s đầu; audio xu hướng hoặc voice-over; luôn có chuyển động (pan, zoom, đi bộ); chữ nêu điểm nổi bật đúng lúc hình đang chiếu; kết bằng CTA rõ. |
| V8 | [534521049549183087](https://www.pinterest.com/pin/534521049549183087/) "IN ONE" | 49,5 s | Hook người dẫn + tour B-roll | 0–4 s: người dẫn ngoài nhà, chữ trắng đậm ở 25–40% chiều cao. Sau đó B-roll đổi mỗi ≤2 s. Thông số to ("3 BATH", "UNDER $500K") đặt giữa-trên. Có câu giữ chân giữa video. Kết ~5 s: logo trên-giữa, CTA nhỏ ở ~62%, người dẫn đứng trên cỏ. |

**Ảnh bìa bổ sung** (chỉ 1 khung mỗi pin):
- 10 pin cho truy vấn "real estate reels text overlay layout": chữ ở nửa trên 9/10, căn giữa 7/10.
- 11 pin phụ đề: cụm 2–6 từ, nhấn 1–2 từ bằng màu hoặc cỡ chữ.
- 7 pin bản đồ: đa phần quảng cáo dịch vụ. Có pin dùng ảnh vệ tinh mang watermark, không dùng làm nguồn tile.

**Không có kết quả:**
- "land for sale drone video reels".
- "video bất động sản review nhà": chỉ ra pin quốc tế.

## Vùng an toàn (nguồn chính thức, không phải Pinterest)
- **Meta** — [Ads Guide, Instagram Reels, ảnh 9:16](https://www.facebook.com/business/ads-guide/update/image/instagram-reels), đọc 28/11/2026: tránh đặt chữ, logo và nội dung chính trong khoảng 14% trên cùng, 35% dưới cùng và 6% mỗi bên. Khung 1440×2560.
  - Trang help [980593475366490](https://www.facebook.com/business/help/980593475366490/) không tải được phần thân.
- **TikTok** — [In-Feed Ads](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1): vùng an toàn thay đổi theo khung hình, độ dài caption và định dạng kèm theo. Số đo chỉ có trong file .zip, chưa tải (cần Dũng cho phép).
