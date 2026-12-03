// Video 122.1C Miếu Gò Xoài (v2) — dựng theo skill video-studio: Remotion + GSAP easing + Lucide SVG + FFmpeg.
// Phong cách mẫu Pinterest 1147010598889097231 (Olaxdigitals): hook chữ to, icon nét mảnh, tour mượt, CTA gọn.
// Tuân thủ HO_SO_KIEN_THUC.md (K01–K36) và bảng màu đo thật từ footage.
import React, {useEffect, useState} from 'react';
import gsap from 'gsap';
import {
	AbsoluteFill,
	Audio,
	Composition,
	OffthreadVideo,
	continueRender,
	delayRender,
	interpolate,
	registerRoot,
	spring,
	staticFile,
	useCurrentFrame,
	useVideoConfig,
} from 'remotion';

const FPS = 30;
const TOTAL_FRAMES = Math.round(36.94 * FPS); // 1108 frames (~36.94s)

// Bảng màu đo thật từ footage (K14–K18)
const NGA = '#F7F2E8';
const CHAMPAGNE = '#E6C69A'; // giá trị, sang trọng, cơ hội (đo gỗ/đèn 0039)
const TROI = '#A4C6E6';      // vị trí, rộng rãi, yên tâm (đo trời 0029/0054)

// GSAP easing curves (deterministic, seek-safe)
const easeOut = gsap.parseEase('power3.out');
const easeExpo = gsap.parseEase('expo.out');
const easeBack = gsap.parseEase('back.out(1.35)');

const FONTS = {
	Anton: 'Anton-Regular.ttf',
	IvySemi: 'SVN-IvyMode-SemiBold.otf',
	IvyItalic: 'SVN-IvyMode-Italic.otf',
	PoppinsMed: 'FZ_Poppins-Medium.ttf',
	PoppinsSemi: 'FZ_Poppins-SemiBold.ttf',
};

// Icon Lucide (ISC, path chuẩn 24x24)
const LUCIDE = {
	mapPin: [
		'M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0',
		{c: [12, 10, 3]},
	],
	home: [
		'M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8',
		'M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z',
	],
	layers: [
		'm12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z',
		'm22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65',
		'm22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65',
	],
	bed: [
		'M2 4v16',
		'M2 8h18a2 2 0 0 1 2 2v10',
		'M2 17h20',
		'M6 8v9',
	],
};

const BONG = '0 6px 26px rgba(0,0,0,0.62), 0 2px 6px rgba(0,0,0,0.72)';

const clamp01 = (v) => Math.max(0, Math.min(1, v));
const prog = (t, a, b) => clamp01((t - a) / Math.max(0.001, b - a));
const outFade = (t, end, dur = 0.22) => 1 - prog(t, end - dur, end);

const useFonts = () => {
	const [h] = useState(() => delayRender('fonts-122-1c'));
	useEffect(() => {
		Promise.all(
			Object.entries(FONTS).map(([name, file]) =>
				new FontFace(name, `url(${staticFile(file)})`).load().then((ff) => document.fonts.add(ff))
			)
		).then(() => continueRender(h));
	}, [h]);
};

// Lớp tối thích ứng sau dải chữ trên nền sáng (K11, không viền đen)
const LopToi = ({opacity}) => (
	<AbsoluteFill
		style={{
			opacity,
			background:
				'linear-gradient(180deg, rgba(10,12,16,0) 11%, rgba(10,12,16,0.44) 22%, rgba(10,12,16,0.42) 39%, rgba(10,12,16,0) 48%)',
			pointerEvents: 'none',
		}}
	/>
);

