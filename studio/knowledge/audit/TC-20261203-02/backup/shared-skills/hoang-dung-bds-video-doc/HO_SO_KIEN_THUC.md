# Hồ sơ kiến thức — mọi điều đã học, ai thực thi, máy kiểm bằng mã nào

Lập 28/11/2026 theo yêu cầu của Dũng: kiến thức đã học phải luôn được AI và sub-agent áp dụng khi sáng tạo và dựng video.

**Ai phải đọc file này:** phiên chính và **mọi sub-agent** làm việc video trong `Video Production Master`.
- Phiên chính nạp qua router `video-studio` BƯỚC 0 và lệnh `/luat-bat-buoc`.
- Sub-agent được hook `studio/scripts/hook_luat.py agent` chèn lệnh nạp vào đầu prompt.

## Cách dùng (theo thứ tự)
1. Tìm vai mình đang giữ ở cột **Vai**. Đọc mọi dòng của vai đó, rồi mở mục skill ở cột **Luật ở**.
2. Làm theo luật. Quyết định nào không truy được về một dòng trong bảng thì ghi "chưa có căn cứ đã học" và hỏi Dũng. Không tự đoán.
3. Dòng có **Mã kiểm** sẽ bị `studio/scripts/kiem_vai_tro.py` kiểm trên `vai_tro.json`. Dòng ghi "soát mắt" thì người soát (R26/R27) đối chiếu bằng khung hình.
4. Báo cáo cho Dũng ghi mã bài học, ví dụ "K16: sợi màu lấy từ đèn".

## Vòng học (bắt buộc khi có bài mới)
Một bài học chỉ tính là "đã học" khi đã ghi đủ 5 chỗ dưới đây. Thiếu chỗ nào thì AI sẽ lại quên.

| # | Chỗ ghi | Nội dung |
|---|---|---|
| 1 | `references/nguon-*.md` | Bằng chứng: link pin, mốc giây, điều thấy được. Suy luận ghi rõ là suy luận |
| 2 | Bảng dưới đây | 1 dòng gồm mã K, luật, vai, chỗ luật, mã kiểm |
| 3 | `SKILL.md`, mục tương ứng | Luật viết thành việc cần làm |
| 4 | `kiem_vai_tro.py` + test trong `tu_kiem` | Khi kiểm được bằng máy. Không kiểm được thì ghi "soát mắt" |
| 5 | Store `studio/state/ledger/studio.db` | Góp ý của Dũng ghi thành Preference (`notebook.py note preferences "[phạm vi] nội dung"`), việc dở ghi `not_done`; trỏ về mã K. `MEMORY.md` chỉ là mục lục (MIG-20261129-02) |

Nguồn tin cậy, từ cao xuống thấp:
1. Góp ý của Dũng
2. Số đo footage thật
3. Mẫu Pinterest đã xem từng khung
4. Ảnh bìa Pinterest (chỉ là gợi ý)

## Bảng bài học

**Policy OWNER áp dụng mọi dự án video (01/12/2026):** `OWNER-VIDEO-STYLE-20261201`, nguồn đầy đủ tại `studio/knowledge/policies/owner-video-style-20261201.json`. Mẫu card AI ở Liên Khu 56 v002 bị cấm; phải phối hợp hồ sơ/tri thức R01–R28 theo lộ trình Studio OS và có bằng chứng bàn giao. Đây là chỉ thị toàn video được OWNER nói rõ, không phải sở thích của riêng một cảnh; không tự sửa hồi tố sản phẩm cũ. Kiểm: soát mẫu thật + dữ liệu thiết kế và preflight `studio_os_guard.py`; script không tự chứng nhận thẩm mỹ/hiểu biết.

Mã vai:

