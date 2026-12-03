---
name: ky-thuat-dung
description: Kỹ thuật dựng video thực hành của Studio (Video Production Master) — cách LÀM, có thông số, code Remotion/FFmpeg/Python đã chạy thử và cách đo kiểm, theo từng vai — graph/easing/speed ramp (R08, R09), nhịp cắt (R07, R08), chuyển cảnh (R07, R10), chữ và caption (R13, R14), motion và icon (R09), hiệu ứng/VFX/che (R10–R12), màu (R15), âm thanh (R16–R22), phối hợp lớp (R01, R23). Kèm quy trình "dựng giống video mẫu": phân tích ngăn xếp lớp → rút cốt lõi → công thức → dựng thử → đo so với mẫu. Dùng khi dựng/sửa video, phân tích hoặc bắt chước video tham chiếu, giao việc cho sub-agent theo vai; nạp kèm video-studio.
---

# Kỹ thuật dựng (TC-20261203-06)

Skill này là **sổ tay cách làm**, không phải danh mục khái niệm. Mỗi kỹ thuật ghi: mục đích → khi dùng → thông số → cách làm bằng công cụ có thật → tuỳ biến → lỗi hay gặp → cách đo kiểm → nguồn. Chỗ nào chưa chạy thử thì ghi **chưa kiểm**.
Luật studio vẫn đứng trên skill: `studio/THE_LUAT.md` (đặc biệt luật 10: mẫu đã duyệt không phải mẫu mặc định; luật 4: sửa đúng điểm).

## Mở file theo vai
| Vai | File | Cốt lõi một dòng |
|---|---|---|
| R08, R09 (graph mọi thuộc tính) | [references/graph-easing.md](references/graph-easing.md) | Chọn đường cong theo *cảm giác lực*, đặt đỉnh tốc độ đúng beat/cú cắt, zoom nội suy log |
| R07, R08 | [references/cutting-rhythm.md](references/cutting-rhythm.md) | Đo beat trước, lập danh sách cắt từ beat và lời, độ dài shot theo đoạn cảm xúc |
| R07, R10 | [references/transitions.md](references/transitions.md) | Chuyển cảnh = graph + nhòe + tiếng, ~0,2 s, có động cơ |
| R13, R14, R29 (Typography: chữ giống mẫu) | [references/typography.md](references/typography.md) | Chữ = ngăn xếp 11 thành phần (lấp, viền, quầng, hoà cảnh…), không phải 1 màu; bóc bằng `boc_chu.py`, dựng cạnh khung mẫu rồi đo lại |
| R13, R14, R29 | [references/text-captions.md](references/text-captions.md) | Chữ theo mốc từ, thứ bậc cỡ, hiện lệch nhau, đặt trong chiều sâu cảnh |
| R09 | [references/motion-icons.md](references/motion-icons.md) | Motion kể ý của lời; vào bằng spring/ease-out, ra nhanh hơn vào |
| R10, R11, R12 | [references/effects-vfx.md](references/effects-vfx.md) | Hiệu ứng thị giác: 8 thành phần, 7 họ, lúc nào dùng gì, 9 hiệu ứng đã render (`remotion-vfx-demo.jsx`), lệnh FFmpeg, che bám vật |
| R15 | [references/color.md](references/color.md) | Đo màu mẫu bằng số, chỉnh footage về cùng thống kê, không LUT cho có |
| R16–R22 | [references/audio.md](references/audio.md) | Nhạc quyết định lưới thời gian; SFX khóa vào đỉnh graph; đo LUFS |
| R09, R10, R14 (animation) | [references/animation.md](references/animation.md) | 1 chuyển động chính; stagger 2–4 khung; chuẩn bị → hành động → dư âm; idle khi giữ; parallax 2.5D |
| R04, R05, R15 | [references/footage-restoration.md](references/footage-restoration.md) | Lập bảng footage trước; chọn đoạn tốt hơn sửa đoạn xấu; chống rung, khung dọc, thẳng đường dọc có A/B |
| R20, R07 | [references/speech-editing.md](references/speech-editing.md) | Cắt lặng/vấp/lặp theo mốc từ, chừa hơi thở 0,1 s, không thiếu ý |
| R24, R26, R27 | [references/export-qc.md](references/export-qc.md) | Xuất đúng K34 một lần; soát trên file thật bằng số đo + khung trích |
| R01, R23, R28 | [references/layer-sync.md](references/layer-sync.md) | Ngăn xếp lớp + bảng đồng bộ: beat → cắt → đỉnh graph → chữ → SFX |
| R01, R28 | [references/creative-direction.md](references/creative-direction.md) | Ý đồ chung, bảng kích hoạt vai, giao việc theo hợp đồng, giải mâu thuẫn bằng A/B, soát trước khi gửi |
| R02 | [references/art-direction.md](references/art-direction.md) | Bộ quy định nhìn 7 thành phần, số đo màu/bố cục 12 mẫu, style frame trước khi dựng |
| R06 | [references/scriptwriting.md](references/scriptwriting.md) | Kịch bản = bảng thời gian; hook ~1,9 s; đếm thời gian nói; storyboard.csv |
| R25 | [references/reference-research.md](references/reference-research.md) | Tìm → tải (có phép) → đo 6 phần → soát khung → phiếu PASS; 7 bẫy đo |
| R03 | [references/pipeline.md](references/pipeline.md) | ffprobe mọi clip, chuẩn hoá CFR/8-bit/48 kHz, proxy chỉ khi 4K/HEVC |
| R05 | [references/cinematography.md](references/cinematography.md) | Đọc chuyển động máy bằng graph; đo rung trước, deshake có thể làm tệ hơn |
| R16–R18 | [references/music.md](references/music.md) | BPM theo nhịp cắt, kết trên beat, loudnorm 2 lượt; không ép mọi cú cắt vào beat |

