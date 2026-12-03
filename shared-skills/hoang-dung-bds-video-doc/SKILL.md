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

## Mục lục (mở đúng phần của vai mình)

Dòng K ghi "SKILL.md §x" → mở file ở cột cuối. Nội dung chuyển nguyên văn, không đổi luật (TC-20261203-02).

| Mục | Nội dung | Vai chính | File |
|---|---|---|---|
| §1, §2 | khung xương A/B/C/D, nhịp theo thời gian | R06, R07, R08 | `phan/1-2-khung-xuong-nhip.md` |
| §3, §3a, §3c, §3d | vùng an toàn 9:16, typography có vai, lời/phụ đề/độ đọc, màu–motion–icon phối hợp | R13, R14, R15, R09, R29 | `phan/3-bo-tri-chu-mau-motion.md` |
| §3b | nhạc, SFX, lời, mix là lớp cảm xúc | R16–R22, R19 | `phan/3b-am-thanh.md` |
| §3e | quay phim, chương phòng, whip, thông số xuất | R05, R02, R10, R24, R22 | `phan/3e-quay-chuong-xuat.md` |
| §4, §5 | chuyển cảnh, quy trình một job | R10, R07, R28 | `phan/4-5-chuyen-canh-quy-trinh.md` |
| §6 | thứ tự bàn giao 17 bước, ai nhận/làm/giao gì | R28 (mọi vai) | `phan/6-phan-vai.md` |
| §7 | nghiên cứu mẫu Pinterest-first | R25 | `phan/7-nghien-cuu-mau.md` |
| §8, Chưa biết | K37–K41 có điều kiện; điều chưa biết | R25, R26 | ngay dưới đây |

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
