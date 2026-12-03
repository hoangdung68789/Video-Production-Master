---
name: hoang-dung-bds-video-doc
description: Cách dựng và bố trí video bất động sản dọc 9:16 (Reels, TikTok, Shorts) có người dẫn, B-roll nhà/đất, drone, chữ hook, phụ đề, bản đồ và CTA. Dùng khi lập kịch bản, chia khối, chọn vị trí chữ, nhịp cắt, chuyển cảnh hoặc soát bố cục cho video BĐS dọc của Dũng. Rút từ 8 video mẫu đã tua từng khung trên Pinterest (28/11/2026) và vùng an toàn chính thức của Meta. Dùng chung cho Claude, Codex, Antigravity.
---

# Video BĐS dọc — dựng và bố trí

Skill này chỉ hướng dẫn dựng và bố trí, không gắn với một công cụ cụ thể. Mỗi job còn luật riêng: kịch bản đã duyệt, từ cấm, màu cấm. Tài nguyên Dũng đưa vào job coi như đã có quyền — không hỏi lại. Luật job luôn đứng trên skill này.

**Hồ sơ kiến thức:** `HO_SO_KIEN_THUC.md` liệt kê mọi bài học (mã K), vai thực thi và mã kiểm máy. Đọc phần của vai mình trước khi làm. Áp dụng cả cho sub-agent.

**Quyết định OWNER toàn video, 01/12/2026:** đọc `studio/knowledge/policies/owner-video-style-20261201.json` từ gốc workspace. Cấm tái dùng mẫu card AI đã bị bác (hộp tối bo góc lớn lặp lại + nhãn phụ + vạch dọc + chữ nghiêng) và thay tri thức Studio OS bằng template tự đặt. Dùng `studio/scripts/studio_os_guard.py` để nạp, đối chiếu 28 vai và kiểm bàn giao/bằng chứng trước đường render được tích hợp. Mỗi bố cục phải có nguồn đã học và mẫu thật; không coi đủ tên vai hay máy kiểm PASS là đã đạt thẩm mỹ.

**Căn cứ:** 8 video mẫu, chi tiết và giới hạn đo ở `references/nguon-pinterest-2026-11-28.md`.
- Mọi con số ở đây là quan sát trên mẫu đó, không phải chuẩn ngành.
- Câu nào ghi "(Vn)" là quan sát trên video thứ n trong bảng nguồn.

## 1. Chọn khung xương trước

| Khung | Khi nào dùng | Cấu trúc đã thấy |
|---|---|---|
| **A. Đi-và-nói + chữ từ khoá** | Có người dẫn quay tại nhà/đất | Người dẫn xuyên suốt. B-roll có lời đè xen giữa. Mỗi 3–5 s hiện 1 cụm từ khoá to (V1, V4). |
| **B. Người dẫn + đồ hoạ số liệu** | Nhiều con số: giá, diện tích, % trả trước | Có phụ đề cố định. Mỗi 3–7 s cắt sang thẻ MG toàn màn hình hoặc số to đặt ngang ngực (V2). |
| **C. Hook người dẫn + tour B-roll** | Footage cảnh đẹp nhiều, người dẫn ít | Người dẫn 4–8 s ở đầu, ở giữa và ở cuối. B-roll dựng nhanh ~1–2,5 s mỗi shot (V3, V6, V8). |
| **D. Đất nền drone** | Lô đất trống, không có nhà để tour | Drone bay vòng. Viền lô bám mặt đất, nhãn diện tích đặt trên lô, có thể có hình dung công trình (V5). |

Các khung trộn được với nhau, ví dụ C mở đầu rồi chèn đoạn D ở giữa. Chọn khung theo footage thật đang có, không theo sở thích.

## 2. Nhịp theo thời gian