| Mã | Vai |
|---|---|
| R01 | Giám đốc sáng tạo |
| R02 | Chỉ đạo hình |
| R03 | Kỹ thuật, pipeline |
| R04 | Phân tích footage |
| R05 | Quay phim |
| R06 | Kịch bản |
| R07 | Dựng |
| R08 | Nhịp |
| R09 | Motion |
| R10, R11 | Thiết kế, kỹ sư hiệu ứng |
| R12 | VFX, che mờ |
| R13 | Nội dung chữ |
| R14 | Typography |
| R15 | Màu |
| R16–R18 | Nhạc |
| R19 | SFX |
| R20 | Lời |
| R21 | Mix |
| R22 | Mastering |
| R23 | Ghép |
| R24 | Render, xuất |
| R25 | Nghiên cứu mẫu |
| R26, R27 | Soát |
| R28 | Điều phối |
| R29 | Thiết kế và kỹ thuật font (chỉ khi có nhu cầu font) |

### Bố cục, nhịp, cắt
| Mã | Luật (tóm tắt) | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K01 | Chọn khung xương A/B/C/D trước khi dựng | R06, R07 | §1 | soát mắt | Pinterest đợt 1 (8 video) |
| K02 | Hook 0–3 s. B-roll 1–2,5 s. Khung tĩnh dài hơn 5 s phải push-in hoặc cắt cận | R07, R08 | §2 | CUT2 | Pinterest đợt 1 |
| K03 | Chữ trong dải 14–65 % chiều cao, phụ đề 47–66 % | R14 | §3 | CHU4 | Vùng an toàn Meta + mẫu |
| K04 | Cắt thẳng là chính. Tối đa 1 kiểu chuyển cảnh. Cấm chớp trắng, rung | R07 | §4 | CUT1 | Pinterest đợt 1 |
| K05 | Chỉ nhấn ở khoảnh khắc nổi bật (không quá nửa số cảnh) | R01, mọi vai | Preference (store) | CAM2 | Dũng 28/11 |
| K06 | Mỗi cảnh ghi 1 cảm xúc. Mọi vai phục vụ cảm xúc đó | mọi vai | Preference (store) | CAM1 | Dũng 28/11 |

### Chữ và typography
| Mã | Luật | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K07 | Mỗi font một vai (số, kể, thì thầm, cảm xúc, nhãn, phụ đề). Tối đa 4 họ font | R14 | §3a | CHU1, CHU2 | Pinterest typography + Dũng |
| K08 | Script chỉ 1 từ mỗi màn, đè lên chân chữ chính | R14 | §3a | CHU3 | Pinterest typography |
| K09 | Font đủ glyph tiếng Việt (134 ký tự dấu) | R14 | §3a | CHU8 | Đo cmap |
| K10 | Chữ không hiện sớm hơn lời | R13, R14 | §3c | CHU6 | Dũng lần 4 |
| K11 | Chữ mảnh, nhãn, script trên nền sáng (từ 150/255) phải có viên kính tối hoặc lớp tối thích ứng. Cấm nét Light trên nền sáng | R14 | §3c, §3d | CHU5 | Dũng lần 4 + Pinterest đợt 2 |
| K12 | Tối đa 1 trang trí mỗi màn | R14 | §3a | CHU7 | Pinterest typography |
| K13 | Một màn phụ đề = 1 từ to mang cảm xúc + 1–3 từ nối nhỏ. Đổi theo lời mỗi 0,5–1,5 s, đổi bố cục giữa các màn | R13, R14 | §3c, §3d | PD1, PD2 | Pinterest đợt 2 (C1, C2) |

### Màu
| Mã | Luật | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K14 | Tối đa 3 tông chữ cộng màu mực. Mỗi tông có vai, nguồn, cảm xúc | R15, R14 | §3 | MAU2, MAU3 | Dũng 28/11 |
| K15 | Không khoá 1 bộ màu cho các cảnh khác cảm xúc | R15 | §3 | MAU4 | Dũng lần 4 |
| K16 | Sợi màu lấy từ cảnh (đèn, gạch, gỗ, nắng) và đo bằng số. Màu đó chạy qua chữ, icon, nút và màn chuyển | R15, R09, R14 | §3d | MAU6, ICON1 | Pinterest đợt 2 (C3, C4) |
| K17 | Bảng màu BĐS cao cấp: mảng lớn trầm hoặc trung tính, kim loại ấm chỉ ở diện nhỏ | R15 | §3d | soát mắt | Pinterest đợt 2 (C6) |
| K18 | Cấm xanh ngọc #2EE6C5. Màu nhấn của job chờ Dũng duyệt | R15 | Preference (store) | MAU1, MAU5 | Dũng lần 5 |

