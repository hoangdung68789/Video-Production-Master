# Bài dựng thử dùng chung cho Antigravity và Codex

Mục tiêu là kiểm cách người dựng chọn cảnh, đặt điểm cắt, canh chữ và xử lý tiếng. Antigravity làm lượt đầu. Codex làm lượt sau với cùng tư liệu, brief và chuẩn kiểm. Mỗi bên lưu bản riêng. Đây là bài thử đề xuất và chưa có bản dựng thực tế.

## Đầu vào chốt một lần

- `FOOTAGE_DIR` là thư mục tư liệu gốc được Dũng chỉ định. Chọn chủ đề có hành động nhìn thấy được, chẳng hạn pha đồ uống, làm đồ thủ công, giới thiệu sản phẩm hoặc mở cửa dẫn vào một không gian. Tư liệu phù hợp có cảnh định vị, cảnh cận thao tác và cảnh kết quả. Nếu có hai góc của cùng một động tác, dùng chúng để thử nối theo động tác.
- `MUC_TIEU` là điều người xem cần hiểu hoặc làm sau khi xem. Ví dụ nhận ra sản phẩm và đặc tính chính, hoặc kể đúng thứ tự một thao tác. `CHU_BAT_BUOC` là tên, số liệu và câu chữ đã xác nhận. Có thể để `không có` nếu brief không yêu cầu chữ cụ thể.
- `MA_BAI` là tên thư mục của đợt thử. Mặc định 20–30 giây, khung dọc 9:16, 1080 × 1920 và 30 fps. Nếu brief hoặc footage cần thông số khác, chốt một lần và dùng chung cho cả hai lượt.
- Giữ cùng danh sách file nguồn, lời dẫn, nhạc được phép dùng nếu có và tiêu chí bên dưới. Ghi tên tệp, thời lượng, fps nguồn và phiên bản brief vào `nhat-ky-dung.md`. Khi đánh giá phần tiếng, hai lượt cần dùng cùng lời gốc hoặc tiếng hiện trường.

## Trình tự dựng

1. Kiểm kê tư liệu và chốt các cảnh theo nhiệm vụ. Ghi cảnh mở giúp hiểu đang xem gì, cảnh thao tác hoặc chi tiết làm rõ ý chính, và cảnh kết cho thấy kết quả. Chọn thứ tự theo mục tiêu. Bản hướng dẫn giữ thứ tự bước. Bản giới thiệu sản phẩm đưa cảnh nhận diện lên sớm.
2. Dựng bản nháp để kiểm câu chuyện. Ở một chỗ có hai góc của cùng một hành động, thử phương án cắt theo ý hoặc hết động tác và phương án đổi góc trong lúc động tác đang diễn ra. Giữ phần còn lại quanh hai bản giống nhau. Nếu tư liệu chỉ có một góc, thử giữ cảnh lâu hơn hoặc cắt sang một chi tiết có liên quan. Ghi lý do chọn phương án và mốc cắt.
3. Đặt chữ theo thao tác và thông tin. Tua ngay trước, ngay sau và tại chỗ đổi bước. Kiểm nhãn cũ đã tắt, tên hoặc số liệu khớp nội dung, dấu tiếng Việt đủ và chữ không che tay, mặt hoặc nhãn sản phẩm. Xem ở kích thước điện thoại để kiểm độ đọc.
4. Nếu có lời hoặc tiếng hiện trường, kiểm nó cùng hình. Khi thử L-cut, giữ nguyên hình rồi chỉ thay điểm đổi tiếng. Nếu có nhạc, nghe chỗ lời bắt đầu, kết thúc và nghỉ ngắn để kiểm nhạc không lấn lời. Ghi phạm vi đã nghe hoặc lý do chưa kiểm.
5. Xuất bản xem trước cục bộ. Phát hết một lượt ở tốc độ thường rồi quay lại đoạn nối cảnh, đổi nhãn và đổi mức tiếng. Ghi mốc timeline, vấn đề và kết quả kiểm sau khi chỉnh. Dừng ở bản xem trước để Dũng xem.

