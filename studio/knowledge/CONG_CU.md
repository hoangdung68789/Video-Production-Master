# Công cụ và capability (chuyển nguyên văn từ skill video-studio, TC-20261203-02)

## Capability đã kiểm (xem `studio/core/capabilities.json`, `studio/state/smoke_report.json`)
Chỉ dựa trên file trên; tính năng chưa có test riêng thì coi là chưa READY. READY từ 28/11/2026: Remotion (doctor render thật 30 khung), `toolkit_npm`, `yt_dlp`, `hyperframes_cli` (mới có CLI). UNTESTED: HyperFrames render, Blender, Premiere/AE/Resolve, LISTEN_REVIEW (Claude không nghe được audio — chỉ đo số liệu).

## Bộ công cụ & repo (tự chọn khi lập kế hoạch G05/G06; cài 28/11/2026)
Router tự chọn công cụ theo bảng dưới, ghi lý do vào kế hoạch. Công cụ không READY trong `capabilities.json` → phải chạy thử nhỏ (G07) trước khi dùng cho job, ghi bằng chứng. Thư viện JS: `toolkit/node_modules` (chạy lệnh từ `toolkit/`, xem `toolkit/README.md`); repo: `repos/` (17 junction tới `HDRE AI\ClayLapis`/`tools` — sửa trong đó là sửa bản gốc).

| Việc | Công cụ ưu tiên | Trạng thái |
|---|---|---|
| Cắt, ghép, màu, âm thanh, xuất master | FFmpeg | READY |
| Chữ động, MG, title, caption dựng bằng code | Remotion (`toolkit/`) + GSAP / Anime.js / Motion | READY (Remotion); thư viện nạp được |
| MG/explainer viết bằng HTML | HyperFrames (`repos/hyperframes`, skill `hyperframes*`) | CLI có, render UNTESTED |
| Hoạt ảnh vector có sẵn | Lottie (`lottie-web`), Rive (`@rive-app/canvas`) — nhúng trong Remotion | nạp được, chưa dựng thử |
| Hoạt ảnh 2D theo code dạng scene | Motion Canvas (`toolkit/`, chạy qua Vite) | nạp qua bundler, chưa render thử |
| 3D, hạt, bản đồ 3D | three.js + React Three Fiber + Drei + Rapier + Postprocessing (trong Remotion `@remotion/three` khi cần) | nạp được, chưa dựng thử |
| Tối ưu SVG / sinh ảnh chữ từ JSX | SVGO, Satori | nạp được |
| Đọc/ghi video trong trình duyệt | Mediabunny; âm thanh web: Howler | nạp được |
| Tải video mẫu tham khảo | yt-dlp | READY |
| Chép lời theo từ, timecode | whisperX (`repos/whisperX`) | chưa cài vào Python — cài khi job cần |
| Xem video thành khung + transcript | claude-video (`repos/claude-video`, skill `watch`) | theo skill |
| Phân tích ngược video mẫu | rea-video (`repos/rea-video`), skill `reverse-engineer-anything` | chưa thử |
| Nhận diện bài hát trong video mẫu | seek-tune (`repos/seek-tune`) | chưa thử |
| Giọng đọc AI / nhân bản giọng | VoiceStudio (`repos/VoiceStudio`) | chưa thử |
| Quy trình sản xuất trọn gói (kịch bản → dựng) | OpenMontage (`repos/OpenMontage`) — tham khảo pipeline, không thay gate G01–G15 | chưa thử |
| 3D trong Blender | `repos/blender-skills` + MCP blender | UNTESTED |
| Nguyên tắc chuyển động, easing | `repos/motion-design-skill`, skill `motion`, `gsap-*` | tài liệu |
| Viết prompt cho AI tạo ảnh/video | `repos/prompt-master` (skill `prompt-master`) | tài liệu |
| Ý tưởng animation bằng code | `repos/awesome-opus5-5-videos` | tài liệu |
| Lấy nội dung web khó truy cập | `repos/Agent-Reach` | công cụ phụ |
| Không dùng cho dựng video | `agent-skills`, `CLI-Anything`, `replica-skill` (kỹ năng lập trình/clone app) | — |

## Để dành tới khi có job thật ("chỉ build khi cần")
Schema JSON (Asset/Timeline/Curve/Effect/Text*/Audio*), adapter, CLI ingest/analyze/preview/master, thư mục `effects/`, `typography/`, `audio/`, `projects/<id>/`. Tạo trong `studio/` khi job đầu tiên cần.

## Runtime và pipeline (chuyển nguyên văn từ router cũ, TC-20261203-02)

- **Runtime đã có (mục 10: ngoài sổ phiên, các phần còn lại `DESIGN_DEFINED`):** `studio/runtime/orchestrator.py` (`plan.json` → `status|run <task>`, receipt `state/receipts/`); ledger/permit `studio_runtime.py`; bridge `studio/runtime/bridge.py` (model/effort từ transcript host, duyệt `DUYỆT <gate> <mã>` do Dũng gõ); hook `host_guard.py`; sổ phiên và khôi phục `studio/runtime/notebook.py` (mục 17.6–17.7); hồ sơ vai, competency, gap, knowledge graph `studio/runtime/knowledge.py` (mục 5.5–5.6, 13.4; `role Rxx` lấy gói ngữ cảnh khi dispatch, coverage ở `studio/knowledge/pha2/COVERAGE.md`; mọi level đang `UNASSESSED`). Unit test PASS ≠ đã dựng video, ≠ host enforcement.
- **Pipeline tham khảo:** `studio/WORKFLOWS/Production.md`, `Professional_Execution_Example.md` (Tri thức; workflow ràng buộc là WF01–WF23 trong bộ canonical).
