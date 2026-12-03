# Kịch bản, lời dẫn, storyboard (R06 chủ trì; phối R01, R07, R08, R13, R20)

> Bản 04/12/2026 (TC-20261203-06). Số đo lấy từ lời của 11 video mẫu có lời (`studio/knowledge/mau-da-phan-tich/*/loi.json`, faster-whisper).
> Khung xương A/B/C/D là K01 (`shared-skills/hoang-dung-bds-video-doc/SKILL.md` §1). File này không định nghĩa lại khung xương.

## 0. Hiểu nhầm hay gặp
- Kịch bản video dọc không phải bài văn. Kịch bản là **bảng thời gian**: mỗi dòng ghi lời, hình, chữ, âm và cảm xúc của một đoạn 1–4 s.
- Lời là trục thời gian chính (layer-sync.md). Lời dài hơn hình → hình phải kéo giãn; lời ngắn → khoảng trống. Vì vậy phải đếm thời gian nói trước khi dựng.
- Không tự viết lời quảng cáo thay lời Dũng. Có lời gốc (thu âm, ghi chú) → biên tập theo K26 (cắt lặng/vấp/lặp, không thiếu ý). Chưa có lời → đề xuất bản nháp và chờ Dũng duyệt (luật 3).

## 1. Một kịch bản gồm 7 thành phần
| # | Thành phần | Câu hỏi | Đầu ra |
|---|---|---|---|
| 1 | Mục tiêu + người xem | Ai xem, xem xong làm gì (gọi, nhắn, lưu, nhớ thương hiệu)? | 1 câu mục tiêu |
| 2 | Khung xương | Dạng nào trong K01 (A/B/C/D)? | tên khung xương |
| 3 | Hook | 0–3 s đầu nói/hiện gì để giữ người xem (K02)? | 1 câu ≤ 3 s |
| 4 | Thân | Chia mấy ý, mỗi ý bao lâu, bằng chứng gì (số liệu, hình thật)? | 3–6 ý |
| 5 | Kết + CTA | Người xem làm gì tiếp theo? | 1 câu kêu gọi + thẻ kết (K41) |
| 6 | Cảm xúc từng cảnh | Mỗi cảnh 1 cảm xúc (K06) | cột cảm xúc |
| 7 | Storyboard | Lời ↔ hình ↔ chữ ↔ âm theo giây | bảng mục 4 |

## 2. Số đo thật từ 11 video mẫu có lời
| Pin | Dài | Lời bắt đầu | Câu mở đầu (hook) | Độ dài hook | Tốc độ nói | Kết |
|---|---|---|---|---|---|---|
| 1086 | 25 s | 0,00 s | "You're not out of time." | 1,1 s | 2,79 từ/s | CTA "…project file on earnedits.com" |
| 1100 | 33 s | 0,00 s | "Want to get in touch with us?" (câu hỏi) | 1,2 s | 3,32 | câu dí dỏm, hết lời trước cuối 3,7 s |
| 1123 | 37 s | 0,00 s | "Developers know one thing." | 1,4 s | 2,68 | CTA "give us a call" |
| 692 | 30 s | 0,00 s | "Here's the key to luck in 2026." | 1,9 s | 2,97 | câu chốt ý |
| 442 | 43 s | 0,00 s | "Hey guys, I'm Tessa and today…" (giới thiệu) | 2,8 s | 3,64 | câu chốt giá trị |
| 1023 | 67 s | 0,00 s | "Let's discuss how much down payment…" (nêu vấn đề) | 4,5 s | 2,62 | CTA "…if you need any real estate advice", thẻ kết 7,3 s |
| 328 | 21 s | 0,00 s | câu thủ tục dài 16 từ | 6,1 s | 2,87 | CTA "ask for further details" |
| 774 | 59 s | 1,39 s | "This house sold with…" (kết quả trước) | — (whisper không tách câu) | 2,28 | CTA "message me today", thẻ kết 13,5 s |
| 838 | 65 s | 4,30 s | "Welcome to my newest listing…" | 2,1 s | 3,62 | lời chỉ trong ~12 s đầu (4,3–12,1 s), còn lại nhạc + hình tour |
| 991 | 36 s | — | bài hát, không lời dẫn | — | — | — |
| 1147 | 50 s | — | không có `loi.json` | — | — | — |

**Rút ra (chỉ là số đo, không phải luật):**
- 9/11 video bắt đầu nói **ngay khung 0**. Câu hook trung vị **~1,9 s** (1,1–2,8 s) ở 5 video có câu ngắn.
- Tốc độ nói tiếng Anh **2,3–3,6 từ/s**. Tiếng Việt **chưa đo** (cần thu mẫu lời Việt rồi đo bằng lệnh mục 5).
- 5/9 video có lời dẫn kết bằng CTA rõ (gọi, nhắn, hỏi). Video có thẻ kết thì lời hết trước cuối 3,7–13,5 s.
- 4 kiểu hook gặp trong mẫu: **câu khẳng định gây tò mò** (1086, 1123), **câu hỏi** (1100), **hứa giá trị** (692), **kết quả trước** (774). Kiểu "giới thiệu bản thân" (442) dài nhất.