- **0–3 s (hook):** phải có chữ to hoặc người dẫn nói câu mở. Thấy ở 7/8 video; ngoại lệ là V3. Mẫu V7 cũng nêu "hook trong 3 s đầu".
- **Khối người dẫn:** 4–8 s. Trong khối dài, đẩy cận dần (push-in) hoặc cắt cận ngay giữa câu (V3, V4, V7). Không để một khung tĩnh quá ~5 s.
- **B-roll:** dựng nhanh ~1 s mỗi shot cho tiện ích và vị trí (V3); dựng thường 2–2,5 s mỗi shot cho tour (V6, V8).
- **Chữ đè:** đổi nội dung mỗi 1,5–5 s. Chữ chỉ xuất hiện ở ý chính, không phủ mọi khung (V1).
- **Giữa video:** có 1 câu giữ chân, ví dụ "vẫn chưa đủ hấp dẫn?" (V8).
- **Kết (CTA):** 3–5 s. Gồm logo hoặc thẻ người dẫn, kèm 1 câu kêu gọi hành động nhỏ (V1, V2, V3, V4, V8).
- **Độ dài mẫu:** 33–67 s.

## 3. Bố trí trong khung 9:16

Mốc tính theo % chiều cao từ mép trên. Vùng an toàn của Meta (Instagram Reels) là chừa 14% trên, 35% dưới và 6% mỗi bên, nên **mọi chữ và logo nằm trong dải 14%–65% chiều cao và 6%–94% chiều ngang**.
- Với TikTok, chờ file vùng an toàn chính thức.
- Khi đã có file đó, lấy vùng hẹp hơn trong hai nền tảng.

| Lớp | Vị trí đã thấy | Quy tắc |
|---|---|---|
| Chữ hook | 20–45%, căn giữa (9/10 ảnh bìa ở nửa trên) | 1–4 từ mỗi lần, ghép font theo mục 3a (nhãn nhỏ + chữ chính to, có thể thêm 1 từ viết tay). Có thể đặt sau người (người che 1 phần chữ, V1, V4). Không che mặt. |
| Từ khoá / số to | Cạnh thân người, 35–65% | Đặt vào khoảng trống bên trái hoặc phải người dẫn. Số tiền và diện tích làm to nhất. |
| Phụ đề lời nói | 47–66% | Cụm 2–6 từ, cỡ nhỏ hơn hook nhiều, theo đúng mốc giờ của lời. Nhấn 1–2 từ bằng màu hoặc cỡ. **Không vượt dòng 65%.** |
| Logo / thương hiệu | Trên-giữa ở cảnh kết (V8), hoặc thẻ kết toàn màn hình (V2, V3) | Chỉ ở cảnh kết hoặc rất nhỏ. |
| CTA | ~62% ở cảnh kết | Chữ thường, nhỏ, 1 ý mỗi câu (V1, V8). |
| Viền lô / nhãn đất | Bám mặt đất | Viền liền màu nổi, nhãn diện tích đặt ngay trên lô và bám theo chuyển động camera (V5). |

**Chữ:**
- **Màu chữ theo vai, không khoá cứng "1 trắng + 1 nhấn"** (Dũng chốt 28/11). Tối đa 3 tông chữ, cộng 1 màu mực dùng cho chữ nằm trên nền màu.
  - Giọng chính: màu ngà ấm thay trắng tinh.
  - Nhãn phụ: cùng tông ngà, mờ ~78%, để lùi một bậc.
  - Tông thứ hai: **đo từ footage** (màu trung vị vùng sáng, bão hoà của đèn và vật liệu), nâng sáng cho đọc được. Gán cho cảm xúc khớp với nó, ví dụ ấm → tiền và sang.
  - Màu nhấn của job: số liệu, hành động, CTA.
- Màu nhấn chọn theo luật của job và phải được Dũng duyệt.
- Kiểm tương phản trên khung thật. Chữ mảnh hoặc script màu sáng đặt trên tường trắng cần lớp tối mềm.
- Tiếng Việt phải hiển thị đủ dấu. Thử glyph và dấu trước khi render.

