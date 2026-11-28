# Toolkit (cài 28/11/2026)

- Thư viện npm: `toolkit/node_modules` (xem `package.json`). Cài với `--legacy-peer-deps` vì Motion Canvas cần vite 4/5.
- Motion Canvas chỉ chạy qua bundler (Vite/esbuild), không import trực tiếp bằng Node được.
- 20 repo GitHub: `../repos/` (17 junction tới `HDRE AI\ClayLapis` và `HDRE AI\tools\claude-video`, 3 clone: prompt-master, VoiceStudio, rea-video). Xóa junction không xóa repo gốc.
- Skill Remotion / GSAP / Motion AI Kit: có sẵn trong `~/.claude/skills` (`remotion-*`, `gsap-*`, `motion`).
- FFmpeg 9.0.2 và Node 24.22.0 dùng bản cài hệ thống.

Kiểm tra lại:
- `node test-xin-chao/check-libs.mjs`
- `npx remotion render test-xin-chao/index.jsx XinChao out/xin-chao.mp4`
