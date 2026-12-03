# TC-20261203-03 — Báo cáo (READY_FOR_OWNER_REVIEW, chưa commit)

Duyệt: Dũng "Tôi cho phép sửa theo cách mà bạn cho là hoạt động tốt nhất" (03/12/2026, transcript phiên 9edce9d9). Sao lưu: `backup/` (bản HUONG_DAN_HE_THONG.md trong backup chép SAU khi thêm 1 dòng A0–A6; bản trước đó = bản P1 TC-02).

## Đã làm
- Preference cơ chế cũ: đóng #47, #52, #59, #64 bằng `notebook.py close`. Ghi thay #176 (kiến thức luôn được thực thi, cơ chế hiện tại) và #177 (/luat-bat-buoc). Trạng thái job kb60 vẫn đọc được trong record #52 đã đóng. Dữ kiện A0–A6 chuyển sang `studio/HUONG_DAN_HE_THONG.md`.
- `kiem_vai_tro.py`: docstring `chan_gui.py` → `hook_luat.py chan`, MEMORY.md → Preference. Logic không đổi, tự kiểm ok.
- Mới `studio/scripts/do_graph_chuyen_dong.py`: bám điểm LK + affine RANSAC → tốc độ trượt (%w/s), zoom (%/s), cắt shot (histogram + điểm khớp), nhãn đường cong mỗi shot. Đầu ra graph.csv, shots.json, graph.png.
- Mới phiếu `studio/knowledge/mau/PHAN_TICH_MAU.md` (10 lớp + phối hợp + bài học gắn vai) và máy kiểm `studio/scripts/kiem_phan_tich_mau.py`.
- Nối: router video-studio (5.966 ký tự), THE_LUAT (2.355), vòng học (sửa "Bảng dưới đây" đã lỗi thời sau P1).

## Kiểm thử (chạy thật 03/12/2026)
- `test_phan_tich_mau.py` 10/10: video nhân tạo biết trước đường cong → cắt đúng 2,0 s và 4,0 s; nhãn cham_nhanh_cham / deu / nhanh_cham_nhanh đúng; tốc độ đều đo 111,3 so với lý thuyết 111,2 %w/s; zoom 1,0→1,4 đo 17,4 so với lý thuyết 16,8 %/s; phiếu mẫu chưa điền FAIL, phiếu đủ PASS, thiếu lớp/vai/timecode/bằng chứng graph FAIL.
- Video thật `preview-v2.mp4` (dự án cũ, chỉ để thử script, 20 s đầu): lần đầu sót 3 cú cắt giữa 2 cảnh nội thất cùng độ sáng (đỉnh vô lý 1.304 %w/s); thêm tiêu chí điểm khớp → bắt đủ; 7 điểm cắt đã soát bằng khung trích, đều là cắt thật.
- verify PASS 6/0/0, bootstrap PASS 2/0/1, smoke exit 0, test_notebook OK, test_studio_os_guard OK, kiem_vai_tro tự kiểm ok.

## Giới hạn
- Script đo chuyển động của CẢ KHUNG (camera, Ken Burns). Chuyển động chữ/icon/layer nhỏ phải ghi tay vào phiếu.
- Chưa có video Pinterest nào trong dự án: các đợt học trước là REFERENCE_ONLY, không tải file. Chưa phân tích mẫu thật nào bằng phiếu mới.
- Chưa chạy bộ test Antigravity; không sửa skill sinh tự động `studio-reference-analysis` (nguồn ELITE, ngoài phạm vi) — router trỏ thay.
