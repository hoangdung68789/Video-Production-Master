---
name: studio-os-codex
description: "Vận hành Video Production Master Studio OS từ Codex trong workspace này: truy xuất canonical, trạng thái task, chuyên môn, checkpoint và recovery. Không điều khiển hoặc cấu hình Claude/Antigravity."
---

# Studio OS qua Codex

Đây là adapter hướng dẫn theo host, không phải canonical khác. Đọc [điểm vào Codex](../../STUDIO_CODEX.md). Skill này được hook Codex định tuyến bằng đường dẫn; không đăng ký vào `.agents/skills.json` hoặc catalog của host khác.

1. Đọc thật `studio/os/01_CORE.md`; dùng `studio/os/00_INDEX.md` để nạp module theo loại nhiệm vụ. Kiểm tra `python -B -X utf8 .codex/studio/codex_adapter.py context` và `prefs`; các lệnh này không khởi tạo schema hoặc ghi store.
2. Dùng cùng `studio/state/ledger/studio.db`. Trạng thái task nằm riêng trong `codex_events` và `codex_leases`; không ghi bảng `events`/`leases` chung. Không gọi `notebook.py checkpoint/render/recover` để xử lý phiên Codex: những lệnh đó dùng checkpoint toàn cục và có thể tác động host khác. Dùng adapter Codex.
3. Phân loại QUESTION/PROPOSAL/READ_ONLY_ANALYSIS/SYSTEM_CHANGE/NEW_PRODUCTION/TARGETED_REVISION… theo canonical. Quyền hiện tại của addon P0 chỉ có state Codex và bảo trì `.codex` đúng scope; không tự cấp permit sản xuất. Native sandbox và phê duyệt OWNER vẫn áp dụng.
4. Theo nhiệm vụ, nạp D01 Academy/knowledge/context; D02 tài nguyên/creative; D03 workflow/approval/QC; D04 footage/restoration; D05 timeline; D06 post; D07 speech/rhythm. Lấy hồ sơ thực bằng `codex_adapter.py role Rxx`, đọc thẻ và learning unit được tham chiếu. `UNASSESSED` không phải đã thành thạo. Role packet có mục reference_lessons dành cho kiến thức OWNER đã duyệt tham khảo có điều kiện (ví dụ K37–K41). Đọc scope, điều kiện và tiêu chí soát mắt ở ref trước khi đề xuất; REFERENCE_ONLY/NOT_TESTED không là bài học production đã kiểm chứng hoặc competency.
5. `.claude/skills/video-studio/SKILL.md` và skill con là nguồn tham khảo dùng chung, chỉ đọc. Kiến thức `hoang-dung-bds-video-doc` áp đúng phạm vi video BĐS/brief và quyết định OWNER; không nâng style BĐS thành mặc định của mọi thể loại. Pinterest là nguồn chính nghiên cứu thị giác; kiểm cơ chế/thông số bằng nguồn chính thức.
6. Lập phương án từ footage thật: quan sát, suy luận, đề xuất phải tách biệt. Chọn cut/shot, chữ, motion, màu, nhạc và sự im lặng theo thông điệp, điều kiện footage và trade-off. Không mặc định mọi video có hook/CTA/beat cut/glow hoặc một ngưỡng cắt khoảng lặng. Không dựng mẫu ngoài permit.
7. Khi có task được giao, bind đúng task/session, ghi objective, in_progress, quyết định có nguồn và next_action. Checkpoint sau thay đổi quan trọng và trước compact. Sau resume/compact/handoff: đọc checkpoint, events mới hơn, kiểm hash/lease rồi verify-recovery; không dùng ack làm approval.
8. Handoff dùng adapter với fencing token; reviewer đọc snapshot riêng và không sửa candidate. Không tự spawn agent chỉ vì có nhiều role; tuân thủ quyền delegation thực tế của phiên. Không sửa job do host khác sở hữu.
9. Trước gửi ảnh/video của job, dùng `codex_adapter.py verify-preview PATH` để kiểm trạng thái máy kiểm hiện hữu và độ mới. PASS của bước này chỉ là kiểm cấu trúc/freshness, không chứng nhận thẩm mỹ, nghe audio hoặc nghiệm thu. Kiểm actual frames, chuyển động, audio và scope diff theo khả năng thật.
10. Bài học mới chỉ là đề xuất có nguồn/bằng chứng trong task Codex. Việc promote vào tri thức dùng chung, thay registry hay nâng competency cần quy trình và phạm vi riêng. Không sửa canonical, `.claude`, `.agents`, AGENTS/CLAUDE/GEMINI/MEMORY, runtime chung hoặc dữ liệu AI khác.


11. Với job video: tuân mục "Lộ trình bắt buộc cho job video Codex" trong .codex/STUDIO_CODEX.md. Dùng studio/scripts/studio_os_guard.py compile/check/run để nạp R01–R28 và kiểm evidence/handoff trước đường render tích hợp. Vai được xét theo công việc, không biến thành 28 agent hoặc 28 output giả. Không được bỏ qua tri thức đã học để dùng template tự đặt; đọc policy OWNER-VIDEO-STYLE-20261201. Trước gửi candidate, check phase delivery ngoài verify-preview; thiếu role packet, nguồn bố cục, baseline locks hoặc QC thì dừng đường render/bàn giao được tích hợp.