// Icon Lucide vẽ nét + rơi spring + nhấp nhô nhẹ + vòng tỏa (K19)
const LucideBadge = ({kind, mau, yPct, t, tIn, tOut}) => {
	const f = useCurrentFrame();
	if (t < tIn || t > tOut) return null;
	const ve = easeOut(prog(t, tIn, tIn + 0.45));
	const drop = spring({frame: f - tIn * FPS, fps: FPS, config: {damping: 12, stiffness: 165}});
	const bob = t > tIn + 0.45 ? Math.sin(((t - tIn - 0.45) / 1.15) * Math.PI * 2) * 5.5 : 0;
	const ring = t > tIn + 0.35 ? (t - tIn - 0.35) % 1.1 : 0;
	const op = clamp01(prog(t, tIn, tIn + 0.18)) * outFade(t, tOut, 0.2);
	const topPx = (yPct / 100) * 1920 - 52;

	return (
		<div
			style={{
				position: 'absolute',
				top: topPx,
				width: '100%',
				display: 'flex',
				justifyContent: 'center',
				opacity: op,
				transform: `translateY(${(1 - drop) * -32 + bob}px)`,
			}}
		>
			{ring > 0 && (
				<div
					style={{
						position: 'absolute',
						width: 108,
						height: 108,
						borderRadius: '50%',
						border: `2.5px solid ${mau}`,
						opacity: (1 - ring / 1.1) * 0.55,
						transform: `scale(${0.92 + (ring / 1.1) * 0.52})`,
					}}
				/>
			)}
			<div
				style={{
					width: 104,
					height: 104,
					borderRadius: '50%',
					display: 'flex',
					alignItems: 'center',
					justifyContent: 'center',
					background: 'rgba(14,16,20,0.62)',
					border: `2px solid ${mau}B0`,
					backdropFilter: 'blur(14px) brightness(0.65)',
					boxShadow: '0 8px 26px rgba(0,0,0,0.45)',
				}}
			>
				<svg
					width={56}
					height={56}
					viewBox="0 0 24 24"
					fill="none"
					stroke={mau}
					strokeWidth={1.9}
					strokeLinecap="round"
					strokeLinejoin="round"
					style={{filter: 'drop-shadow(0 3px 8px rgba(0,0,0,0.55))'}}
				>
					{LUCIDE[kind].map((p, i) =>
						typeof p === 'string' ? (
							<path key={i} d={p} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ve} />
						) : (
							<circle
								key={i}
								cx={p.c[0]}
								cy={p.c[1]}
								r={p.c[2]}
								pathLength={1}
								strokeDasharray={1}
								strokeDashoffset={1 - prog(ve, 0.45, 1)}
							/>
						)
					)}
				</svg>
			</div>
		</div>
	);
};

// Chữ lớn Kinetic (Blur-in + GSAP Expo/Back scale + subtle shadow, K07–K12)
const BigTitle = ({text, font = 'Anton', size = 124, mau = NGA, yPct = 24, t, tIn, tOut, depthAlpha = 1}) => {
	if (t < tIn || t > tOut) return null;
	const p = easeExpo(prog(t, tIn, tIn + 0.36));
	const sc = 0.88 + 0.12 * easeBack(prog(t, tIn, tIn + 0.42));
	const blurPx = (1 - p) * 14;
	const op = p * outFade(t, tOut, 0.22) * depthAlpha;
	const topPx = (yPct / 100) * 1920 - size * 0.55;

	return (
		<div
			style={{
				position: 'absolute',
				top: topPx,
				width: '100%',
				textAlign: 'center',
				fontFamily: font,
				fontSize: size,
				color: mau,
				letterSpacing: font === 'Anton' ? 3 : 1,
				textShadow: BONG,
				opacity: op,
				filter: blurPx > 0.2 ? `blur(${blurPx.toFixed(1)}px)` : 'none',
				transform: `translateY(${(1 - p) * 26}px) scale(${sc.toFixed(4)})`,
				lineHeight: 1.05,
			}}
		>
			{text}
		</div>
	);
};

