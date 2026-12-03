# Chữ và caption (R13 nội dung chữ, R14 typography, R29 font khi cần; phối R09, R12, R19)

> Chữ giống mẫu (kiểu lấp, viền, quầng, hoà cảnh, bóc số đo từ khung mẫu): xem [typography.md](typography.md).

## 1. Cốt lõi
1. **Chữ đi theo mốc từ của lời, không theo mốc câu.** Không hiện sớm hơn lời (K10). Màn chữ đổi mỗi 0,5–1,5 s (K13); mẫu pin 1147… đổi ~0,5 s ở hook.
2. **Thứ bậc bằng cỡ, không bằng màu.** Một màn = 1 từ to mang cảm xúc + 1–3 từ nối nhỏ (K13). Mẫu pin 1147…: từ chính chữ HOA đậm ~1/3 bề rộng khung, từ nối chữ thường nhỏ, có từ mờ ~80 %.
3. **Hiện lệch nhau (stagger), không hiện cả khối.** Mẫu pin 1147…: từng chữ cái vào lệch nhau, mờ → sắc ~0,25 s mỗi từ.
4. **Chữ là một lớp của cảnh.** Đặt chữ trong chiều sâu (sau mái, sau đèn — K37) hoặc trong vùng trống có sẵn (trời ~40 % trên), không dán hộp tối lên (policy OWNER-VIDEO-STYLE-20261201 cấm mẫu card AI).
5. **Đọc được là điều kiện cứng:** dải 14–65 % chiều cao, phụ đề 47–66 % (K03); chữ mảnh trên nền sáng ≥150/255 phải có xử lý (K11); font đủ dấu tiếng Việt (K09).

## 2. Ngăn xếp lớp chữ một màn (trên → dưới)
| # | Lớp | Vai | Kỹ thuật | Thông số khởi điểm |
|---|---|---|---|---|
| 1 | Vật che trước chữ (mái, đèn) | R12 | mask tách nền, chỉ khi có vật thật | cập nhật mỗi khung nếu máy chuyển động |
| 2 | Từ chính | R14 | sans đậm HOA hoặc serif hiển thị | cỡ 120–180 px trên khung 1080 |
| 3 | Từ nối | R14 | cùng họ, nhẹ hơn 2 bậc, chữ thường | 35–45 % cỡ từ chính |
| 4 | Xử lý đọc (nếu cần, K11) | R14, R15 | bóng mềm / lớp tối thích ứng theo độ sáng vùng | chỉ khi vùng chữ ≥150/255 |
| 5 | Footage | R07 | — | — |

## 3. Cách làm

### 3.1 Lấy mốc từ (faster_whisper, có trong venv; whisperX **không có**)
```python
from faster_whisper import WhisperModel
m = WhisperModel('large-v3', device='cuda', compute_type='float16')   # CPU: device='cpu', compute_type='int8'
segs, _ = m.transcribe('loi.wav', language='vi', word_timestamps=True, vad_filter=True)
tu = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
```
Mốc từ của Whisper lệch được ±0,1–0,2 s, nhất là từ đầu câu → soát lại bằng dạng sóng ở các từ quan trọng (từ chính của màn). Model phải có sẵn trên máy; tải model mới cần Dũng cho phép (tải file).

### 3.2 Chia màn chữ
- Gom từ thành màn: mỗi màn kết thúc ở khoảng nghỉ ≥0,25 s hoặc sau 3–4 từ.
- Trong màn, chọn **1 từ chính** (danh từ/tính từ mang cảm xúc: "SOUGHT AFTER", "HIGHLAND HOME"); còn lại là từ nối.
- Màn hiện ở `start` của từ đầu tiên (không sớm hơn), mỗi từ tiếp theo hiện ở `start` của nó.

