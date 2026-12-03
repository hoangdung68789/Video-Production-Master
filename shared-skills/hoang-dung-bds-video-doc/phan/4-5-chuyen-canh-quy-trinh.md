> Phần của skill `hoang-dung-bds-video-doc` (mục lục: `../SKILL.md`). Chuyển nguyên văn theo TC-20261203-02; luật không đổi.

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