## 3a. Typography có vai trò (Dũng chốt 28/11; học từ Pinterest, nguồn ở `references/nguon-pinterest-typography-2026-11-28.md`)

Dũng chê kiểu cũ (1 font sans đậm cho mọi chữ, viền đen) là "thô và cứng". Ưu tiên sáng tạo và hài hoà tự nhiên, không làm rập khuôn.
- **Mỗi font giữ một vai.** Không dùng 1 font cố định cho mọi chữ, và không dùng quá 4 họ font trong một video.

| Vai | Kiểu font | Font đã kiểm (kho `Tài nguyên edit/Fonts`, đủ dấu) | Dùng cho |
|---|---|---|---|
| Số & cú đập | Sans condensed đậm | Anton; SVN-Bebas Neue Bold | Giá, diện tích, số tầng, con dấu pháp lý, nút CTA |
| Giọng kể sang | Serif tương phản cao, chữ thường | SVN-Ivy Mode (Regular, SemiBold); SVN-Didot Bold | Chữ cảm nhận: "Sang trọng", "Đầy đủ" |
| Lời thì thầm | Serif nghiêng | SVN-Ivy Mode Italic; Playfair Display Italic | Câu giữ chân, lời mời bình luận |
| Cảm xúc | Script viết tay | HLT PF Champion Script Pro; SVN-Chopin Script | **Tối đa 1 từ mỗi màn**, đè lên chân chữ chính, tự viết ra (quét mặt nạ) |
| Nhãn | Sans mảnh, chữ hoa nhỏ, giãn rộng, có gạch mảnh hai bên | FZ Poppins Light | Định vị thông tin: "CHỈ HƠN", "NỘI THẤT" |
| Phụ đề | Sans sạch | FZ Poppins SemiBold | Lời nói; 1 cụm khoá nằm trong hộp màu nhấn |

**Ghép font (cặp thường thấy trên Pinterest):**
- Chữ chính to đi với nhãn nhỏ. Thứ bậc tạo bằng tương phản cỡ chữ mạnh.
- Serif hoặc sans đi với 1 từ script đè lên. Từ script chính là cảm xúc của câu.

**Bố cục:**
- Một chuỗi liệt kê dùng chung một hệ: lệch trái, có vạch dọc màu nhấn. Người xem nhận ra đó là "cùng một danh sách".
- Khoảnh khắc cảm xúc thì đặt giữa và chừa nhiều khoảng thở.

**Đọc được trên nền sáng:**
- Dùng bóng mềm cộng một lớp tối mềm sau vùng chữ, không dùng viền đen.
- Chữ mảnh hoặc script đặt trên tường trắng phải có lớp tối.

**Trang trí, mỗi màn tối đa 1 thứ:** gạch mảnh hai bên nhãn, vạch dọc, khung viền con dấu, hộp màu sau từ khoá, nút viên thuốc cho CTA.

**Cách học thêm:**
- Mẫu Pinterest phần lớn là tiếng Anh. Thử mọi font với chữ tiếng Việt có dấu thật trước khi chọn.
- Kiểm dấu bằng cmap: đủ 134 ký tự dấu.

## 3b. Âm thanh là lớp cảm xúc bắt buộc (Dũng chốt 28/11)

- Video phải có nhạc nền và SFX. Mỗi tiếng phải có lý do cảm xúc, và gắn với một vai khác: cú cắt, chữ hoặc chuyển động.
- **Riser và SFX hồi hộp chỉ dùng ở mở đầu video**, để dồn sự chờ đợi tới điều sắp lộ ra (ví dụ con số giá). Không dùng ở giữa video: Dũng đã chê riser ở giây 16–17.
- Các cặp đã dùng:

  | Khoảnh khắc | Âm thanh | Gắn với |
  |---|---|---|
  | Lộ giá | Tiếng két tiền | Đúng chữ số giá |
  | Liệt kê | Tick rất nhẹ | Đếm từng món |
  | Vỡ oà | Whoosh | Đúng khung cắt |
  | Vệt sáng lướt chữ | Tiếng lấp lánh | Đúng lúc vệt sáng chạy |
  | Pháp lý | Tiếng "phập" trầm | Đúng lúc con dấu chạm |
  | CTA | Chuông tin nhắn | Lúc CTA hiện |

