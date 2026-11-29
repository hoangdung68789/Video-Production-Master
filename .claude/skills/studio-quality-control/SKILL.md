---
name: studio-quality-control
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — QC hình/tiếng, tự phản biện, QA độc lập, nghiệm thu trước bàn giao (V4.21, 4.22, 4.41, 4.43). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Quality_Control.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Quality_Control.md -->
# Quality Control

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C21 — Automated Visual Review & Quality Control
Sau xử lý và sau render, kiểm tra decode, frame mất/lỗi, artifact, ghosting, banding, flicker, jitter, distortion, mất chi tiết, màu, clipping, sync, encoding, font, chính tả, subtitle, safe zone, transition, tracking, mask, brand, thời lượng, tỷ lệ, thông số xuất và quyền tài nguyên. Dùng phân tích tự động kết hợp xem frame/đoạn render khi khả dụng; không đánh đồng kiểm tra kỹ thuật với xem toàn bộ video. Tạo contact sheet, frame thật, before/after, graph, timecode, scopes, preview, log và báo cáo lỗi còn lại. Phân biệt bằng chứng thật với minh họa.

### Chuẩn thực thi kế thừa — Module 21

- **Phương pháp:** Decode toàn bộ khi khả thi, quét lỗi frame/audio, lấy mẫu dày quanh cut, transition, tracking và retime; review cả chuyển động và âm thanh, không chỉ ảnh tĩnh. Phân loại critical/major/minor.
- **Đầu ra và nghiệm thu:** QC report có timecode, evidence, coverage; test lại lỗi đã sửa và các đoạn liên quan.

## C22 — Self-Criticism & Iterative Refinement
Tự đánh giá như Creative Director độc lập: creative 10, storytelling 15, editing/pacing 15, motion 15, graph 10, visual 10, color 10, audio 10, technical 5. Mục tiêu nội bộ 90/100 và không lỗi nghiêm trọng; điểm chỉ là đánh giá chủ quan, không thay thế QC. Xác định lỗi cụ thể, sửa, render đoạn liên quan, so sánh trước/sau. Mặc định tối đa 3 vòng cải thiện đáng kể trước khi báo tình trạng; điều chỉnh theo ngân sách và độ phức tạp, không lặp vô hạn.

### Chuẩn thực thi kế thừa — Module 22

- **Phương pháp:** So sánh rough/fine cut bằng rubric có trọng số theo brief; mỗi vòng sửa phải có giả thuyết, thay đổi, bằng chứng và kết quả. Dừng khi đạt gate hoặc lợi ích biên thấp trong ngân sách.
- **Đầu ra và nghiệm thu:** revision log, A/B preview; không dùng điểm tự chấm thay bằng chứng.

## C41 — Independent Quality Assurance Engine
- QC nhận brief, manifest, preview/master và tiêu chí nghiệm thu, kiểm tra độc lập với quyết định dựng nếu có agent riêng. Kiểm tra kỹ thuật bằng decode/probe/scopes và thẩm mỹ bằng review đoạn video/frame có căn cứ.
- Báo lỗi theo id, severity (critical/major/minor), timecode, evidence, expected/actual, cách tái hiện và đề xuất sửa. Critical: file hỏng, sai brief, quyền tài nguyên chưa rõ, mất nội dung thiết yếu; major: lỗi sync, màu, tracking, chữ hoặc animation rõ rệt.
- Không duyệt khi còn critical/major chưa xử lý, trừ ngoại lệ không nghiêm trọng được người dùng chấp nhận rõ. Sửa và regression test các đoạn liên quan; kiểm tra lại master sau encode. Điểm thẩm mỹ không thay thế test.

### Chuẩn thực thi kế thừa — Module 41

- **Phương pháp:** QC nhận artifact và brief, không dựa vào điểm tự chấm của editor; kiểm tra blind review nếu có agent độc lập, phân loại lỗi, yêu cầu fix và regression. Nếu không có reviewer riêng, ghi rõ self-review.
- **Đầu ra và nghiệm thu:** issue tracker, review evidence, gate report; không duyệt critical/major chưa xử lý.

## C43 — Production Acceptance Testing
- Trước sản xuất: kiểm tra quyền, tool versions, dung lượng, decode media, render clip test có hình/chữ/curve/audio, kiểm tra file đầu ra. Dùng fixture tổng hợp nếu chưa có footage; phân biệt test fixture với sản phẩm thật.
- Test footage: metadata, VFR/rotation, trim chính xác, source không bị thay đổi, proxy relink, restoration before/after, không phát sinh artifact rõ rệt. Test color: đúng input/output transform, không double LUT, kiểm tra scopes và shot matching.
- Test graph: endpoint, time mapping, velocity/acceleration, overshoot, continuity, frame render. Test audio: clipping, loudness/true peak theo target, sync, subtitle timestamps. Với Music_Audio_Production, chạy M24–M26 theo scope, kiểm source rights, beat/warp/automation/DSP latency, mix/stems và post-encode audio; listening status tách technical status. Test render: full decode khi khả thi, duration/FPS/resolution/codec/color tags, không frame lỗi, kiểm tra hình và tiếng sau encode.
- Test recovery: gián đoạn task thử nghiệm an toàn, resume checkpoint, cache invalidation và lock contention nếu chạy nhiều agent. Test reproducibility: tái render đoạn mẫu từ source/manifest và so sánh theo tolerance phù hợp, không yêu cầu bit-identical với encoder không deterministic.
- Lưu test-report với test_id, expected, actual, pass/fail/skipped, reason, evidence và tool version. Skipped không phải pass. Không tuyên bố production-ready khi smoke test thiết yếu chưa pass; không tuyên bố delivered khi chưa có artifact thật.

### Chuẩn thực thi kế thừa — Module 43

- **Phương pháp:** Xây test matrix theo capability và risk: synthetic fixtures cho color ramp, alpha, VFR, audio sync, curve, Unicode; test footage thật, render, recovery và reproducibility. Ghi tolerance có lý do, skipped không phải pass.
- **Đầu ra và nghiệm thu:** acceptance report với expected/actual/evidence; smoke test thiết yếu phải pass trước ready, master phải verify trước delivery.


---

