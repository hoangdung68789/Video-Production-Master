---
name: luat-bat-buoc
description: LỆNH BẮT BUỘC tự điều phối mọi vai (cắt/lời, chữ, phụ đề, màu, typography, motion, SFX, nhạc, che mờ, chuyển cảnh, khung mẫu, soát) trước khi làm hoặc gửi bất kỳ khung, kịch bản dựng, preview hay video nào cho Dũng. Tự bật qua hook; Dũng cũng có thể gõ /luat-bat-buoc. Không gửi khi kiem_vai_tro.json chưa PASS.
---

# Lệnh bắt buộc mọi vai (Dũng chốt 28/11/2026)

Lý do: Dũng đã phải nhắc lại màu, typography và các vai khác nhiều lần. Lệnh này buộc AI tự nạp luật đã học, viết đặc tả từng vai, cho máy kiểm, và chỉ gửi khi PASS.

## Thứ tự bắt buộc (không bỏ bước)
1. **Nạp luật:** đọc `shared-skills/hoang-dung-bds-video-doc/HO_SO_KIEN_THUC.md` (mã bài học K, vai, mã kiểm), rồi `SKILL.md` mục 2–6 và Preference của Dũng (store `studio.db`, hook SessionStart chèn đầu phiên; đọc lại bằng `python studio/runtime/notebook.py prefs`). Không làm từ trí nhớ. Mỗi quyết định sáng tạo ghi mã K của nó. Giao việc cho sub-agent thì hook `hook_luat.py agent` tự chèn hồ sơ vào prompt; vẫn phải soát lại kết quả của sub-agent bằng máy kiểm.
2. **Nếu là sửa (K36, mã SUA4, Dũng chốt 29/11/2026), đúng thứ tự:**
   1. Hỏi rõ **sửa gì** (điểm nào, cảnh nào) và **sửa thế nào** (cách làm). Chưa rõ thì hỏi 1 câu có lựa chọn, không đoán.
   2. Đề xuất kèm **khung mẫu sau sửa**, đặt **khung cũ cạnh khung mới** (ảnh so sánh), mỗi thay đổi gắn 1 góp ý.
   3. **Dũng duyệt** đề xuất.
   4. Lúc đó mới **sao lưu** bản cũ và **thực thi**. Chỉ sửa điểm được duyệt, giữ nguyên mọi phần khác.
   Trong `vai_tro.json`: `sua.thay_doi[]` có `sua_gi`, `sua_the_nao`, `gop_y`, `khung_cu`, `khung_moi`; `sua.dung_duyet` chỉ đặt `true` khi Dũng đã duyệt trong chat. Sao lưu hoặc dựng preview/master khi chưa duyệt → FAIL.

**Phân vai (Dũng chốt 29/11/2026):** Opus 5.5 đảm nhận cả 28 vai R01–R28 (giao sub-agent thì Opus vẫn chịu trách nhiệm soát). Không tự làm khi kế hoạch chưa được Dũng chốt.
3. **Đo footage từng cảnh:** tông màu thật, độ sáng dải đặt chữ, vị trí mặt/chủ thể. Ghi cảm xúc của từng cảnh trước khi chọn màu, font, SFX.
4. **Viết `vai_tro.json`** cạnh khung/preview (mẫu bên dưới). Mọi vai phải có mặt; vai không dùng thì ghi rõ.
5. **Chạy kiểm:**
   `PYTHONIOENCODING=utf-8 "C:/Users/Admin/HDRE AI/venv/Scripts/python.exe" studio/scripts/kiem_vai_tro.py <thư mục>`
   → ghi `kiem_vai_tro.json`. FAIL thì sửa đặc tả **và** script dựng, render lại, kiểm lại.
6. **Gửi:** chỉ khi PASS (khung được phép CHO_DUYET nếu chỉ còn màu nhấn chờ Dũng chọn). Hook `studio/scripts/hook_luat.py chan` (PreToolUse) chặn SendUserFile ảnh/video trong `studio/projects/*/work` nếu báo cáo thiếu, FAIL hoặc cũ hơn file.
7. **Soát mắt:** mở lại khung đã render, đối chiếu từng cảnh với đặc tả. Máy kiểm không thay mắt soát.

