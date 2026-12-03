# Màu (R15 chủ trì; R14 màu chữ, R09 màu icon)

## 1. Cốt lõi
1. **Đo bằng số trước, chỉnh sau.** Màu mẫu và footage đều đo bằng: k-means 5 cụm, độ bão hoà TB, độ sáng TB, độ tương phản (độ lệch chuẩn độ sáng). Chỉnh footage về gần thống kê của mẫu, không áp LUT cho có.
2. **Đồng bộ toàn bài trước, sáng tạo sau.** Các shot khác nguồn phải về cùng điểm trắng, cùng độ sáng trung bình (K33) rồi mới đẩy cảm xúc từng cảnh (K15: không khoá 1 bộ màu cho các cảnh khác cảm xúc).
3. **Sợi màu lấy từ cảnh** (K16): màu nhấn của chữ/icon đo từ đèn, gỗ, gạch, nắng trong footage. Tối đa 3 tông chữ + màu mực (K14). BĐS cao cấp: mảng lớn trầm/trung tính, kim loại ấm chỉ ở diện nhỏ (K17).
4. **#2EE6C5 chỉ nhắc** (K18): ở job G05 Dũng không thích; màu nhấn của job chờ Dũng duyệt.

## 2. Số đo mẫu pin 1147… (tham khảo, không phải chuẩn)
k-means: #9F9E9E 30 % · #6E6456 22 % · #2C2D2C 20 % · #C3C3C3 18 % · #42708F 10 %; bão hoà TB 51/255; sáng TB 136/255. Trung tính, bão hoà thấp, không thấy kiểu cam-xanh (teal-orange).

## 3. Cách làm

### 3.1 Đo (dùng cho cả mẫu và footage)
```python
import cv2, numpy as np
def do_mau(video, moi=2.0):
    cap = cv2.VideoCapture(video); fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    px, hsv = [], []
    for k in range(0, n, max(1, int(moi * fps))):
        cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, fr = cap.read()
        if not ok: break
        fr = cv2.resize(fr, (160, 284)); px.append(fr.reshape(-1, 3)); hsv.append(cv2.cvtColor(fr, cv2.COLOR_BGR2HSV).reshape(-1, 3))
    px = np.float32(np.vstack(px)); hsv = np.vstack(hsv)
    _, nhan, tam = cv2.kmeans(px, 5, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    tl = np.bincount(nhan.ravel(), minlength=5) / len(nhan)
    return {'cum': sorted([('#%02X%02X%02X' % tuple(int(v) for v in c[::-1]), round(float(p), 2)) for c, p in zip(tam, tl)], key=lambda x: -x[1]),
            'bao_hoa': float(hsv[:, 1].mean()), 'sang': float(hsv[:, 2].mean()), 'tuong_phan': float(hsv[:, 2].std())}
```

### 3.2 Chỉnh về thống kê mẫu (FFmpeg)
| Lệch | Bộ lọc | Ví dụ |
|---|---|---|
| Bão hoà cao hơn mẫu | `eq=saturation=<mẫu/footage>` | footage 80, mẫu 51 → `eq=saturation=0.64` |
| Sáng/tối hơn | `eq=brightness=<(mẫu−footage)/255>` hoặc curves | `eq=brightness=0.03` |
| Tương phản | `eq=contrast=<mẫu_std/footage_std>` | `eq=contrast=0.92` |
| Ám màu (trắng không trung tính) | `colorbalance` hoặc `colortemperature` | `colorbalance=rm=-0.05:bm=0.04` |
| Nâng bóng/hạ sáng mềm | `curves` | `curves=all='0/0.03 0.5/0.5 1/0.97'` |
| Có file .cube được duyệt | `lut3d=file=<x.cube>` | chỉ khi Dũng đưa LUT |
```
ffmpeg -i in.mp4 -vf "eq=saturation=0.64:contrast=0.92,curves=all='0/0.03 0.5/0.5 1/0.97'" -c:a copy ra.mp4
```
Thứ tự: cân trắng → phơi sáng/tương phản → bão hoà → cảm xúc từng cảnh. Đo lại sau mỗi bước.

### 3.3 Chọn màu nhấn cho chữ/icon từ cảnh (K16)
Lấy cụm k-means có bão hoà cao nhất trong shot quan trọng (đèn ấm, gỗ), kiểm tương phản với nền vùng đặt chữ (tỉ lệ tương phản WCAG ≥ 4,5 cho chữ nhỏ, ≥ 3 cho chữ to), trình Dũng duyệt.

## 4. Đo kiểm
- Chạy 3.1 trên bản dựng: bão hoà và sáng TB trong ±10 % so với mẫu (hoặc so với mục tiêu Dũng duyệt).
- Độ lệch sáng giữa các shot liền nhau < 15/255 (trừ khi chủ ý).
- `kiem_vai_tro.py` mã MAU1–MAU6.

## 5. Lỗi hay gặp
- Áp LUT điện ảnh lên mọi cảnh → da và gỗ sai màu.
- Khoá một màu nhấn cho cả bài dù cảnh khác cảm xúc (K15).
- Chọn màu nhấn theo sở thích thay vì đo từ cảnh.

## 6. Nguồn
- Pin 1147…: `do_mau_am.txt`, `PHAN_TICH.md` L09.
- FFmpeg filters doc: `eq`, `curves`, `colorbalance`, `colortemperature`, `lut3d`.
- OpenCV docs `cv2.kmeans`; WCAG 2.2 contrast ratio.
- K14–K18, K33 trong `HO_SO_KIEN_THUC.md`.