### Motion, icon, phối hợp vai
| Mã | Luật | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K19 | Icon minh hoạ đúng từ đang nói, cùng màu và độ dày nét với hệ chữ, chuyển động nhỏ lặp lại khi lời còn nói | R09 | §3d | ICON1 | Pinterest đợt 2 (C2, C4) |
| K20 | Motion phải kể ý của lời (ví dụ đen trắng → phác thảo → màu thật), không làm hiệu ứng cho có | R09, R12 | §3d | soát mắt | Pinterest đợt 2 (C3) |
| K21 | Khoảnh khắc nhấn có ít nhất 2 vai cùng phục vụ (chữ to, icon, SFX), không chỉ có phụ đề | R01, R09, R14, R19 | §3d | NHAN1 | Pinterest đợt 2 + Dũng lần 4 |
| K22 | Danh sách lợi ích đi theo nhịp đều: mỗi lợi ích 1 nhịp (công tắc, tick) | R09, R19 | §3d | soát mắt | Pinterest đợt 2 (C4) |

### Âm thanh, lời, che mờ, quy trình
| Mã | Luật | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K23 | Riser và SFX hồi hộp chỉ dùng trong 3 s đầu | R19 | §3b | SFX1 | Dũng (chê giây 16–17) |
| K24 | Mỗi SFX có lý do cảm xúc và gắn với 1 vai khác. Đặt đỉnh file trùng mốc hình | R19 | §3b | SFX2, SFX3 | Dũng 28/11 |
| K25 | Có nhạc nền. Nhạc nhường lời (ducking) | R16–R18, R21 | §3b | NHAC1 | Dũng 28/11 |
| K26 | Cắt khoảng lặng, vấp, lặp. Không mở bằng "Và". Không thiếu ý so với lời gốc | R20, R07 | §3c | LOI1, LOI2 | Dũng lần 4 |
| K27 | Che biển số, số nhà, người lạ | R12 | §6 | CHE1 | Dũng |
| K28 | Khung mẫu là khung sau khi dựng | R23, R28 | Preference (store) | KHUNG1, KHUNG2 | Dũng 28/11 |
| K29 | Sửa đúng điểm được yêu cầu, hỏi trước, sao lưu bản cũ | R28 | Preference (store) | SUA1–SUA3 | Dũng lần 5 |
| K36 | Quy trình sửa: hỏi rõ sửa gì và sửa thế nào → đề xuất kèm khung mẫu sau sửa, khung cũ đặt cạnh khung mới → Dũng duyệt → mới sao lưu và thực thi. Opus 5.5 đảm nhận cả 28 vai, không tự làm khi chưa chốt kế hoạch | R28, mọi vai | `luat-bat-buoc` bước 2 | SUA4 | Dũng 29/11 |

### Quay phim, hình, chuyển cảnh, xuất (đợt 3, 29/11)
Nguồn: `references/nguon-dot3-quay-chuyen-canh-xuat-2026-11-29.md`. Tài nguyên từng vai: `references/tai-nguyen-28-vai.md`.