- Câu giữ chân giữa video ("chưa hết đâu") không có riser và không hạ nhạc. Để cú cắt tiếp theo làm việc.
- Đặt **đỉnh** của file SFX trùng mốc hình (đo đỉnh trong file), không đặt theo đầu file.
- Nhạc chỉ nhường lời (ducking).
- Claude không nghe được âm thanh: mức là đề xuất, Dũng nghe duyệt.

## 3c. Lời, phụ đề, độ đọc (Dũng chốt 28/11, lần 4)
- **Cắt lời:** bỏ khoảng lặng, chỗ vấp, chỗ lặp (lặp ≥3 lần trong một cảnh là lỗi), từ nối thừa ở đầu video ("Và…"), tiếng ngân cuối câu. Mép cắt đặt ở đáy năng lượng (RMS 10 ms ≤ −30 dB); mép buộc nằm giữa tiếng thì fade 40–60 ms và báo Dũng nghe.
- **Chữ không hiện sớm hơn lời:** mỗi chữ/nhãn con vào đúng khởi âm từ được đo (ASR start + 0,12 s hoặc khởi âm đo).
- **Phụ đề cũng là typography:** mỗi dòng có tối đa 1 cụm nhấn, kiểu theo vai (hộp màu nảy / viết tay / serif đậm / nút hành động); cụm nhấn đổi kiểu đúng lúc nói; SFX chỉ ở ý chưa có chữ lớn (tin vui → lấp lánh, hành động → pop). Nền mềm tối mờ sau dòng.
- **Nhãn nhỏ trên nền sáng:** không dùng nét Light/độ mờ; dùng Medium màu đặc trên viên kính tối mờ, cộng lớp tối thích ứng theo độ sáng đo mỗi khung.
- **Câu chữ trên màn hình mà không có trong lời** (vd. "Chưa hết đâu…"): chỉ là chữ gõ, không SFX hồi hộp.
- Soát cuối: so toàn bộ lời gốc với bản dựng xem có thiếu ý.

## 3d. Phụ đề, màu, motion, icon phối hợp thành một ý (Pinterest đợt 2, 28/11)

Nguồn: `references/nguon-pinterest-caption-mau-motion-2026-11-28.md`. Mã bài học K ở `HO_SO_KIEN_THUC.md`.

**Phụ đề là lớp thiết kế, không chỉ là hộp màu (K13; C1, C2)**
- Mỗi màn có 1 từ to mang cảm xúc, kèm 1–3 từ nối nhỏ đặt trên hoặc dưới. Đổi màn theo lời, mỗi 0,5–1,5 s. Không làm mọi từ to bằng nhau.
- Mỗi màn chữ đổi bố cục một chút: từ nhỏ khi ở trên, khi ở dưới, khi chen giữa. Không lặp một khuôn.
- Từ to hiện bằng blur-in kèm phóng nhẹ. Từ nối hiện nhanh, không có hiệu ứng riêng.

**Màu: một sợi màu lấy từ cảnh, chạy qua mọi vai (K16, K17; C3, C4, C6)**
1. Đo màu của nguồn sáng hoặc vật liệu nổi bật trong cảnh (đèn sợi đốt, gạch, gỗ, nắng chiều), ghi ra số.
2. Lấy chính màu đó, nâng sáng cho dễ đọc, rồi dùng cho các lớp sau:
   - từ khoá
   - icon
   - nút hoặc công tắc
   - chữ làm màn chuyển