## Quy trình "dựng giống video mẫu" (bắt buộc khi Dũng đưa mẫu)
1. **Có file mẫu thật.** Không có thì hỏi (luật 10, E). Tải bản sao để phân tích vào `studio/knowledge/mau-da-phan-tich/<id>/`.
2. **Đo máy trước, nhìn sau:**
   - `python studio/scripts/do_graph_chuyen_dong.py <mẫu> --out <id>/graph` → cắt shot, tốc độ, zoom, đoạn chậm.
   - beat/onset bằng librosa, độ to `ffmpeg -af ebur128` (lệnh ở [audio.md](references/audio.md)).
   - trích khung dày quanh mỗi điểm lạ (cách 1 khung ở transition, 0,125 s ở chữ động) — **không** chỉ nhìn mốc 1 s (ghi chép cũ của pin 1147… đọc sai nhịp vì thế: "1,5–3 s" thật ra là 0,79 s).
3. **Điền phiếu** `studio/knowledge/mau/PHAN_TICH_MAU.md`: 10 lớp + **Ngăn xếp lớp** (mọi lớp, thứ tự trên-dưới, vai trò, kỹ thuật, thông số) + **Cốt lõi** (3–5 điều làm nên phong cách) + **Công thức dựng lại** (các bước theo thứ tự, thông số, lệnh). Chạy `python studio/scripts/kiem_phan_tich_mau.py <phiếu>` tới PASS.
4. **Dựng thử 1 đoạn đại diện** (5–8 s chứa 1 transition + 1 màn chữ) theo công thức, trên footage của job.
5. **Đo lại bản thử bằng đúng công cụ ở bước 2** và so với mẫu: độ dài shot, nhãn graph + đỉnh, LUFS, vị trí chữ. Lệch thì sửa thông số, không sửa cảm tính. Ghi số đo trước/sau.
6. Trình Dũng: khung mẫu cạnh khung thử, bảng số đo. Dũng duyệt mới nhân ra cả video.

**Bắt chước kỹ thuật, không chép tài sản:** lấy nhịp, đường cong, thứ bậc chữ, cách phối lớp; không dùng lại hình, nhạc, logo, font trả phí của mẫu.

## Công cụ đã kiểm trên máy này (03/12/2026)
- `studio/scripts/graph_ease.py` — đường cong (bezier, Easy Ease AE, đẩy-thả, spring, back, elastic, bounce, steps), zoom log, speed ramp có trộn khung. Test `studio/scripts/test_graph_ease.py` gồm vòng dựng → đo.
- `studio/scripts/do_graph_chuyen_dong.py` — đo graph khung hình (không đo được chữ/layer nhỏ).
- Remotion 4.0.547 (`toolkit/`): `npx remotion render <entry.jsx> <Comp> out/x.mp4` chạy được; bằng chứng [references/remotion-graph-demo.jsx](references/remotion-graph-demo.jsx), đo lại khớp thư viện Python (zoom TB 21,06 %/s cả hai).
- Code Remotion trong text-captions (chữ từng ký tự mờ → sắc, giữ dấu tiếng Việt), motion-icons (spring + idle), animation (stagger, chuẩn bị + vượt đích, đường cung), transitions (whip + nhòe SVG theo tốc độ) đã render thật: [references/remotion-techniques-demo.jsx](references/remotion-techniques-demo.jsx), khung trích [references/images/remotion-techniques-frames.png](references/images/remotion-techniques-frames.png). Đã chạy được chưa có nghĩa là đã đẹp trên footage thật: hệ số vẫn phải chỉnh theo mẫu.
- Typography (04/12/2026): `studio/scripts/boc_chu.py` (đo màu/tương phản/cỡ/viền/quầng + ứng viên font, `--tu-kiem` ok; dò font trên khung thật chưa tin được); 8 kỹ thuật chữ dựng lại từ mẫu đã render: [references/remotion-typography-demo.jsx](references/remotion-typography-demo.jsx), khung [references/images/typography-demo-frames.png](references/images/typography-demo-frames.png). rembg có gói nhưng **chưa có model** → tách người dùng `cv2.grabCut`.
- 15 lệnh FFmpeg ghi trong các file references đã chạy thử trên video tự sinh (03/12/2026, `studio/knowledge/audit/TC-20261203-06/smoke_ffmpeg.txt`). Bộ lọc có trên máy: xfade, setpts, minterpolate, tblend, dblur, gblur, displace, zoompan, eq, curves, colorbalance, lut3d, loudnorm, ebur128, sidechaincompress, acrossfade, afade.
- Python venv: opencv 4.14, librosa 1.0, faster_whisper 1.2.1 (mốc từ), rembg 2.0.85 (tách nền), scipy, skimage, torch 2.6 CUDA. **Không có**: whisperX, mediapipe.

## Giao sub-agent
Lời giao ghi mã vai (R..) và đường dẫn file kỹ thuật của vai đó; hook `hook_luat.py agent` tự chèn dòng K của vai và trỏ file kỹ thuật. Sub-agent phải trả: thông số đã dùng + số đo kiểm (không chỉ "đã làm").