## Đầu ra của mỗi lượt

Antigravity lưu ở `studio/knowledge/validation/<MA_BAI>/antigravity/`. Codex lưu ở `studio/knowledge/validation/<MA_BAI>/codex/`. Mỗi thư mục có:

- `preview-v1.mp4` và bản mới có số phiên bản nếu chỉnh tiếp.
- Timeline chỉnh được theo công cụ đang dùng, hoặc `bang-diem-cat.csv` có `shot`, `tep_nguon`, `source_in`, `source_out`, `timeline_in`, `timeline_out` và `muc_dich` để dựng lại. Ghi đơn vị thời gian và fps dùng trong bảng.
- `nhat-ky-dung.md` gồm brief đã dùng, nguồn, thông số xuất, một quyết định so hai cách dựng và bảng kiểm có mốc. Ghi rõ kết quả `đạt`, `cần sửa` hoặc `chưa kiểm` và dẫn tới phiên bản preview đã xem.

## Cùng một bảng kiểm cho hai lượt

| Mục kiểm | Bằng chứng cần ghi |
| --- | --- |
| Câu chuyện | Mốc người xem nhận ra đối tượng hoặc mục tiêu. Mốc chi tiết chứng minh ý chính và mốc thấy kết quả. |
| Nối cảnh | Một mốc thử hai cách cắt, lý do chọn và mô tả hướng tay, vị trí chủ thể hoặc độ liền hành động ở hai phía. |
| Chữ | Một mốc đổi nhãn và một mốc chữ khó đọc nhất. Ghi lỗi sai chữ, nhầm bước hoặc che chi tiết nếu có. |
| Tiếng | Mốc lời, tiếng hiện trường hoặc nhạc đổi mức. Ghi phần đã nghe và độ liền ở mốc cắt. Với tư liệu câm, ghi bài thử chỉ so phần hình. |
| Bản xuất | Thời lượng, tỷ lệ, fps thực tế và phạm vi đã phát kiểm. Đánh dấu các cảnh sai thứ tự, mất lời hoặc chữ sai vì chúng làm thay đổi thông tin người xem nhận được. |

Khi đã có cả hai bản, mở cùng kích thước mô phỏng điện thoại, cùng âm lượng và so bằng các mốc trong bảng. Ghi quyết định nào hữu ích cho dự án sau và trường hợp nào cần loại bỏ. Để người xem chọn theo tiêu chí đã chốt và ghi nhận xét cụ thể.

## Lệnh giao bài có thể sao chép

Thay các giá trị trong ngoặc nhọn bằng thông tin của đợt thử rồi gửi cho Antigravity:

```text
Dùng workspace C:/Users/Admin/HDRE AI/AI Video Stuido.
Đọc AGENTS.md và studio/knowledge/methods/2026-11-28-bai-dung-thu-antigravity-codex-v1.md.
MA_BAI = <tên-thư-mục-đợt-thử>
FOOTAGE_DIR = <đường dẫn thư mục footage gốc của Dũng>
MUC_TIEU = <điều người xem cần hiểu hoặc làm>
CHU_BAT_BUOC = <tên, số liệu, nội dung chữ đã xác nhận hoặc không có>
Làm lượt Antigravity theo bài thử. Giữ nguyên tư liệu gốc, làm bản xem trước cục bộ và lưu đúng thư mục antigravity cùng timeline hoặc bảng điểm cắt và nhật ký. Báo đường dẫn preview và mốc so hai cách dựng. Dừng ở bản xem trước.
```

Khi chuyển sang Codex, gửi cùng các giá trị đã chốt, kèm đường dẫn bản xem trước và nhật ký Antigravity để so sau khi Codex có bản của mình.

[Bài học về điểm cắt và nhãn chữ](../lessons/2026-11-28-diem-cat-va-nhan-chu-da-chu-de-v1.md) · [Bài học dựng video đa chủ đề](../lessons/2026-11-28-dung-video-da-chu-de-theo-vai-tro-v1.md)
