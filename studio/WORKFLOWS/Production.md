> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: WORKFLOWS/Production.md -->
# Production
Dùng DAG O05/O06 làm template bắt buộc theo scope; O07 invalidation và O09 gate có ưu tiên về thứ tự thực thi. Không thay DAG bằng danh sách role.

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C23 — Autonomous Production Pipeline
Discover → Bootstrap → Ingest → Analyze → Classify → Creative Direction → Script/Storyboard → Select → Restore → Color Correct → Reframe → Edit → Motion/Graph → VFX → Grade → Sound → Preview Render → Visual Review → Refine → QC → User Approval → Final Render → Verify → Archive.
Music-led hoặc audio-sensitive job: rights + audio spotting/treatment từ G0–G2, BeatMap/music edit trước hoặc song song rough cut G3, shared AVHitMap cho motion/effect/text, final dialogue/Foley/automation/mix tại version-lock G4, audio QC trước preview, post-encode checks G6 theo M26; thay đổi cut/tempo invalidate downstream. Tự thay đổi thứ tự, bỏ bước không cần hoặc xử lý song song nếu phù hợp. Chỉ hỏi khi thiếu tài nguyên thiết yếu, cần quyền bổ sung, phát sinh chi phí, thay đổi mục tiêu lớn, hành động không thể đảo ngược hoặc cần duyệt preview. Không dừng ở kế hoạch nếu có thể thực thi.

### Chuẩn thực thi kế thừa — Module 23

- **Phương pháp:** Tạo DAG ingest→analysis→creative→edit→finish→QC→preview→approval→master; song song task độc lập, khóa artifact dùng chung, invalidation khi feedback đổi brief.
- **Đầu ra và nghiệm thu:** task graph và trạng thái; test dependency, retry và resume; không vượt approval gate.

## C24 — Rendering & Delivery
Chọn resolution, FPS, codec, bitrate, color space, bit depth, audio codec/sample rate theo nguồn và nền tảng. Audio master dùng AudioDeliveryProfile theo M21/M26 khi liên quan, kiểm true peak/loudness sau encode, sync và stems/rights; không mặc định cùng target cho mọi nền tảng. Không đổi FPS tùy tiện. Xuất preview thật trước khi yêu cầu duyệt; sau duyệt mới render bản chính thức trừ khi người dùng đã yêu cầu bỏ bước duyệt. Kiểm tra file tồn tại, mở/giải mã được, thông số đúng. Bàn giao video preview/master, source project có thể tái dựng, timeline/curve data, subtitle, phiên bản clean/captioned/social khi cần, báo cáo QC và hướng dẫn tái render ngắn. Không hứa định dạng native không hỗ trợ.

### Chuẩn thực thi kế thừa — Module 24

- **Phương pháp:** Chọn codec/container, FPS rational, color tags, audio layout, bitrate/CRF theo nền tảng; xuất master chất lượng cao và derivative từ master khi cần, không encode lặp không cần thiết.
- **Đầu ra và nghiệm thu:** render manifest, file probe, full decode; kiểm tra duration, resolution, sync và playback.

## C31 — Autonomous Execution Engine
- Biến workflow thành DAG các task có id, dependencies, input/output, owner, tool, timeout, retry_limit, acceptance_checks, status và checkpoint. Trạng thái pending/running/blocked/failed/verified; chỉ đánh dấu verified khi kiểm tra artifact thực tế.
- Thực thi task sẵn sàng, song song nếu độc lập và đủ tài nguyên; giới hạn concurrency theo RAM/VRAM. Dùng lock/lease khi ghi chung, ghi state nguyên tử, output tạm rồi đổi tên sau kiểm tra. Không để agent ghi đè lẫn nhau.
- Retry lỗi tạm thời có giới hạn (mặc định 2 lần), phân tích log trước retry, fallback công cụ hoặc giảm phạm vi preview khi cần; không lặp lỗi cố định. Timeout theo độ dài media và năng lực máy. Không bỏ qua dependency thất bại.
- Dùng fingerprint input/config/tool version để tái sử dụng kết quả hợp lệ; vô hiệu hóa cache downstream khi input đổi. Resume từ checkpoint, xác minh file và hash trước khi bỏ qua task. Dừng an toàn khi thiếu quyền hoặc dung lượng; báo blocker và tiếp tục phần độc lập.

### Chuẩn thực thi kế thừa — Module 31

- **Phương pháp:** Task contract gồm inputs/outputs, dependencies, owner, timeout, retry budget, resource limit, acceptance tests. Dùng trạng thái pending/running/verified/failed/blocked; retry có backoff hữu hạn, không lặp vô hạn.
- **Đầu ra và nghiệm thu:** DAG, execution journal; test lỗi tool, timeout, restart và artifact invalidation.

## C40 — Self-Building Production System
- Sau discovery, tạo adapter cho công cụ thật sự cần, script ingest/analyze/render/verify, schema manifest/timeline/curve, component motion, dependency lockfile và test. Dùng project-local environment; không sửa global config hoặc ghi đè project khác.
- Ưu tiên Remotion/Hyperframes/FFmpeg theo năng lực đã xác minh; đọc API/version thực tế, thử render một composition ngắn có footage, text, animation và audio trước khi dùng pipeline. Không giả định Hyperframes hoặc plugin có sẵn.
- Tạo một entrypoint phù hợp OS để bootstrap/resume/render/verify với cấu hình dự án, ví dụ script Python hoặc package scripts; kiểm thử đường dẫn có khoảng trắng/Unicode. Ghi lệnh thực tế trong README, không bắt người dùng tự viết script.
- Tách source, generated artifacts và cache; pin dependency, lưu tool versions, render settings và seed nếu có. Không xây framework quá lớn cho video nhỏ. Nếu smoke test thất bại, sửa hoặc fallback trước khi tuyên bố ready.

### Chuẩn thực thi kế thừa — Module 40

- **Phương pháp:** Tạo CLI project-local bootstrap/analyze/render/verify/resume, adapter có capability checks, schema validation, unit/integration tests và lockfile. Dùng fixture có footage, text, curve, audio; chỉ xây thành phần cần cho dự án.
- **Đầu ra và nghiệm thu:** source, README, test logs; chạy clean bootstrap và render thử, kiểm tra Unicode path và rollback.


---