### 3.3 Hiện từng chữ cái mờ → sắc (Remotion)
```jsx
const Chu = ({text, batDau, co, dam}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return <span style={{fontSize: co, fontWeight: dam}}>{[...text].map((c, i) => {
    const p = interpolate(f, [batDau + i * 1.2, batDau + i * 1.2 + 0.25 * fps], [0, 1],
      {easing: Easing.bezier(0, 0, 2/3, 1), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    return <span key={i} style={{opacity: p, filter: `blur(${(1 - p) * 12}px)`, display: 'inline-block',
      transform: `translateY(${(1 - p) * 0.15 * co}px)`}}>{c}</span>;
  })}</span>;
};
```
`[...text]` tách đúng ký tự có dấu tiếng Việt dựng sẵn (NFC); chuỗi NFD (dấu rời) sẽ tách dấu khỏi chữ → chuẩn hoá `text.normalize('NFC')` trước.

### 3.4 Hiệu ứng "kính/nước" của mẫu pin 1147… (chưa kiểm)
SVG filter: `feTurbulence` (baseFrequency 0.02, numOctaves 2) → `feDisplacementMap` scale animate 40 → 0 trong 0,25 s, kèm blur 8 → 0. Đặt filter lên từng từ. **Chưa dựng thử** — làm 1 màn, trích khung 1,25–2,0 s cạnh `khung/chu_hien_1.25-2.0s.png` của mẫu trước khi dùng.

### 3.5 Chữ sau vật (K37) — rembg, **chưa kiểm** cho mái nhà
```python
from rembg import remove, new_session
ss = new_session('u2net')                       # model tải lần đầu: cần Dũng cho phép tải
mask = remove(khung_rgb, session=ss, only_mask=True)   # vật tiền cảnh = trắng
```
Thứ tự lớp: footage → chữ → footage cắt theo mask (chỉ phần vật che). rembg tách "chủ thể nổi bật", không chắc tách đúng mái nhà/đèn; nếu sai thì vẽ mask tay theo vài keyframe và nội suy. Máy chuyển động → mask phải theo từng khung; kiểm mép chữ ở khung đầu, giữa, cuối.

### 3.6 Phụ đề (khác chữ tiêu đề)
- Chữ thường 2 dòng tối đa, dải 47–66 % (K03); mẫu pin 1147… kết: 2 dòng ~63–67 %, không hộp nền.
- Nhấn từ quan trọng bằng đậm/màu tông nhấn + SFX nhỏ (Preference #192 mục 4), không chỉ hộp màu.

## 4. Đo kiểm
- `python studio/scripts/kiem_vai_tro.py` (CHU*, PD*, MAU* theo dòng K) trước khi gửi khung (luật 8).
- Lệch chữ–lời: mốc hiện của mỗi từ chính − `start` của từ đó ≥ 0 và ≤ 3 khung.
- Độ đọc: độ sáng trung bình vùng sau chữ (OpenCV, bbox chữ) — ≥150/255 thì phải có xử lý K11.
- Khung trích dày 0,04 s trong lúc chữ hiện: không có chữ cái "nhảy" sai vị trí, dấu không tách.

## 5. Lỗi hay gặp
- Chữ hiện trước lời (lỗi Dũng đã chê, K10).
- Cả câu hiện một lúc, cùng cỡ → không có thứ bậc.
- Dấu tiếng Việt rơi khỏi chữ khi tách ký tự (NFD).
- Hộp tối bo góc lặp lại (mẫu card AI bị cấm).

## 6. Nguồn
- Pin 1147…: `PHAN_TICH.md` L07, L08, L05; `khung/chu.png`, `khung/chu_hien_1.25-2.0s.png`.
- faster-whisper README: `word_timestamps=True`, `vad_filter`.
- MDN: SVG `feTurbulence`, `feDisplacementMap`, CSS `filter: blur()`; Unicode NFC/NFD.
- rembg README: `new_session`, `only_mask`.
- K03, K07–K13, K37 trong `HO_SO_KIEN_THUC.md`; skill `typography-text-design` (T01–T19) cho chọn font.
