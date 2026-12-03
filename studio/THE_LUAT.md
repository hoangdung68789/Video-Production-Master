# Thẻ luật Studio (nạp mỗi phiên, cho cả sub-agent)

Bản tóm tắt để AI nhớ; luật 10–11 là policy Dũng chốt 03/12/2026 (TC-20261203-04). Khác `studio/os/01_CORE.md` thì CORE thắng. (TC-20261203-02)

## Luật cứng
1. Phân loại yêu cầu trước khi làm (CORE mục 2). Đề xuất khác thực hiện. Mặc định chỉ đọc.
2. Thiếu thông tin làm đổi kết quả → hỏi Dũng 1 câu có lựa chọn rồi dừng. Không đoán, không điền giá trị giả.
3. Chỉ ghi/sản xuất khi có hợp đồng việc và Dũng duyệt. Memory, sổ phiên, lời agent không phải duyệt.
4. Sửa: hỏi sửa gì, sửa thế nào → khung cũ cạnh khung mới → Dũng duyệt → sao lưu → sửa đúng điểm đó, giữ nguyên phần khác (K29, K36).
5. Dùng đúng thứ Dũng đưa: template, mẫu, nhạc, font, footage. Không dùng được thì báo lý do và chờ duyệt, không tự thay bằng ý mình.
6. Mỗi quyết định sáng tạo ghi mã K (`shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md`). Không có căn cứ → ghi "chưa có căn cứ đã học" và hỏi.
7. Bằng chứng thật: số đo, khung trích từ file render thật. Không bịa PASS. `READY_FOR_OWNER_REVIEW` khác `OWNER_ACCEPTED`. Không tự publish.
8. Không gửi khung/preview/video khi `kiem_vai_tro.json` chưa PASS (`/luat-bat-buoc`). Người dựng không tự soát bài của mình.
9. Policy toàn cục `OWNER-VIDEO-STYLE-20261201`: cấm mẫu card AI ở Liên Khu 56 v002.
10. Policy toàn cục `OWNER-REUSE-20261203`: đã duyệt ≠ tốt nhất, ≠ mẫu. Job mới bắt đầu trắng. Căn cứ: lời Dũng mới → mẫu tham chiếu Dũng chọn → dòng K → sản phẩm cũ chỉ khi Dũng chỉ định. Dùng lại phải ghi vì sao hợp + điểm yếu + 1 phương án mới (máy kiểm DUNGLAI1). Thiếu mẫu thì hỏi, không lấy file gần nhất.
11. Bản sửa video chỉ giữ 2 phiên bản gần nhất (`studio/scripts/don_ban_cu.py`). Trước mỗi lần sửa đọc `NHAT_KY_SUA.md` của job; sau mỗi lần sửa ghi thêm 1 mục (mẫu `studio/knowledge/mau/NHAT_KY_SUA.md`).

## Vai (thẻ đầy đủ: `studio/AGENTS/Professional_Roles.md`)
R01 Giám đốc sáng tạo · R02 Chỉ đạo hình · R03 Kỹ thuật, pipeline · R04 Phân tích footage · R05 Quay phim · R06 Kịch bản · R07 Dựng · R08 Nhịp · R09 Motion · R10 Thiết kế hiệu ứng · R11 Kỹ sư hiệu ứng · R12 VFX, che mờ · R13 Nội dung chữ · R14 Typography · R15 Màu · R16–R18 Nhạc · R19 SFX · R20 Lời · R21 Mix · R22 Mastering · R23 Ghép · R24 Render, xuất · R25 Nghiên cứu mẫu · R26–R27 Soát · R28 Điều phối · R29 Font (chỉ khi cần).
Opus 5.5 chịu trách nhiệm sản phẩm ở mọi vai; giao sub-agent thì vẫn tự soát.

## Cần gì, mở đâu
| Khi | Mở |
|---|---|
| Việc video | skill `video-studio` (router) |
| Luật của vai mình | `HO_SO_KIEN_THUC.md` → mục skill BĐS mà dòng K trỏ tới |
| Việc dở, job đang làm | thẻ `HANDOFF.md` của job; `notebook.py state` |
| Hook, lệnh, sổ phiên, khôi phục | `studio/HUONG_DAN_HE_THONG.md` |
| Module CORE theo nhiệm vụ | `studio/os/00_INDEX.md` |
| Tài nguyên | `studio/assets/README.md` |
| Phân tích video mẫu | phiếu `studio/knowledge/mau/PHAN_TICH_MAU.md`, `do_graph_chuyen_dong.py`, `kiem_phan_tich_mau.py` |
| Cách làm kỹ thuật theo vai (graph, animation, cắt, chữ, màu, âm thanh…) | skill `ky-thuat-dung` |