// Nhãn viên kính tối mờ (K11: không dùng nét Light trên nền sáng)
const GlassPill = ({text, font = 'PoppinsMed', size = 32, mau = NGA, yPct = 34, t, tIn, tOut, borderAccent}) => {
	if (t < tIn || t > tOut) return null;
	const p = easeOut(prog(t, tIn, tIn + 0.3));
	const op = p * outFade(t, tOut, 0.2);
	const topPx = (yPct / 100) * 1920 - size * 0.85;
	const bCol = borderAccent || mau;

	return (
		<div
			style={{
				position: 'absolute',
				top: topPx,
				width: '100%',
				display: 'flex',
				justifyContent: 'center',
				opacity: op,
				transform: `translateY(${(1 - p) * 16}px)`,
			}}
		>
			<div
				style={{
					fontFamily: font,
					fontSize: size,
					letterSpacing: font === 'PoppinsMed' ? 3 : 0.5,
					color: mau,
					padding: '13px 32px',
					borderRadius: 999,
					background: 'rgba(14,16,20,0.68)',
					border: `1.8px solid ${bCol}90`,
					backdropFilter: 'blur(16px) brightness(0.6)',
					boxShadow: '0 8px 24px rgba(0,0,0,0.38)',
				}}
			>
				{text}
			</div>
		</div>
	);
};

// Phụ đề động theo từng cụm 0.8–1.8s (K13: 1 từ/cụm cảm xúc nhấn màu sợi + đổi nhịp liên tục)
const SUBS = [
	// Scene 01 (0054, mặt ở 58-65% -> y=50% trên đầu)
	{t0: 0.2, t1: 2.3, y: 50, accent: TROI, text: 'Trục đường hẻm 8m thông cực rộng', kw: 'hẻm 8m thông'},
	{t0: 2.3, t1: 4.5, y: 50, accent: TROI, text: 'Nhà xây mới hoàn toàn 5 tầng', kw: '5 tầng'},
	{t0: 4.5, t1: 6.28, y: 50, accent: TROI, text: 'Thông số đẹp 4×14 nha anh chị', kw: '4×14'},
	// Scene 02 (0029)
	{t0: 6.28, t1: 8.80, y: 58, accent: TROI, text: 'Ngay trục Lê Văn Quới, chợ Gò Xoài', kw: 'Lê Văn Quới'},
	// Scene 03 (0055)
	{t0: 8.80, t1: 10.90, y: 58, accent: CHAMPAGNE, text: 'Mà giá chỉ có hơn 6 tỷ thôi', kw: 'hơn 6 tỷ'},
	{t0: 10.90, t1: 12.48, y: 58, accent: CHAMPAGNE, text: 'Anh chị cùng em xem căn này nha', kw: 'xem căn này'},
	// Scene 04 (0039)
	{t0: 12.48, t1: 14.30, y: 58, accent: CHAMPAGNE, text: 'Tổng diện tích 56 m² xây 5 tầng', kw: '56 m²'},
	{t0: 14.30, t1: 16.08, y: 58, accent: CHAMPAGNE, text: 'Không gian phòng khách tầng lửng', kw: 'tầng lửng'},
	// Scene 05 (0034)
	{t0: 16.08, t1: 19.08, y: 58, accent: CHAMPAGNE, text: 'Chủ tặng đầy đủ nội thất hiện trạng', kw: 'đầy đủ nội thất'},
	// Scene 06 (0031)
	{t0: 19.08, t1: 21.58, y: 58, accent: TROI, text: 'Mỗi phòng ngủ đều có toilet riêng', kw: 'toilet riêng'},
	// Scene 07 (0043)
	{t0: 21.58, t1: 23.60, y: 58, accent: TROI, text: 'Gồm 5 phòng ngủ · 2 sân thượng', kw: '5 phòng ngủ'},
	{t0: 23.60, t1: 25.58, y: 58, accent: TROI, text: 'Thiết kế hiện đại, đón nắng tự nhiên', kw: 'hiện đại'},
	// Scene 08 (0049)
	{t0: 25.58, t1: 28.86, y: 58, accent: TROI, text: 'Sổ hồng riêng · hoàn công đầy đủ', kw: 'Sổ hồng riêng'},
	// Scene 09 (0035)
	{t0: 28.86, t1: 31.66, y: 58, accent: CHAMPAGNE, text: 'Giá chỉ hơn 6 tỷ · vẫn còn thương lượng', kw: 'còn thương lượng'},
	// Scene 10 (0069, mặt ở 43-57% -> y=64% ngang ngực dưới mặt!)
	{t0: 31.66, t1: 34.20, y: 64, accent: CHAMPAGNE, text: 'Anh chị quan tâm nhắn tin cho em ngay', kw: 'nhắn tin'},
	{t0: 34.20, t1: 36.85, y: 64, accent: CHAMPAGNE, text: 'Hoặc để lại bình luận em gửi thông tin nhé', kw: 'bình luận'},
];

