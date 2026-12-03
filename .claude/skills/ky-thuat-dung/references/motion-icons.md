# Motion graphics và icon (R09 chủ trì; R14 hệ chữ, R15 màu, R19 tiếng)

## 1. Cốt lõi
1. **Motion kể ý của lời** (K20): icon đúng từ đang nói (K19), hiện khi từ đó được nói, không làm hiệu ứng cho có.
2. **Cùng hệ với chữ:** cùng màu, cùng độ dày nét với hệ chữ (K19); icon Lucide nét 1,5–2 px ở 24 px gốc → phóng to giữ tỉ lệ nét.
3. **Vào bằng spring/ease-out, ra nhanh hơn vào, lúc đứng có chuyển động nhỏ lặp lại** (K19: "chuyển động nhỏ lặp lại khi lời còn nói").
4. **Danh sách lợi ích đi theo nhịp đều** (K22): mỗi mục 1 nhịp, kèm tick/công tắc và 1 tiếng nhỏ.
5. **Khoảnh khắc nhấn có ≥2 vai** (K21): ví dụ chữ to + icon + SFX cùng một mốc.

## 2. Ba pha của một phần tử
| Pha | Thời lượng khởi điểm | Đường cong | Thuộc tính |
|---|---|---|---|
| Vào | 8–12 khung (30 fps) | `spring` damping 12–20 (có vượt nhẹ) hoặc `back_out` | scale 0,6→1, opacity 0→1, y +20 px→0 |
| Giữ | theo lời | sin chậm, biên độ nhỏ | scale 1±0,02 hoặc xoay ±2°, chu kỳ ~1 beat |
| Ra | 5–8 khung | `ease_in` | opacity→0, scale→0,9 |
Các con số là điểm khởi đầu của quy ước motion design, **chưa đo** trên mẫu Dũng chọn; đo trên mẫu (trích khung 0,04 s) rồi chỉnh.

## 3. Cách làm (Remotion + lucide-static có sẵn trong `toolkit/`)
```jsx
import {Img, staticFile, spring, interpolate, Easing, useCurrentFrame, useVideoConfig} from 'remotion';
// chép icon: toolkit/node_modules/lucide-static/icons/bed-double.svg → toolkit/public/icon/bed-double.svg
const Icon = ({ten, vao, ra, mau}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - vao, fps, config: {damping: 14}});
  const o = interpolate(f, [ra - 6, ra], [1, 0], {easing: Easing.bezier(1/3, 0, 1, 1), extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const tho = 1 + 0.02 * Math.sin((f - vao) / fps * Math.PI * 2 * (72 / 60));   // 1 chu kỳ mỗi beat 72 BPM
  return <Img src={staticFile(`icon/${ten}.svg`)} style={{width: 96, opacity: Math.min(s, 1) * o,
    transform: `scale(${(0.6 + 0.4 * s) * tho})`, filter: `drop-shadow(0 2px 6px rgba(0,0,0,.35))`}} />;
};
```
- Màu icon: SVG Lucide dùng `stroke="currentColor"` → khi nạp bằng `<Img>` không đổi màu được; icon trắng trên nền tối: `filter: invert(1)` (đã render thử); muốn đổi màu thì đọc file SVG thành chuỗi, thay `currentColor` bằng mã màu, hoặc dùng component `lucide-react` nếu đã cài (**chưa kiểm** có trong toolkit).
- Vẽ nét dần (line draw): `stroke-dasharray = độ dài path`, animate `stroke-dashoffset` từ độ dài → 0 với `ease_out`; cần SVG nội tuyến (không qua `<Img>`).

### Danh sách lợi ích theo nhịp (K22)
Mốc mục i = beat thứ (b0 + i·k) từ danh sách beat (cutting-rhythm.md); mỗi mục: tick vẽ nét 6 khung + chữ trượt vào 8 khung, SFX "tick" đặt đỉnh ở khung tick hoàn tất.

## 4. Đo kiểm
- Mốc vào của icon − `start` từ tương ứng (faster_whisper) trong [0; 3 khung].
- Khung trích ở cuối pha vào, giữa pha giữ, cuối pha ra; xem cạnh khung mẫu.
- `kiem_vai_tro.py` mã ICON1, NHAN1.

## 5. Lỗi hay gặp
- Icon trang trí không gắn lời; icon khác độ dày nét với chữ.
- Mọi phần tử vào cùng một khung, cùng đường cong.
- Nảy (elastic/bounce) cho video BĐS cao cấp → rẻ tiền.

## 6. Nguồn
- K19–K22 trong `HO_SO_KIEN_THUC.md`; Pinterest đợt 2 (`references/nguon-pinterest-caption-mau-motion-2026-11-28.md` của skill BĐS).
- Remotion docs: `spring`, `Img`, `staticFile`; Lucide docs (lucide-static 1.83.0 đã tải, Preference #50).
- Pin 1147…: L04 (logo CK, icon giường chưa bắt được trong khung trích).
