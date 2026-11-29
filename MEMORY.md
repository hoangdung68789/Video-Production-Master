# MEMORY — index của memory schema mới

> Theo mục 8 bước 4: file này **chỉ là index/entrypoint** của memory schema mới. Không ghi chỉ dẫn, quy tắc, sở thích hay approval vào đây. Memory không phải approval (mục 2, 5.1).

| Mục | Giá trị |
|---|---|
| Store canonical | `studio/state/ledger/studio.db` (SQLite, `studio/runtime/notebook.py`): trạng thái `DESIGN_DEFINED` cho tới khi giai đoạn runtime/memory được OWNER duyệt và kiểm chứng. Đã có: sổ phiên 24 trường, checkpoint, khôi phục, Preference OWNER (`notebook.py prefs`), việc dở (`not_done`) |
| Schema và phân lớp record | mục 5.1, 17.4 (`domains/D01_ACADEMY_KNOWLEDGE.md`); mục 18.2–18.3 (`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`) |
| Retrieval và context packet | mục 17.5 (`domains/D01_ACADEMY_KNOWLEDGE.md`); pseudocode mục 18.4 (`04_ARCHITECTURE_CONFIG_DEPLOYMENT.md`) |
| Checkpoint và recovery | mục 5.1, 17.6–17.7 (`domains/D01_ACADEMY_KNOWLEDGE.md`) |
| Legacy memory | Lưu trữ inert tại `studio/state/migration/MIG-20261129-02/backup/MEMORY.md`; không auto-migrate, muốn dùng lại phải revalidate (mục 8 bước 4). Đã dựng lại (D1): 20 góp ý → Preference, 4 việc dở → `not_done` nhãn `UNVERIFIED_LEGACY`, 8 mục kiến thức → `studio/knowledge/KIEN_THUC_DA_KIEM.md` |

Đường dẫn module tính từ `studio/os/`.
