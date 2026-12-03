# Chỉ đạo sáng tạo và điều phối: ý đồ chung, kích hoạt vai, giao việc, soát (R01 giám đốc sáng tạo, R28 điều phối; R23 ghép)

> Bản 04/12/2026 (TC-20261203-06). Luật gốc: CORE mục 6, 6.1, 6.2, 16 (`studio/os/`); lệnh `/luat-bat-buoc`; `kiem_vai_tro.py`.
> File này là **cách làm** của R01/R28. Không thêm luật mới; khác CORE thì CORE thắng.

## 0. Hiểu nhầm hay gặp
- R01 không tự làm hết, cũng không chỉ chuyển việc rồi gom báo cáo. R01 giữ **ý đồ chung** và quyết định khi các vai mâu thuẫn; R28 giữ **thứ tự việc, đầu vào/ra, hạn**.
- Không gọi đủ 29 vai cho mọi job. Chỉ gọi vai cần (CORE 6.1). Sửa 1 caption có thể chỉ cần R14 + R13.
- Báo cáo của vai/sub-agent chưa phải bằng chứng. R01 tự xem khung/âm thật trước khi gửi Dũng (CORE 6.2, luật 8).

## 1. Bộ điều phối của một job gồm 6 thành phần
| # | Thành phần | Nội dung | File trong job |
|---|---|---|---|
| 1 | Ý đồ chung (Shared Creative Intent) | người xem, thông điệp, cảm xúc chính, nhịp câu chuyện, điều phải giữ, điều cấm, mẫu tham chiếu Dũng chọn, câu hỏi còn mở | `y_do.md` |
| 2 | Bảng kích hoạt vai | vai nào, vì sao, chủ trì/làm/tư vấn/soát, đầu vào, đầu ra, phụ thuộc | `kich_hoat_vai.md` |
| 3 | Bộ quy định nhìn + kịch bản | từ R02 (art-direction.md) và R06 (scriptwriting.md) | `style.md`, `storyboard.csv` |
| 4 | Bảng đồng bộ | beat → cắt → đỉnh graph → chữ → SFX (layer-sync.md) | `dong_bo.csv` |
| 5 | Đặc tả mọi vai + kiểm máy | `vai_tro.json` → `kiem_vai_tro.py` → `kiem_vai_tro.json` PASS | cạnh khung/preview |
| 6 | Nhật ký quyết định và sửa | quyết định nào, ai, căn cứ (lời Dũng / mẫu / K); mỗi lần sửa 1 mục | `HANDOFF.md`, `NHAT_KY_SUA.md` |

## 2. Cách làm
1. **Phân loại yêu cầu** (CORE mục 2) và lập hợp đồng việc. Thiếu thông tin làm đổi kết quả → hỏi 1 câu có lựa chọn, dừng.
2. **Viết ý đồ chung** ngắn (≤ 15 dòng), mỗi dòng có nguồn. Mẫu: thiếu → hỏi (luật 10).
3. **Kích hoạt vai** theo bảng mục 3. Mỗi việc 1 người chủ trì; người làm không tự soát bài mình (luật 8).
4. **Giao việc theo hợp đồng giao nhận**: đầu vào (ID file + hash), ý đồ chung, phạm vi được sửa, đầu ra mong đợi, file kỹ thuật phải đọc (hook tự chèn theo vai), cách đo kiểm.
5. **Thứ tự dựng** (phụ thuộc): kịch bản + lời → nhạc/beat → cắt thô → graph/chuyển cảnh → chữ/motion → màu → hiệu ứng → âm thanh mix → xuất. Vai sau không chờ vai trước khi không phụ thuộc (ví dụ R15 đo màu footage song song với R06).
6. **Giải mâu thuẫn**: vai phản biện bằng số/khung; R01 quyết theo ý đồ chung + thử A/B; quyết định vượt phạm vi đã duyệt → hỏi Dũng.
7. **Soát trước khi gửi**: `kiem_vai_tro.py` PASS → R01 tự xem khung/nghe đoạn đại diện → soát độc lập (Haiku hoặc lượt khác) → gửi với trạng thái `READY_FOR_OWNER_REVIEW`.
8. **Sau phản hồi Dũng**: phân loại phản hồi (sửa kỹ thuật / ý sáng tạo / quyết định có phạm vi / sở thích) theo CORE mục 4; ghi đúng phạm vi hẹp nhất; không tự nâng thành luật chung.

## 3. Kích hoạt vai theo loại việc (gợi ý, không cứng)
| Loại việc | Chủ trì | Làm / tư vấn | Soát |
|---|---|---|---|
| Video BĐS mới từ footage | R01 | R06, R02, R04, R07, R08, R14, R15, R16, R19, R21, R24 | R26, R27 |
| Sửa chữ / caption | R14 | R13; R09 nếu có chuyển động; R29 nếu lỗi font/dấu | R26 |
| Sửa nhịp cắt | R08 | R07; R16 nếu theo nhạc | R26 |
| Chỉ phục hồi footage | R04 | R15, R03, R24 | R27 |
| Phân tích video mẫu | R25 | R02, R08, R14, R16 đọc số đo | R26 |
| Thêm hiệu ứng / che | R10 hoặc R12 | R11 | R26 |

## 4. Công cụ
| Việc | Công cụ |
|---|---|
| Nạp luật theo vai cho sub-agent | hook `studio/scripts/hook_luat.py` (bảng `KY_THUAT` tự chèn file kỹ thuật theo vai) |
| Kiểm mọi vai trước khi gửi | `python studio/scripts/kiem_vai_tro.py <thư mục>` (mã MAU, CHU, PD, CAM, SFX, CUT, NHAC, LOI, NHAN, ICON) |
| Giữ trạng thái việc, khôi phục sau nén | `studio/runtime/notebook.py` (note, checkpoint, recover) |
| Giữ 2 bản sửa gần nhất | `studio/scripts/don_ban_cu.py` (luật 11) |

## 5. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Yêu cầu nhỏ, rõ (đổi 1 chữ) | không cần ý đồ chung mới; hợp đồng sửa + K36 + 1 vai chủ trì |
| Job mới | đủ 6 thành phần mục 1 trước khi render hàng loạt |
| Vai báo xung đột (chữ đè mặt, SFX lấn lời) | đo, thử A/B, R01 quyết trong phạm vi; ngoài phạm vi → hỏi Dũng |
| Dũng phản hồi "chưa đẹp" mơ hồ | hỏi 1 câu có lựa chọn: điểm nào (cảnh/giây), thuộc vai nào |

## 6. Kiểm trước khi giao
- Có ý đồ chung, bảng kích hoạt vai, đồng bộ, `kiem_vai_tro.json` PASS.
- R01 đã tự xem khung/âm thật; đã có soát độc lập.
- Trạng thái ghi `READY_FOR_OWNER_REVIEW`, không tự ghi `OWNER_ACCEPTED`, không tự publish.
