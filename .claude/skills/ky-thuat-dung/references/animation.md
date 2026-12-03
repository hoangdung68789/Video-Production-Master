# Animation — làm cho mọi thứ chuyển động có sức sống (R09 chủ trì; R10, R14, R12 phối hợp)

Graph (graph-easing.md) trả lời "đi nhanh chậm thế nào". Animation trả lời **"cái gì chuyển động, theo thứ tự nào, kéo theo những gì"**. Dùng cả hai.

## 1. Cốt lõi
1. **Một chuyển động chính, các chuyển động phụ phục vụ nó.** Mỗi màn có 1 hành động mắt cần theo (chữ hook, icon, camera); mọi thứ khác nhỏ hơn, chậm hơn hoặc trễ hơn.
2. **Không có gì bắt đầu và dừng cùng lúc.** Lệch nhau 2–4 khung (stagger), phần đi sau có đà theo (follow-through), nên màn trông như có trọng lượng.
3. **Chuẩn bị → hành động → dư âm.** Một nhịp lùi nhỏ trước khi lao (anticipation), vượt nhẹ rồi về (overshoot) — liều lượng tuỳ phong cách: BĐS cao cấp gần như không nảy; đồ hoạ vui nảy rõ.
4. **Animation phải kể ý của lời** (K20); không chuyển động cho có.

## 2. 12 nguyên lý — bản dùng cho motion graphics
| Nguyên lý | Làm thế nào trong video | Thông số khởi điểm | Dùng cho BĐS cao cấp? |
|---|---|---|---|
| Nén–giãn (squash & stretch) | scaleX/scaleY nghịch nhau khi va chạm | ±5–10 % | gần như không |
| Chuẩn bị (anticipation) | lùi 5–10 % quãng đường trước khi đi | 3–5 khung | rất nhẹ (zoom lùi 1 % trước push mạnh) |
| Dàn cảnh (staging) | một điểm nhìn mỗi màn; bố cục chừa chỗ cho phần sắp vào | — | có |
| Theo khung / tư thế (pose to pose) | keyframe ở các tư thế chính, nội suy giữa | — | có |
| Đà theo, chồng lấn (follow-through, overlap) | phần tử con dừng trễ hơn phần tử cha 2–4 khung | stagger 2–4 khung | có |
| Chậm vào chậm ra (slow in/out) | easing (graph-easing.md) | easy_ease / day_tha | có |
| Cung (arcs) | đường đi cong thay vì thẳng | đường bezier qua 3 điểm | có (camera ảo, icon bay) |
| Chuyển động phụ (secondary) | bóng đổ, ánh sáng lướt, hạt bụi đi theo chuyển động chính | biên độ ≤30 % chuyển động chính | nhẹ |
| Nhịp (timing) | số khung cho mỗi hành động = cảm giác nặng/nhẹ | nhẹ 6–8 khung, nặng 12–20 | có |
| Cường điệu (exaggeration) | phóng đại vượt đích | overshoot 2–8 % | ≤2 % |
| Khối vững (solid drawing) | giữ tỉ lệ, phối cảnh khi xoay/nghiêng | — | có |
| Hấp dẫn (appeal) | hình dạng rõ, đơn giản | — | có |

## 3. Kỹ thuật cụ thể và cách làm

### 3.1 Stagger (lệch nhau) — Remotion
```jsx
const f = useCurrentFrame(); const {fps} = useVideoConfig();
items.map((it, i) => {
  const s = spring({frame: f - (batDau + i * 3), fps, config: {damping: 200}});   // mỗi phần tử trễ 3 khung
  return <div key={i} style={{opacity: s, transform: `translateY(${(1 - s) * 40}px)`}}>{it}</div>;
});
```
Thứ tự stagger theo hướng đọc (trái→phải, trên→dưới) hoặc từ tâm ra; đổi chiều khi ra.

### 3.2 Đà theo / chồng lấn
Phần tử con dùng cùng chuyển động của cha nhưng trễ và mềm hơn:
```jsx
const cha = spring({frame: f - t0, fps, config: {damping: 18}});
const con = spring({frame: f - t0 - 3, fps, config: {damping: 12}});   // trễ 3 khung, damping thấp hơn → vượt nhẹ
```

### 3.3 Chuẩn bị + vượt đích bằng 1 đường cong
`Easing.bezier(0.36, -0.2, 0.3, 1.15)` — y1 âm = lùi trước, y2 > 1 = vượt rồi về (**bezier x phải trong [0,1], y thì tự do**). Python: `graph_ease.lay('bezier(0.36,-0.2,0.3,1.15)')`.