3. Khi cảnh đổi cảm xúc thì đổi sang sợi màu của cảnh mới.
4. Bảng màu BĐS cao cấp: mảng lớn trầm hoặc trung tính (đen, navy, xanh rừng, be, ngà). Kim loại ấm (champagne, vàng đồng) chỉ ở diện nhỏ. Không để nhiều màu bão hoà cùng lúc.

**Icon động (K19, K22; C2, C4, C5)**
- Icon minh hoạ đúng từ đang nói: "gọi" là ống nghe, "vị trí" là ghim bản đồ, "pháp lý" là con dấu.
- Icon dùng nét mảnh, cùng màu và độ dày nét với hệ chữ. Đặt quanh người, không che mặt.
- Icon chuyển động nhỏ lặp lại (lắc, nhún) trong suốt lúc lời còn nói, khoảng 2 s, rồi tắt cùng câu.
- Danh sách lợi ích có thể làm thành giao diện: công tắc có icon trong núm, con trỏ bấm từng cái, mỗi lợi ích 1 nhịp. Màu khi bật lấy từ công trình.
- Bản đồ dùng 3 kiểu:
  - ghim cắm xuống
  - đường chấm từ A đến B
  - nhãn nhỏ màu nhấn trên nền bản đồ trầm

**Motion phải có câu chuyện, không làm hiệu ứng cho có (K20; C3)**
- Chuyển trạng thái hình phải kể ý của lời. Ví dụ B-roll đen trắng → nét phác thảo → màu thật, nghĩa là "từ bản vẽ thành nhà thật".
- Có thể dùng chữ thương hiệu hoặc từ khoá lặp chồng nhiều dòng làm màn chuyển, thay cho preset. Tối đa 1 lần mỗi video (mục 4).

**Đọc được trên nền sáng, không dùng viền đen (K11; C7)**
1. Đặt chữ vào mảng tối có sẵn trong khung: tường tối, tán cây, kính.
2. Phần chữ nằm trên nền sáng thì dùng nét đậm và to. Chữ mảnh (nhãn, script) chỉ đặt trên vùng tối.
3. Không có mảng tối thì dùng tấm nền đặc hoặc dải màu trầm, lấy màu từ bảng màu của cảnh.
4. Chỉ dùng glow cùng màu chữ khi nền tối.

**Phối hợp vai ở một khoảnh khắc nhấn (K21).** Phần SFX là suy luận, chưa nghe mẫu.

| Vai | Làm gì cùng lúc |
|---|---|
| Lời | Nói từ khoá |
| Chữ | Từ to, hiện bằng blur-in |
| Màu | Sợi màu của cảnh |
| Icon | Minh hoạ từ, lắc nhẹ |
| SFX | 1 tiếng gắn với icon hoặc chữ (mục 3b) |
| Cắt | Cắt sang B-roll đúng ý ngay sau đó |

Ít nhất 2 vai trong số chữ to, icon và SFX. Khoảnh khắc thường chỉ có phụ đề sạch.

## 3e. Quay phim, chương phòng, xuất (đợt 3, 29/11; nguồn `references/nguon-dot3-quay-chuyen-canh-xuat-2026-11-29.md`)

- **K30, chọn footage nội thất:** ưu tiên đoạn có tường và khung cửa thẳng đứng, máy ngang ngực, đi chậm. Đoạn nghiêng thì xoay hoặc cắt sửa; không sửa được thì bỏ.
- **K31, danh sách cảnh:**
  - Người dẫn đi về phía máy.
  - Có ít nhất 1 cảnh cho thấy vị trí: drone nhìn xuống, hoặc icon bản đồ theo K19 nếu không có drone.
  - Kết bằng người dẫn và lời mời liên hệ.
- **K33, tour nhiều phòng:**
  - Mỗi phòng một chương 2–4 s.
  - Nhãn phòng dùng cùng font, cùng vị trí, theo K11 về độ đọc.
  - Tông màu đồng bộ toàn bài.
  - Kết bằng thẻ thương hiệu.
