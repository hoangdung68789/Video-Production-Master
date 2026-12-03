## Host mapping — Google Antigravity

- Xác minh surface App/IDE/CLI, workspace folder/repo root và model/effort/tool permissions thực. Tài liệu hiện hành mô tả `AGENTS.md`, `GEMINI.md` và `.agents/rules/*.md`; chọn một bootstrap AGENTS.md dùng chung nếu cùng Codex, không nhân đôi core vào GEMINI.md hay rules. Audit rules global/parent, workspace `.agents/`, legacy `.agent/`, workflows/skills/plugins/hooks, conflicts, schema/trigger/size limit. Một số bản cũ khác đường dẫn; chỉ dùng path host thực hỗ trợ. Không sửa global config, không cài extension/plugin/MCP nếu chưa duyệt.
- Skills theo task dùng `SKILL.md` ở route host xác minh (tài liệu hiện hành nêu `.agents/skills/`); nếu host cũ dùng workflows thì audit/migrate có approval; không tự chuyển toàn bộ hoặc tạo rule cạnh tranh. Dùng planning/review artifacts nếu surface hỗ trợ, nhưng artifact plan phải liên kết Task Contract/approval thật, không coi UI tự hiển thị plan là OWNER approval. Không dùng chế độ tự duyệt toàn bộ hoặc vượt quyền.
- Model điều hành do OWNER chọn, reasoning cao nhất phù hợp và có thật; Production/Engineering, Independent Reviewer là chức năng, không giả Gemini/Claude/Codex model IDs. Nếu subagents/dynamic workflows thực hỗ trợ, route scoped tasks và staging theo lease; không coi workflow script chạy song song là bảo đảm role chuyên sâu. Nếu thiếu capability, báo gap và dùng invocation tách riêng nếu được.
- Tài liệu hooks mô tả SessionStart, PreInvocation, PostInvocation, PreToolUse, PostToolUse, Stop trên các surface liên quan; kiểm event/schema/deny behavior thực trước cài. Không giả có PreCompact/PostCompact native nếu không chứng minh được. Dùng continuous checkpoint, trước operation quan trọng, trước compact/switch thủ công nếu khả thi, và recovery tại invocation/session start; thử compact thực và negative tests. Chỉ claim enforcement trên route đã kiểm. Browser research phải có nguồn/permission; không upload footage lên web không duyệt, không tự điều khiển editor ngoài scope.
- Antigravity có thể điều hành một job độc lập nếu OWNER giao, hoặc thực thi/audit theo contract của host khác. Không tạo CEO thứ hai. Khi dựng video không dùng artifact UI đẹp hoặc screenshot tham chiếu để thay cho media render thực tế; phải có preview, timeline evidence, critique và revision diff. Không tự mặc định style AI, caption, transition hay template.

Nguồn kỹ thuật host (đọc lại khi triển khai):
- https://antigravity.google/docs/learn/prompting
- https://antigravity.google/docs/rules/
- https://antigravity.google/docs/hooks
- https://antigravity.google/docs/ide/workflows/
- https://antigravity.google/docs/migration/workflows-to-skills
- https://antigravity.google/docs/dynamic-workflows/