| Mã | Luật | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K30 | Nội thất: giữ đường dọc thẳng đứng, máy ngang ngực, ống rộng, đi chậm. Chọn đoạn footage có đường dọc thẳng; nghiêng thì xoay hoặc cắt sửa | R05, R04, R07 | §3e | soát mắt | Pinterest Q1 |
| K31 | Danh sách cảnh BĐS cao cấp: người dẫn đi về phía máy, xen cảnh cho thấy vị trí (drone nhìn xuống; không có drone thì dùng icon bản đồ theo K19), kết bằng người dẫn và lời mời liên hệ | R06, R05 | §3e | soát mắt | Pinterest Q2 |
| K32 | Nếu dùng whip thì lia qua mép tường hoặc khung cửa để nối 2 phòng (có động cơ). Vẫn tối đa 1 kiểu chuyển cảnh (K04) | R10, R07 | §4 | CUT1 | Pinterest Q1 (suy luận từ khung nhòe) |
| K33 | Tour nhiều phòng: mỗi phòng 1 chương 2–4 s, nhãn phòng cùng font và vị trí; tông màu đồng bộ toàn bài; kết bằng thẻ thương hiệu | R02, R13, R15 | §3e | soát mắt | Pinterest Q3 |
| K34 | Xuất master: MP4, H.264 High, yuv420p, BT.709, 1080p khoảng 8 Mbps (24–30 fps); AAC 48 kHz stereo 384 kbps | R24 | §3e | XUAT1 | Trang chính thức YouTube (D1) |
| K35 | Độ to: lời hoặc hỗn hợp khoảng −18 LUFS, nhạc thuần −16 LUFS. Chưa có chuẩn chính thức cho Reels hoặc TikTok, chưa có ngưỡng true peak có nguồn | R22, R21 | §3e | soát (đo ebur128) | AES TD1008 qua nguồn thứ cấp (D2) |

### K37–K41 — nguyên lý tham khảo có điều kiện (OWNER duyệt 01/12/2026)

Nguồn: references/nguon-pinterest-da-the-loai-2026-12-01.md, mục 4–5. Tiếp nhận OWNER_APPROVED; graph CONDITIONAL / REFERENCE_ONLY; thực hành NOT_TESTED. Đây là lựa chọn theo footage/brief, không là luật phong cách chung hoặc chứng nhận năng lực.

| Mã | Nguyên lý | Vai | Luật ở | Mã kiểm | Nguồn |
|---|---|---|---|---|---|
| K37 | Chữ sau chủ thể: cân nhắc từ khóa ngắn khi cần chiều sâu và có vùng đặt chữ phù hợp; kiểm mask qua chuyển động, độ đọc và dấu tiếng Việt. | R12, R14, R09 | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |
| K38 | Match cut: khi muốn giữ điểm nhìn qua điểm nối, chọn neo hình/vị trí/hướng chuyển động hoặc ý nghĩa phù hợp; xem chuỗi trước–sau, không ép nối vì hình giống. | R07, R08, R10 | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |
| K39 | Explainer: có thể phân chương bằng đổi nền và giữ trục đồ họa; hệ ký hiệu/màu trạng thái nhất quán trong cùng video, vẫn hiểu được khi không dựa riêng vào màu. | R02, R09, R13, R15 | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |
| K40 | Sản phẩm: chọn màu và ánh sáng theo nhận diện, chất liệu và footage; một màu chủ đạo, rim light hoặc macro-to-reveal là phương án, không là chuẩn cao cấp bắt buộc. | R02, R15, R10 | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |
| K41 | Thẻ kết: phân cấp thông tin, độ đọc và thời gian đọc theo mục tiêu; ba tầng là ví dụ, không giới hạn cứng; chỉ thêm CTA hoặc thẻ kết khi brief cần. | R14, R02, R13 | SKILL.md §8; nguồn §5 | soát mắt | Pinterest đa thể loại; OWNER duyệt 01/12/2026 |

Máy kiểm: chưa có kiểm tự động riêng cho năm kỹ thuật này. CHU4 chỉ kiểm vị trí chữ; MAU2/MAU3 chỉ kiểm bảng màu. PASS của các mã cũ không chứng nhận mask, match cut, màu trạng thái, ánh sáng sản phẩm hoặc phân cấp thẻ kết. Phần không kiểm được bằng máy phải đối chiếu mẫu thật theo nguồn §5.

## Chưa biết (không được coi là luật)
- Âm thanh của mẫu Pinterest chưa nghe được. SFX ở C2–C4 là suy luận.
- Easing chính xác của chuyển động: chỉ thấy qua các khung cách nhau 0,3–0,5 s.
- Hiệu quả lượt xem của từng kiểu: không có dữ liệu.
