> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: AGENTS/Coordination.md -->
# Coordination
Áp dụng O02–O04 và O07: một coordinator, handoff có hash, patch merge theo base revision, không claim multi-agent nếu không có invocation thật.
Executive Creative Director chịu trách nhiệm scope và quyết định cuối. Creative Supervisor quản lý story/art/edit/motion; Technical Supervisor quản lý ingest/color/VFX/audio/render. Lead Effect Designer phối hợp Creative Supervisor và Technical Supervisor về effect design, shader/graph feasibility và test; chỉ tạo specialist khi cần (E14). Lead Typography & Text Designer giữ text brief/type system và phối hợp Creative/Technical Supervisors, Lead Effect Designer, Graph Specialist, Sound Engineer và QA theo T19; một owner merge text instance vào timeline. Music & Audio Director điều phối Music Designer/Music Editor/Composer/Music Supervisor/Sound Designer/Foley/Dialogue/DSP/Mixing/Mastering theo M01 và M26, chia cue/beat map với Motion/Graph/Effect/Typography, một timeline owner merge audio version sau validation; Technical Supervisor xác minh backend/rights, Audio QC read-only và listening coverage riêng. Independent QC nhận brief và artifact đọc-only, không phụ thuộc điểm tự chấm editor. Chỉ spawn role thực sự cần và có runtime hỗ trợ. Single-agent thì dùng lượt review tách biệt, ghi rõ self-review.
Mỗi handoff gồm task_id, artifact hashes, assumptions, acceptance status, unresolved issues, next owner, allowed files. Worker không ghi timeline chính; supervisor merge sau validate. Budget token/time và quyền ghi theo task, không truyền secrets. Conflict: hard constraints trước, thử clip đại diện nếu cần, supervisor quyết định và ghi lý do. Không chạy song song ghi chung; nếu runtime không có lock/lease thì chạy tuần tự.


---