const DynamicSubtitle = ({t}) => {
	const item = SUBS.find((s) => t >= s.t0 && t < s.t1);
	if (!item) return null;
	const p = easeOut(prog(t, item.t0, item.t0 + 0.18));
	const op = p * outFade(t, item.t1, 0.12);
	const topPx = (item.y / 100) * 1920 - 34;
	const [pre, post] = item.text.includes(item.kw) ? item.text.split(item.kw) : [item.text, ''];

	return (
		<div
			style={{
				position: 'absolute',
				top: topPx,
				width: '100%',
				display: 'flex',
				justifyContent: 'center',
				opacity: op,
				transform: `translateY(${(1 - p) * 12}px) scale(${(0.96 + 0.04 * p).toFixed(4)})`,
			}}
		>
			<div
				style={{
					fontFamily: 'PoppinsSemi',
					fontSize: 38,
					color: NGA,
					padding: '12px 28px',
					borderRadius: 18,
					background: 'rgba(14,16,20,0.72)',
					backdropFilter: 'blur(12px) brightness(0.65)',
					boxShadow: '0 6px 20px rgba(0,0,0,0.4)',
					whiteSpace: 'nowrap',
				}}
			>
				{pre}
				{item.text.includes(item.kw) && (
					<span style={{color: item.accent, fontFamily: 'Anton', fontSize: 44, letterSpacing: 1.5, margin: '0 4px'}}>
						{item.kw}
					</span>
				)}
				{post}
			</div>
		</div>
	);
};

