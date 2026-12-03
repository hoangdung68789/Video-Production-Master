# TC-20261203-04 — Báo cáo (READY_FOR_OWNER_REVIEW, chưa commit)

Duyệt: Dũng "Duyệt cả A–G làm luật toàn cục, làm luôn" (03/12/2026). Sao lưu: `backup/` + `SHA256SUMS`.

## Đã làm
- Policy toàn cục `OWNER-REUSE-20261203`: Preference #191 (đủ A–G + giữ 2 bản), luật 10–11 trong `studio/THE_LUAT.md` (nạp mỗi phiên, cả sub-agent).
- (B) `notebook.py`: thẻ HANDOFF chỉ nạp khi phiên mở trong `studio/projects/<job>/`; ngoài đó gói khởi động ghi "job mới bắt đầu trắng". Stop chỉ nhắc HANDOFF trong job.
- (C) Đóng #51 #53 #54 #55 #56 #57 (chi tiết job G05/kb60/122.1C), chép nguyên văn sang `studio/knowledge/archive/preference-theo-job-20261203.md`; phần dùng chung viết lại ở #192. Còn 21 Preference.
- (G) `kiem_vai_tro.py` mã DUNGLAI1: vai_tro.json dẫn file `studio/projects/<job khác>/` mà không có mục `dung_lai` đủ `loi_dung` + `diem_yeu` + `phuong_an_moi` → FAIL.
- Giữ 2 bản: `studio/scripts/don_ban_cu.py` (mặc định chỉ liệt kê; `--xoa` đưa vào Thùng rác Windows; chỉ đụng file ghi trong nhật ký, không đụng thư mục footage gốc); mẫu `studio/knowledge/mau/NHAT_KY_SUA.md`; mẫu HANDOFF trỏ nhật ký.

## Kiểm thử (chạy thật 03/12/2026)
- test_notebook 23/23 (test HANDOFF sửa: nạp trong job, không nạp ở gốc dự án, Stop ngoài job không nhắc).
- kiem_vai_tro tự kiểm ok (4 ca DUNGLAI1 mới). don_ban_cu tự kiểm ok; Thùng rác thật thử trên 1 file tạm: file biến mất khỏi ổ, vào Thùng rác.
- verify PASS 6/0/0, bootstrap PASS 2/0/1, smoke exit 0, test_studio_os_guard + test_phan_tich_mau 27/27.
- Gói khởi động: startup 5.092, resume 5.999 ký tự (trần 6.000); có #191, #192, dòng JOB trắng; không còn #51–#57.

## Chưa làm / cần Dũng biết
- Chưa xoá video nào. `studio/projects/` hiện trống; video job cũ (G05/kb60) không nằm trong thư mục này. Job cũ không có NHAT_KY_SUA.md nên script sẽ từ chối dọn (không đoán bản nào cũ).
- MAU1 (#2EE6C5): Dũng chốt "Hạ thành nhắc" (03/12/2026). `kiem_vai_tro.py` đưa vào `nhac_nho`, không đổi kết quả; skill luat-bat-buoc sửa theo. Tự kiểm ok (2 ca mới).
- Resume sát trần 6.000: thêm Preference nữa sẽ phải co dòng thêm.