## Mã luật trong script (nguồn: skill mục 2–4 + Preference của Dũng)
| Vai | Mã | Luật |
|---|---|---|
| Màu | MAU1–6 | #2EE6C5 chỉ nhắc (Dũng chê ở job G05, không khoá); ≤3 tông chữ + mực; mỗi tông có vai, nguồn đo, cảm xúc; **cấm khoá cùng bộ màu cho mọi cảnh khác cảm xúc**; màu nhấn job chờ Dũng duyệt; tông mang cảm xúc phải có số đo từ cảnh (MAU6, K16) |
| Icon | ICON1 | icon ghi từ nó minh hoạ; màu thuộc bảng tông; không hiện trước lời (K19) |
| Phối hợp | NHAN1 | khoảnh khắc nhấn có ≥2 vai trong chữ to, icon, SFX (K21) |
| Typography | CHU1–8 | ≤4 họ; font theo vai (số/kể/thì thầm/cảm xúc/nhãn/phụ đề); script chỉ 1 từ; dải 14–65 % (phụ đề 47–66 %); nhãn trên nền sáng ≥150 phải có viên kính tối, cấm nét Light; chữ không hiện trước lời; ≤1 trang trí/màn; đủ glyph tiếng Việt |
| Phụ đề | PD1–2 | cụm nhấn có kiểu riêng; khoảnh khắc nhấn phải có cụm nhấn; ≤1 cụm/dòng |
| Cảm xúc | CAM1–2 | mỗi cảnh ghi 1 cảm xúc; nhấn ≤ nửa số cảnh |
| SFX | SFX1–3 | riser/hồi hộp chỉ ≤3 s đầu; mỗi tiếng có lý do + gắn hình; đã đo đỉnh file |
| Cắt/motion | CUT1–2 | cấm chớp trắng/rung; ≤1 kiểu chuyển cảnh; khung tĩnh >5 s phải có chuyển động |
| Nhạc | NHAC1 | có nhạc, có ducking dưới lời |
| Lời | LOI1–2 | không mở bằng "Và"; không thiếu ý so với lời gốc (ý bỏ phải ghi lý do) |
| Che mờ | CHE1 | mọi vùng phải che đã che |
| Khung | KHUNG1–2 | khung mẫu là khung sau dựng; ảnh tồn tại |
| Sửa | SUA1–4 | đã hỏi Dũng; đã sao lưu (sau khi duyệt); mỗi thay đổi gắn 1 góp ý; **SUA4**: mỗi thay đổi ghi sửa gì + sửa thế nào + khung cũ cạnh khung mới; chưa duyệt thì không sao lưu, không dựng preview/master (K36) |
| Xuất | XUAT1 | master phải có `xuat` (số đo ffprobe): h264, yuv420p, aac, 48 kHz, bt709 (K34) |

Luật mới (Dũng dạy hoặc học từ Pinterest) → đi đủ "vòng học" (`shared-skills/hoang-dung-bds-video-doc/references/vong-hoc-va-nguon-tin-cay.md`): nguồn, dòng K, skill, Preference **và** một mã kiểm trong `kiem_vai_tro.py` (kèm test trong `tu_kiem`). Không thêm mã thì luật sẽ lại bị quên.

## Mẫu `vai_tro.json`
```json
{"loai": "khung", "sau_dung": true,
 "mau": {"tong": [
   {"hex": "#F7F2E8", "vai": "giong_chinh", "nguon": "ngà ấm"},
   {"hex": "#ECC896", "vai": "tong_hai", "cam_xuc": ["giá trị"], "nguon": "đo trung vị gỗ 0039"},
   {"hex": "#14100C", "vai": "muc", "nguon": "mực trên viên"}]},
 "font": [{"file": "Anton-Regular.ttf", "vai": "so"}, {"file": "FZ Poppins-SemiBold.ttf", "vai": "phu_de"}],
 "canh": [{"id": "01", "t0": 0, "t1": 1.5, "cam_xuc": "giá trị", "nhan_manh": true, "anh": "khung_dung/01.jpg",
   "chu": [{"text": "6 TỶ", "font": "Anton-Regular.ttf", "mau": "#ECC896", "y_pct": 24, "t_hien": 0.42, "t_loi": 0.42}],
   "phu_de": {"cum_nhan": ["6 tỷ"], "kieu_nhan": "Anton màu tông hai, nảy nhẹ"},
   "sfx": [{"file": "CASH REGISTER MONEY 1", "t": 0.42, "dinh_s": 0.227, "ly_do": "giá", "gan_voi": "chữ 6 TỶ"}],
   "chuyen_canh": "cat", "chuyen_dong": "push_in"}],
 "nhac": {"file": "nhạc nền.mp4", "ducking": true},
 "loi": {"cau_dau": "Giá chỉ có hơn 6 tỷ thôi", "y_goc": ["giá"], "y_dung": ["giá"], "y_bo": {}},
 "che_mo": [{"clip": "0054", "vung": "biển 122/1", "da_che": true}]}
```