- **K34, xuất master:**
  - Định dạng MP4, H.264 High, yuv420p, BT.709, 1080p khoảng 8 Mbps ở 24–30 fps.
  - Âm thanh AAC 48 kHz stereo 384 kbps.
  - Ghi số đo ffprobe vào `vai_tro.json` → `xuat`. Máy kiểm bằng mã XUAT1.
- **K35, độ to:** lời hoặc hỗn hợp khoảng −18 LUFS, nhạc thuần −16 LUFS. Đo bằng ebur128. Ngưỡng true peak và chuẩn riêng của Reels hoặc TikTok chưa có nguồn chính thức: không tự đặt luật.
- Tài nguyên từng vai: `references/tai-nguyen-28-vai.md`.

## 4. Chuyển cảnh

- **Cắt thẳng là chính.** Ở mỗi video chỉ thấy tối đa 1 hiệu ứng chuyển cảnh: whip-blur (V7), blur toàn khung (V4), push-in liên tục (V3).
- Nếu chọn whip: lia qua mép tường hoặc khung cửa để nối 2 phòng (K32).
- Không dùng chớp trắng hoặc rung lắc làm chuyển cảnh mặc định.
- Điểm cắt đặt theo phách nhạc đã đo nếu có nhạc; nếu không, đặt theo ngắt câu.

## 5. Quy trình áp dụng cho một job

1. Kiểm kê footage: clip nào có người dẫn, clip nào là B-roll hoặc drone, đoạn nào dùng được.
2. Chọn khung (mục 1). Lập bảng khối gồm thời lượng, nội dung lời và lớp chữ.
3. Đặt chữ vào đúng dải trong mục 3. Kiểm tra chữ không đè mặt: dò mặt trên khung rồi đo chồng lấn. Làm khung mẫu (khung footage thật + chữ đúng vị trí, font, màu) gửi Dũng cùng kế hoạch.
4. Render preview, tạo bảng khung của chính bản dựng và so với mục 2–3:
   `ffmpeg -i preview.mp4 -vf "fps=1,scale=160:-1,tile=8x6" sheet.png`
5. Dũng duyệt preview rồi mới làm bản master.

## 6. Phân vai khi dựng (theo thứ tự bàn giao)

Mã R trong ngoặc là mã vai trò R01–R29 của Studio (registry `studio/AGENTS/Professional_Roles.md`). Công cụ khác (Codex, Antigravity) dùng tên vai, không cần mã.
- Một người hay một AI có thể giữ nhiều vai, nhưng phải làm theo đúng thứ tự dưới đây và bàn giao bằng file.
- Người soát (bước 16) phải tách riêng khỏi người làm.