## 3. Cách làm
1. **Nhận đầu vào:** brief của Dũng, lời gốc (nếu có), footage đã lập bảng (footage-restoration.md). Thiếu mục tiêu hoặc người xem → hỏi 1 câu (luật 2).
2. **Chọn khung xương** theo K01 và ghi lý do.
3. **Hook:** viết 2–3 phương án theo 4 kiểu ở mục 2, mỗi phương án ≤ 3 s khi đọc. Gắn hình mạnh nhất của footage vào hook (không để hình đẹp nhất ở cuối).
4. **Thân:** mỗi ý = 1 câu + 1 bằng chứng hình. Danh sách lợi ích đi theo nhịp đều (K22). Tour nhiều phòng: mỗi phòng 2–4 s (K33).
5. **Kết:** 1 CTA cụ thể + thẻ kết (K41). Thông tin liên hệ lấy đúng từ Dũng, không tự điền.
6. **Đếm thời gian:** số từ ÷ tốc độ nói đo được của giọng sẽ dùng. Giọng chưa thu → ước 2,5–3,5 từ/s (tiếng Anh, số đo mục 2) và ghi "ước".
7. **Storyboard** (mục 4) → gửi Dũng duyệt kèm khung tham chiếu (K28: khung mẫu là khung sau dựng).
8. **Sau khi có lời thu thật:** chạy whisper (mục 5) để lấy mốc từ thật, sửa storyboard theo mốc thật trước khi dựng.

## 4. Mẫu storyboard (lưu `storyboard.csv` trong job)
| t bắt đầu | t kết thúc | Cảm xúc (K06) | Lời | Hình (footage ID + đoạn) | Chữ trên màn | Âm (nhạc/SFX) | Vai chính |
|---|---|---|---|---|---|---|---|
| 0,0 | 1,9 | tò mò | câu hook | clip mạnh nhất | từ khoá hook | nhạc vào, SFX mở (K23) | R06, R14 |
| 1,9 | … | … | … | … | … | … | … |

Quy tắc: không dòng nào thiếu cột Cảm xúc; chữ không hiện trước lời (K10); nhấn mạnh ≤ nửa số dòng (K05).

## 5. Công cụ
| Việc | Công cụ trên máy | Lệnh / cách |
|---|---|---|
| Lấy mốc từ từ lời thu | faster-whisper 1.2.1 (model tiny…large-v3 có trong cache HuggingFace) | `WhisperModel('small', device='cpu', compute_type='int8').transcribe(wav, word_timestamps=True, language='vi')` → ghi `loi.json` dạng `{"tu":[{"s","e","w"}]}`. Đã chạy 04/12: `small` 5,2 s cho 8 s âm, có dấu câu; `large-v3` 19,6 s, **mất dấu câu** (không tách câu được). `device='cuda'` **lỗi** thiếu `cublas64_12.dll` → dùng CPU |
| Đo cấu trúc lời (hook, từ/s, khoảng lặng) | Python trên `loi.json` | đoạn đo dùng ở mục 2: câu đầu = tới từ kết thúc bằng `.?!`; từ/s = số từ ÷ (e cuối − s đầu); lặng = khoảng giữa 2 từ > 0,5 s |
| Tách âm của video mẫu để nghe lời | FFmpeg | `ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio.wav` |
| Phân tích kịch bản video mẫu | phiếu `PHAN_TICH_MAU.md` dòng L01 | xem SKILL.md "dựng giống video mẫu" |

## 6. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Dũng đưa lời thu sẵn | không viết lại; biên tập theo K26, chỉ đề xuất cắt/sắp lại |
| Dũng chỉ đưa footage + ý | đề xuất 2–3 hook + khung xương + storyboard, chờ duyệt |
| Video tour BĐS không lời | kịch bản = thứ tự cảnh + nhãn phòng (K33) + nhịp nhạc (cutting-rhythm.md) |
| Video explainer | phân chương (K39), mỗi chương 1 ý, 1 màu nền |

## 7. Kiểm trước khi giao
- Hook ≤ 3 s, đặt hình mạnh nhất (K02).
- Mỗi dòng storyboard có cảm xúc; tổng thời gian khớp độ dài mục tiêu ± 5 %.
- CTA và thông tin liên hệ đúng nguyên văn Dũng đưa.
- Sau khi có lời thu: mốc từ thật đã thay cho số ước.
