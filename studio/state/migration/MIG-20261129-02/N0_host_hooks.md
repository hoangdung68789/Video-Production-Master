# N0 — kiểm hook trên host thật (29/11/2026)

Claude Code CLI `C:\Users\Admin\.local\bin\claude.exe`, model fixture claude-haiku-5-5.
Fixture: scratchpad `n0fix/.claude/settings.json` (hook ghi payload ra `n0tools/hooks.log`).

| Hook | Kết quả | Bằng chứng |
|---|---|---|
| SessionStart (startup) | chạy, payload có `source` | hooks.log, phiên fixture 0fe1bd00…, 35d7970b… |
| UserPromptSubmit, Stop, SessionEnd | chạy | hooks.log |
| PreCompact manual + exit 2 | **chặn được nén**: host in "Compaction blocked by PreCompact hook: … N0 probe: chan compaction"; PostCompact không chạy | `claude -p "/compact" --resume 0fe1bd00…` |
| SubagentStart / SubagentStop | chạy | hooks.log, phiên 35d7970b… |
| PreCompact auto (app desktop, phiên chính 00010d14…) | chạy: tạo checkpoint #3 trigger `pre-compact:auto` | studio.db checkpoint #3 |
| SessionStart source=compact (phiên chính) | chạy: chèn gói khôi phục 13 bước vào ngữ cảnh | ngữ cảnh phiên sau nén |
| PostCompact (phiên chính) | chạy: đặt RECOVERY_REQUIRED "PostCompact trigger=auto" | `notebook.py state` |
| Cổng host_guard | chặn ghi khi RECOVERY_REQUIRED; mở sau `verify-recovery` → RECOVERY_VERIFIED #3 | phiên chính |

Không có `studio/state/ledger/notebook_errors.log` → hook sổ phiên không lỗi.

## Chưa kiểm được (không được tuyên bố)
- PreCompact **auto** trả exit 2 có chặn được nén tự động không: chưa thử (phải lấp đầy ngữ cảnh). Binary 2.1.330 có chuỗi "Reactive compact runs despite a PreCompact hook's block" → nén reactive có thể bỏ qua lệnh chặn. Vì vậy chốt chặn thật là PostCompact + SessionStart(compact) + cổng host_guard, không phải PreCompact.
- Payload đầy đủ của SubagentStart (log fixture cắt 600 ký tự); notebook.py đọc `agent_type`/`agent_id` bằng `.get`, thiếu thì ghi "?".

Giới hạn đã gặp: host_guard chặn nhầm lệnh đọc có chữ `sqlite3` cạnh đường dẫn `state/ledger` (so khớp chuỗi) → đọc store qua `notebook.py state/render`.