| # | Vai | Nhận | Làm (rút từ mẫu đã học) | Giao ra |
|---|---|---|---|---|
| 1 | Nghiên cứu mẫu (R25) | Brief, loại BĐS | Tìm 5–8 mẫu cùng kiểu, tạo bảng khung, ghi khung xương, nhịp, vị trí chữ (mục 2–3) | File nguồn mẫu có link |
| 2 | Kịch bản & câu chuyện (R06) | Mẫu, thông tin thật của BĐS | Chọn khung A/B/C/D, viết hook 0–3 s, câu giữ chân giữa video, CTA. Mọi số liệu phải lấy từ chủ nhà/Dũng, không bịa | Kịch bản theo khối |
| 3 | Kiểm kê footage (R04) | Thư mục gốc | Gắn nhãn clip: người dẫn, B-roll, drone; ghi đoạn dùng được, chỗ lộ số nhà hoặc người lạ. Không ghi đè file gốc | Bảng clip và đoạn dùng |
| 4 | Quay phim tư vấn (R05) | Bảng clip | Đánh giá cỡ cảnh và độ rung; đoạn nào đủ để push-in hoặc punch-in mà không vỡ hình | Ghi chú cỡ cảnh |
| 5 | Dựng chính (R07) | Kịch bản, bảng clip | Dựng thô theo khối: người dẫn 4–8 s; B-roll 1–2,5 s mỗi shot; cắt thẳng là chính; một clip được dùng nhiều đoạn nếu khối cần | Timeline thô |
| 6 | Nhịp & retime (R08) | Timeline thô, phách nhạc | Đặt điểm cắt theo phách đo hoặc ngắt câu. Thêm push-in trong khối người dẫn dài, speed ramp nếu cần | Bảng điểm cắt + đường cong |
| 7 | Nội dung chữ (R13) | Kịch bản | Tách chữ hook, từ khoá, số to, phụ đề, CTA. Mỗi lần hiện 1–4 từ. Chữ chỉ hiện ở ý chính, không phủ mọi khung | Danh sách chữ theo mốc |
| 8 | Typography (R14) | Danh sách chữ | Gán vai font theo mục 3a, đặt chữ đúng dải 14–65% chiều cao; màu theo mục 3 và 3d (sợi màu lấy từ cảnh); font đủ dấu tiếng Việt; phụ đề theo mốc giờ thật | Lớp chữ render được |
| 9 | Motion design (R09) | Số liệu, logo | Làm thẻ số liệu (khung B), thẻ kết/logo 3–5 s, bản đồ vị trí; icon động minh hoạ lời theo mục 3d | Lớp MG |
| 10 | VFX & ghép lớp (R12) | Footage, lớp chữ | Chữ sau người (tách người), viền lô và nhãn diện tích bám mặt đất (khung D), làm mờ số nhà, biển số, người lạ | Lớp mask + track |
| 11 | Màu (R15) | Timeline | Đồng đều màu giữa các clip, không đổi màu thật của nhà và đất | Màu đã chỉnh |
| 12 | Nhạc (R16, R17, R18) | Kịch bản, timeline | Dùng nhạc Dũng đưa (Dũng đã xác nhận quyền, không hỏi lại), đo phách, nối hoặc lặp nhạc tại phách | Nhạc đã dựng |
| 13 | Lời thoại (R20) | Tiếng người dẫn | Làm sạch tiếng, chép lời theo từng từ để làm phụ đề | Lời sạch + mốc từ |
| 14 | Mix & master âm thanh (R21, R22) | Lời, nhạc, SFX | Hạ nhạc khi người dẫn nói (ducking), đo LUFS/true peak theo đích nền tảng | Âm thanh đã đo |
| 15 | Ghép & render (R23, R24) | Mọi lớp | Ghép timeline, render preview, tạo bảng khung của chính bản dựng (mục 5 bước 4) | Preview + bảng khung |
| 16 | Soát độc lập (R26, R27) | Preview | Đo lại: hook 0–3 s, khung tĩnh không quá ~5 s, chữ ngoài vùng an toàn, chữ đè mặt, CTA 3–5 s, mức âm. Không nghe được thì ghi "chưa nghe" | Báo cáo lỗi có mốc giờ |
| 17 | Giám đốc sáng tạo (R01) + Dũng | Preview, báo cáo | Duyệt hoặc trả sửa. Chỉ Dũng duyệt master | Duyệt |

Điều phối (R28) giữ thứ tự, file bàn giao và cổng duyệt. Kỹ thuật pipeline (R03) chọn công cụ và kiểm công cụ trước khi dùng.

**Giới hạn của bảng này:**
- Phần "Làm" của bước 1, 2, 5–10 và 16 rút từ 8 mẫu đã học.
- Các bước âm thanh 12–14 chưa có mẫu nghe được, chỉ lấy theo định nghĩa vai của Studio.

## 7. Nghiên cứu thêm mẫu (Pinterest-first)