### 3.4 Chuyển động theo cung / đường đi
Nội suy tham số t theo easing, rồi lấy điểm trên đường bezier bậc 2:
```js
const t = interpolate(f, [a, b], [0, 1], {easing: Easing.bezier(1/3, 0, 2/3, 1), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const x = (1-t)**2*P0.x + 2*(1-t)*t*P1.x + t**2*P2.x;   // P1 là điểm kéo tạo cung
const y = (1-t)**2*P0.y + 2*(1-t)*t*P1.y + t**2*P2.y;
const goc = Math.atan2(2*(1-t)*(P1.y-P0.y) + 2*t*(P2.y-P1.y), 2*(1-t)*(P1.x-P0.x) + 2*t*(P2.x-P1.x));   // xoay theo hướng đi (auto-orient)
```
Dùng cho: đường dẫn trên bản đồ vị trí (K31 icon bản đồ), icon bay vào vị trí.

### 3.5 Parallax 2.5D (ảnh tĩnh có chiều sâu)
1. Tách lớp: tiền cảnh (rembg mask, **chưa kiểm** cho mái/cây), hậu cảnh (vá chỗ trống bằng `cv2.inpaint`).
2. Camera ảo: hậu cảnh dịch/zoom ít (×0,3), tiền cảnh dịch nhiều (×1,0); cùng một đường cong (`easy_ease`, zoom log).
3. Kiểm: mép tiền cảnh không lộ viền vá ở khung cuối; tỉ lệ dịch chuyển không làm méo đường dọc (K30).
Trạng thái: **chưa dựng thử** trên ảnh BĐS — làm 1 ảnh, trích khung đầu/giữa/cuối trước khi dùng cho job.

### 3.6 Biến hình (morph), vẽ nét (line draw), mặt nạ lộ dần (reveal)
- Vẽ nét: SVG `stroke-dasharray` + animate `stroke-dashoffset` (motion-icons.md).
- Reveal: `clipPath: inset(0 ${(1-p)*100}% 0 0)` với p theo `ease_out` — chữ/khung lộ từ trái sang.
- Morph 2 hình SVG: cần cùng số điểm path; dùng thư viện `flubber` hoặc GSAP MorphSVG (**chưa kiểm** có trong toolkit) — ưu tiên reveal/vẽ nét nếu không cần morph thật.

### 3.7 Chuyển động lặp khi "giữ" (idle)
Sin chậm chu kỳ = 1–2 beat, biên độ 1–2 % scale hoặc 2–4 px (motion-icons.md mục 3). Mọi phần tử đứng >1,5 s nên có idle nhỏ, nếu không trông như ảnh tĩnh dán lên.

### 3.8 Kinetic typography
Chữ là diễn viên: mỗi từ có hành động gắn nghĩa ("cao" bay lên, "rộng" giãn tracking, "ấm" chuyển màu). Kết hợp text-captions.md (mốc từ, thứ bậc) + mục 3.1–3.3. Skill `typography-text-design` (T01–T19) có danh mục hiệu ứng chữ.

## 4. Quy trình làm một màn animation
1. Viết 1 câu: màn này muốn người xem cảm gì, mắt nhìn đâu trước, đâu sau.
2. Vẽ timeline trên giấy/bảng: mốc từ (lời) → hành động chính → phụ (stagger) → idle → ra.
3. Dựng tư thế chính (keyframe) trước, đường cong sau, chi tiết phụ cuối cùng.
4. Render nháp, trích khung 0,04 s, xem chậm; chỉnh timing trước, đường cong sau.
5. Đo: `do_graph_chuyen_dong.py` cho chuyển động cả khung; chuyển động phần tử nhỏ đo bằng toạ độ keyframe trong code (in ra bảng) — script khung không đo được layer nhỏ.

## 5. Lỗi hay gặp
- Mọi thứ vào cùng khung, cùng đường cong ("PowerPoint").
- Nảy/elastic khắp nơi trong video sang.
- Chuyển động không dừng (không có chỗ cho mắt nghỉ) hoặc dừng chết (không idle).
- Animation không gắn từ nào trong lời.

## 6. Nguồn
- Frank Thomas & Ollie Johnston, *The Illusion of Life* (1981) — 12 nguyên lý animation.
- Remotion docs: `spring`, `interpolate`, `Easing`; MDN CSS `clip-path`, SVG `stroke-dashoffset`.
- OpenCV docs `cv2.inpaint`; rembg README.
- K19, K20, K22, K30, K31 trong `HO_SO_KIEN_THUC.md`.
