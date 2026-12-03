# TC-20261203-02 — Báo cáo P1 (READY_FOR_OWNER_REVIEW, chưa commit)

Duyệt: Dũng "Duyệt, làm P1" (03/12/2026, transcript phiên 9edce9d9). Sao lưu trước khi sửa: `backup/` + `SHA256SUMS`.

## Cỡ file chỉ dẫn (ký tự, đo bằng Python len)
| File | Trước | Sau | Trần |
|---|---|---|---|
| CLAUDE.md | 6.172 | 929 | 3.000 |
| studio/THE_LUAT.md (mới) | — | 2.231 | 3.000 |
| .claude/skills/video-studio/SKILL.md | 13.912 | 5.542 | 6.000 |
| .claude/skills/luat-bat-buoc/SKILL.md | 5.724 | 5.825 | (chỉ sửa đường dẫn) |
| hoang-dung-bds-video-doc/SKILL.md | 20.697 | 4.931 (+7 file `phan/`) | 8.000 |
| HO_SO_KIEN_THUC.md | 10.983 | **9.237** | 8.000 — **lệch** |
| studio/knowledge/mau/HANDOFF.md (mới) | — | 880 | 1.500 |
| Gói SessionStart thật (startup / resume) | trần cũ 9.500 | 4.947 / 5.999 | 6.000 |

## Đã làm
- CLAUDE.md nạp `@studio/os/01_CORE.md` + `@studio/THE_LUAT.md`; bỏ nạp HO_SO mỗi phiên. Dữ kiện cũ chuyển nguyên văn sang `studio/HUONG_DAN_HE_THONG.md`.
- Router video-studio gọn; 0 đường dẫn chết (`loi-da-gap.md`, `media/KICH_BAN_ban4_goc.md`, `media/TIEN_DO_21-11_goc.md` → archive). Bảng công cụ, runtime → `studio/knowledge/CONG_CU.md`.
- luat-bat-buoc: `chan_gui.py` (không tồn tại) → `hook_luat.py chan`; MEMORY → Preference.
- Skill BĐS tách nguyên văn §1–§7 sang `phan/` (ghép lại khớp từng byte với bản gốc); §8 + "Chưa biết" giữ ở file chính; mục lục theo vai.
- HO_SO: 41 dòng K giữ nguyên văn; vòng học → `references/vong-hoc-va-nguon-tin-cay.md`; bảng mã vai → THE_LUAT.
- hook_luat: `nhac` bỏ qua câu hỏi hệ thống (claude.md, skill, hợp đồng…); `agent` chèn THE_LUAT + đúng dòng K của vai R có trong lời giao.
- notebook.py: gói ≤6.000, co dòng Preference để giữ đủ mọi #id, ẩn 4 việc dở `UNVERIFIED_LEGACY` (job 122.1C), chèn thẻ HANDOFF mới nhất `studio/projects/*/HANDOFF.md`; Stop nhắc cập nhật thẻ 1 lần khi có việc mới ghi sổ sau thẻ.
- Preference trùng: đóng #38 (trùng #61), #39 và #62 (gộp vào #40) bằng `notebook.py close` (API có sẵn, không sửa DB tay). Còn 27 Preference.

## Kiểm thử (chạy thật 03/12/2026)
- verify_studio_os verify: PASS 5/0/0. bootstrap: PASS 2/0/1 (WARN chủ ý: import thêm THE_LUAT).
- studio.py smoke: exit 0, `runtime_gate_unittest` OK. test_notebook 23/23 (thêm 1 test TC-0302). Antigravity 12/12. test_studio_os_guard 17/17.
- knowledge.parse_lessons: 41 dòng K.
- Hook: 4 câu thử `nhac` đúng (câu hỏi hệ thống/"Duyệt, làm P1" không nhắc; "chữ hook khó đọc", "đổi màu phụ đề" có nhắc). `agent` với "R14" chèn 13 dòng K, mọi dòng có R14.
- Đối chiếu nội dung: skill BĐS 212/212 dòng nguyên văn. Dòng còn lại của CLAUDE.md, router, HO_SO là bản viết gọn; bản gốc nằm nguyên trong `backup/`.

## Lệch khỏi hợp đồng, cần Dũng biết
1. HO_SO 9.237 > 8.000: phần còn lại là 41 dòng K (không được đổi chữ) và K37–K41 (thuộc TC-20261203-01, chưa duyệt).
2. Canary 10 câu trước P1 chưa chạy (chạy `claude -p` ghi bẩn sổ owner_requests, lỗi #99). Đề nghị Dũng chạy ở phiên mới.
3. Canary cũ `studio/state/activation/MIG-20261129-02/canary_static.py` C1 nay FAIL vì nó đòi CLAUDE.md nạp HO_SO. Đây là bằng chứng kích hoạt cũ, không sửa.
4. `studio/scripts/studio_os_guard.py` (của Codex, chưa track git) chỉ băm `SKILL.md` chính, không băm file `phan/`. Giao Codex thêm ở P2.
5. Preference #47, #52, #59 còn mô tả cơ chế cũ ("hook chèn hồ sơ vào prompt"). Không nằm trong hợp đồng, chưa đóng.