- Dũng tự đăng nhập trong trình duyệt. Không vượt đăng nhập, không nhập mật khẩu thay.
- Với mỗi video mẫu, tua theo `currentTime` từng bước 1–2,5 s, vẽ ra canvas thành bảng khung, rồi ghi: thời lượng, khung xương, nhịp, vị trí chữ, kết.
- Muốn xem chuyển động chữ hoặc icon: tua bước 0,3–0,5 s và cắt vùng (`drawImage` có toạ độ nguồn), nhất là khi video nằm trong khung nhỏ.
- Bài học mới phải đi đủ "vòng học" trong `HO_SO_KIEN_THUC.md`.
- Ghi đủ link pin. Mẫu chỉ để học nguyên lý (REFERENCE_ONLY): không tải, không chép asset hay preset.
- Thông số kỹ thuật (vùng an toàn, codec) phải lấy từ tài liệu chính thức của nền tảng, không lấy từ pin.

## 8. K37–K41 — kỹ thuật tham khảo có điều kiện

Dũng duyệt tiếp nhận ngày 01/12/2026: OWNER_APPROVED; kiến thức CONDITIONAL / REFERENCE_ONLY, thực hành NOT_TESTED. Nhóm này được nghiên cứu đa thể loại; chỉ chuyển nguyên lý khi điều kiện footage/brief phù hợp, không mang mặc định nhịp, màu hoặc vùng chữ BĐS sang thể loại khác.

Khi một mã dưới đây có liên quan, đọc điều kiện, trường hợp không dùng và tiêu chí soát mắt tại [nguồn đa thể loại, mục 4–5](references/nguon-pinterest-da-the-loai-2026-12-01.md#5-tiêu-chí-soát-mắt).

- **K37:** Chữ sau chủ thể: cân nhắc từ khóa ngắn khi cần chiều sâu và có vùng đặt chữ phù hợp; kiểm mask qua chuyển động, độ đọc và dấu tiếng Việt.
- **K38:** Match cut: khi muốn giữ điểm nhìn qua điểm nối, chọn neo hình/vị trí/hướng chuyển động hoặc ý nghĩa phù hợp; xem chuỗi trước–sau, không ép nối vì hình giống.
- **K39:** Explainer: có thể phân chương bằng đổi nền và giữ trục đồ họa; hệ ký hiệu/màu trạng thái nhất quán trong cùng video, vẫn hiểu được khi không dựa riêng vào màu.
- **K40:** Sản phẩm: chọn màu và ánh sáng theo nhận diện, chất liệu và footage; một màu chủ đạo, rim light hoặc macro-to-reveal là phương án, không là chuẩn cao cấp bắt buộc.
- **K41:** Thẻ kết: phân cấp thông tin, độ đọc và thời gian đọc theo mục tiêu; ba tầng là ví dụ, không giới hạn cứng; chỉ thêm CTA hoặc thẻ kết khi brief cần.

Ba tầng, một màu chủ đạo, đổi nền, chữ sau chủ thể hay match cut đều là phương án; không tự biến thành yêu cầu cho mọi job. Chưa nghe audio của mẫu nên chưa xác nhận lượng lời thoại hoặc thiết kế âm thanh. Kiểm chuyển động thật, kích thước/thời gian đọc và mục tiêu nội dung; xem hai khung hoặc PASS mã kiểm cũ chưa đủ.

Vòng học đã có nguồn, hồ sơ K, mục skill, hướng dẫn soát mắt thay cho mã máy kiểm chưa có, và node/edge trong studio.db. Việc ghi nhận này không thay transfer lab, kiểm chứng backend hoặc phê duyệt preview khi triển khai.

## Chưa biết (đừng coi là chuẩn)

- Chưa có mẫu tiếng Việt: tìm trên Pinterest chỉ ra pin quốc tế.
- Vùng an toàn của TikTok chưa có số, vì file .zip chính thức chưa tải.
- Chưa nghe âm thanh mẫu, nên mức nhạc, voice-over và SFX chưa đo. Luật ghép âm thanh ở mục 3b là do Dũng chốt, không học từ mẫu nghe được.
- Hiệu quả về lượt xem/chuyển đổi của từng kiểu: không có dữ liệu.