const Main1221C = () => {
	useFonts();
	const f = useCurrentFrame();
	const t = f / FPS;

	// Lớp tối thích ứng bật nhẹ ở các cảnh có chữ to trên nền sáng (01, 03, 04, 07)
	const darkBand =
		(t >= 1.2 && t <= 6.2 ? 0.85 * prog(t, 1.2, 1.6) * outFade(t, 6.2, 0.25) : 0) +
		(t >= 9.3 && t <= 12.4 ? 0.9 * prog(t, 9.3, 9.7) * outFade(t, 12.4, 0.25) : 0) +
		(t >= 13.4 && t <= 16.0 ? 0.75 * prog(t, 13.4, 13.8) * outFade(t, 16.0, 0.25) : 0) +
		(t >= 21.6 && t <= 25.5 ? 0.75 * prog(t, 21.6, 22.0) * outFade(t, 25.5, 0.25) : 0);

	return (
		<AbsoluteFill style={{background: '#000'}}>
			<OffthreadVideo src={staticFile('base_video.mp4')} muted />
			<Audio src={staticFile('mix_final.wav')} volume={1} />
			<LopToi opacity={clamp01(darkBand)} />

			{/* CẢNH 01 (0.00–6.28): Hook ngoại thất + Icon bản đồ + HẺM 8M THÔNG */}
			<LucideBadge kind="mapPin" mau={TROI} yPct={16.5} t={t} tIn={1.6} tOut={6.2} />
			<BigTitle text="HẺM 8M THÔNG" size={120} mau={TROI} yPct={23.5} t={t} tIn={1.6} tOut={6.2} depthAlpha={0.95} />
			<GlassPill text="MIẾU GÒ XOÀI · 4×14" yPct={32.5} t={t} tIn={2.0} tOut={6.2} borderAccent={TROI} />

			{/* CẢNH 02 (6.28–8.80): Hẻm 8m + Vị trí */}
			<GlassPill text="LÊ VĂN QUỚI · CHỢ GÒ XOÀI" mau={TROI} yPct={20} t={t} tIn={6.5} tOut={8.75} />

			{/* CẢNH 03 (8.80–12.48): Mặt tiền 5 tầng + HƠN 6 TỶ (mẫu pin 1147010598889097231) */}
			<LucideBadge kind="home" mau={CHAMPAGNE} yPct={16.0} t={t} tIn={9.6} tOut={12.4} />
			<BigTitle text="HƠN 6 TỶ" size={148} mau={CHAMPAGNE} yPct={23.5} t={t} tIn={9.6} tOut={12.4} depthAlpha={0.96} />
			<GlassPill text="NHÀ MỚI 5 TẦNG · MẶT TIỀN ĐÁ" yPct={34.5} t={t} tIn={9.9} tOut={12.4} borderAccent={CHAMPAGNE} />

			{/* CẢNH 04 (12.48–16.08): Phòng khách tầng lửng + 56 M² · 5 TẦNG */}
			<LucideBadge kind="layers" mau={CHAMPAGNE} yPct={16.5} t={t} tIn={13.6} tOut={16.0} />
			<BigTitle text="56 M² · 5 TẦNG" size={116} mau={CHAMPAGNE} yPct={24.0} t={t} tIn={13.6} tOut={16.0} />
			<GlassPill text="Phòng khách tầng lửng" font="IvySemi" size={44} yPct={33.5} t={t} tIn={13.9} tOut={16.0} borderAccent={CHAMPAGNE} />

			{/* CẢNH 05 (16.08–19.08): Bếp & Bàn ăn */}
			<GlassPill text="BẾP & BÀN ĂN HIỆN ĐẠI" mau={CHAMPAGNE} yPct={20} t={t} tIn={16.3} tOut={19.0} />

			{/* CẢNH 06 (19.08–21.58): Câu giữ chân giữa video (không riser — K23) */}
			<GlassPill text="Vẫn chưa hết đâu…" font="IvyItalic" size={48} mau={NGA} yPct={24} t={t} tIn={19.4} tOut={21.5} borderAccent={TROI} />

			{/* CẢNH 07 (21.58–25.58): 5 PHÒNG NGỦ + Icon giường (kiểu '4 BED' trong mẫu) */}
			<LucideBadge kind="bed" mau={TROI} yPct={16.5} t={t} tIn={21.9} tOut={25.5} />
			<BigTitle text="5 PHÒNG NGỦ" size={122} mau={TROI} yPct={24.5} t={t} tIn={21.9} tOut={25.5} />
			<GlassPill text="WC RIÊNG · 2 SÂN THƯỢNG" yPct={34.0} t={t} tIn={22.2} tOut={25.5} borderAccent={TROI} />

			{/* CẢNH 08 (25.58–28.86): Sân thượng + Pháp lý */}
			<GlassPill text="SỔ HỒNG RIÊNG · HOÀN CÔNG ĐỦ" mau={TROI} yPct={20} t={t} tIn={25.9} tOut={28.8} />

			{/* CẢNH 09 (28.86–31.66): Nhấn thương lượng */}
			<GlassPill text="CÒN THƯƠNG LƯỢNG" mau={CHAMPAGNE} yPct={22} t={t} tIn={29.1} tOut={31.6} />

			{/* CẢNH 10 (31.66–36.94): Kết người dẫn + Logo + CTA trên đầu (không đè mặt!) */}
			<GlassPill text="HOÀNG DŨNG BĐS · BÌNH TÂN" font="IvySemi" size={38} mau={NGA} yPct={18} t={t} tIn={31.9} tOut={36.9} borderAccent={CHAMPAGNE} />
			<GlassPill text="NHẮN TIN HOẶC BÌNH LUẬN NGAY" mau={CHAMPAGNE} yPct={27} t={t} tIn={32.7} tOut={36.9} />

			{/* Phụ đề động K13 xuyên suốt */}
			<DynamicSubtitle t={t} />
		</AbsoluteFill>
	);
};

registerRoot(() => (
	<Composition
		id="Main1221C"
		component={Main1221C}
		durationInFrames={TOTAL_FRAMES}
		fps={FPS}
		width={1080}
		height={1920}
	/>
));
