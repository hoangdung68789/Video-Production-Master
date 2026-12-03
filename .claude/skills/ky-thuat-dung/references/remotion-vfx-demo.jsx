// Dựng thử 9 hiệu ứng thị giác (TC-20261203-06, phần hiệu ứng). Nền là khung mẫu 1100, chỉ để phân tích.
// Mỗi hiệu ứng có tham số chạy theo graph vào–đỉnh–ra (graph-easing.md). Không có chớp trắng, không rung (K04).
import React from 'react';
import {AbsoluteFill, Composition, Easing, Img, Sequence, interpolate, random, registerRoot, staticFile, useCurrentFrame} from 'remotion';

const P = (f) => staticFile(`typo-thu/${f}`);
const A = P('nen1100_13.0.jpg'), B = P('nen1100_4.0.jpg');
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const D = 45;
const io = Easing.bezier(0.65, 0, 0.35, 1);
const anh = {position: 'absolute', width: 540, height: 960, objectFit: 'cover'};
const Nhan = ({t}) => <div style={{position: 'absolute', bottom: 18, left: 0, right: 0, textAlign: 'center', font: '600 15px sans-serif',
	color: '#fff', background: 'rgba(0,0,0,.6)', padding: 6}}>{t}</div>;
// đỉnh giữa cảnh: 0 → 1 → 0
const dinh = (f, a, m, b) => interpolate(f, [a, m, b], [0, 1, 0], {easing: io, ...C});

// 1. Nhòe chuyển động theo hướng: độ nhòe = k · tốc độ (k 0,35)
const NhoeHuong = () => {
	const f = useCurrentFrame();
	const x = interpolate(f, [8, 22], [0, -540], {easing: io, ...C});
	const v = Math.abs(interpolate(f + 1, [8, 22], [0, -540], {easing: io, ...C}) - x); // px/khung
	return <AbsoluteFill><svg width="0" height="0"><filter id="mh"><feGaussianBlur stdDeviation={`${0.35 * v} 0`} /></filter></svg>
		<div style={{position: 'absolute', inset: 0, transform: `translateX(${x}px)`, filter: 'url(#mh)'}}>
			<Img src={A} style={anh} /><Img src={B} style={{...anh, left: 540}} /></div>
		<Nhan t={`Nhòe hướng · σx = 0,35 × ${v.toFixed(0)} px/khung`} /></AbsoluteFill>;
};

// 2. Nhòe phóng (zoom blur): 8 bản phóng dần, mờ dần, cộng sáng
const ZoomBlur = () => {
	const f = useCurrentFrame(); const k = dinh(f, 6, 20, 34);
	return <AbsoluteFill><Img src={A} style={{...anh, transform: `scale(${1 + 0.25 * k})`}} />
		{Array.from({length: 8}, (_, i) => <Img key={i} src={A} style={{...anh, opacity: 0.22 * k, mixBlendMode: 'screen',
			transform: `scale(${1 + 0.25 * k + (i + 1) * 0.025 * k})`}} />)}
		<Nhan t={`Nhòe phóng · 8 lớp × 2,5 % · cường độ ${k.toFixed(2)}`} /></AbsoluteFill>;
};

// 3. Chuyển cảnh mờ nét (defocus): blur 0→18→0, đổi cảnh ở đỉnh
const Defocus = () => {
	const f = useCurrentFrame(); const k = dinh(f, 6, 22, 38);
	return <AbsoluteFill><Img src={f < 22 ? A : B} style={{...anh, filter: `blur(${18 * k}px) brightness(${1 + 0.15 * k})`,
		transform: `scale(${1 + 0.04 * k})`}} /><Nhan t={`Mờ nét chuyển cảnh · blur ${(18 * k).toFixed(1)} px · đổi ảnh ở đỉnh`} /></AbsoluteFill>;
};

// 4. Chữ hiện qua kính/nước: feTurbulence + feDisplacementMap, scale 40→0
const Kinh = () => {
	const f = useCurrentFrame(); const s = interpolate(f, [4, 16], [40, 0], {easing: Easing.out(Easing.cubic), ...C});
	return <AbsoluteFill><Img src={A} style={{...anh, filter: 'brightness(.6)'}} />
		<svg width="0" height="0"><filter id="kinh"><feTurbulence type="fractalNoise" baseFrequency="0.02 0.06" numOctaves="2" seed={3} />
			<feDisplacementMap in="SourceGraphic" scale={s} xChannelSelector="R" yChannelSelector="G" /></filter></svg>
		<div style={{position: 'absolute', top: 400, width: 540, textAlign: 'center', font: '900 88px sans-serif', color: '#fff',
			filter: 'url(#kinh)', opacity: interpolate(f, [4, 12], [0, 1], C)}}>LUXURY</div>
		<Nhan t={`Kính/nước · displacement ${s.toFixed(0)} → 0 trong 12 khung`} /></AbsoluteFill>;
};

// 5. Bloom: bản sáng ngưỡng + blur, cộng sáng (screen)
const Bloom = () => {
	const f = useCurrentFrame(); const k = dinh(f, 4, 22, 40);
	return <AbsoluteFill><Img src={A} style={anh} />
		<Img src={A} style={{...anh, filter: 'brightness(1.4) contrast(3) saturate(1.2) blur(14px)', mixBlendMode: 'screen', opacity: 0.8 * k}} />
		<Nhan t={`Bloom · ngưỡng contrast 3 + blur 14 · screen ${(0.8 * k).toFixed(2)}`} /></AbsoluteFill>;
};

// 6. Light leak: vệt sáng cam trôi chéo, screen
const LightLeak = () => {
	const f = useCurrentFrame(); const k = dinh(f, 2, 20, 42); const x = interpolate(f, [0, D], [-30, 110], C);
	return <AbsoluteFill><Img src={A} style={anh} />
		<AbsoluteFill style={{background: `radial-gradient(60% 45% at ${x}% 30%, rgba(255,150,60,.95), rgba(255,60,40,.35) 45%, transparent 75%)`,
			mixBlendMode: 'screen', opacity: k}} /><Nhan t={`Light leak · cam #FF963C trôi ${x.toFixed(0)} % · screen ${k.toFixed(2)}`} /></AbsoluteFill>;
};

// 7. Tách màu (chromatic aberration): kênh R lệch phải, B lệch trái
const TachMau = () => {
	const f = useCurrentFrame(); const d = 8 * dinh(f, 6, 18, 30);
	return <AbsoluteFill><svg width="0" height="0"><filter id="ca" x="-5%" width="110%">
		<feColorMatrix in="SourceGraphic" type="matrix" values="1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0" result="r" /><feOffset in="r" dx={d} result="r2" />
		<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 1 0" result="g" />
		<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 1 0" result="b" /><feOffset in="b" dx={-d} result="b2" />
		<feBlend in="r2" in2="g" mode="screen" result="rg" /><feBlend in="rg" in2="b2" mode="screen" /></filter></svg>
		<Img src={A} style={{...anh, filter: 'url(#ca)'}} /><Nhan t={`Tách màu · R +${d.toFixed(1)} px, B −${d.toFixed(1)} px`} /></AbsoluteFill>;
};

// 8. Vignette + grain: tối mép + nhiễu đổi seed mỗi khung, overlay
const VignetteGrain = () => {
	const f = useCurrentFrame();
	return <AbsoluteFill><Img src={A} style={anh} />
		<AbsoluteFill style={{background: 'radial-gradient(75% 60% at 50% 50%, transparent 55%, rgba(0,0,0,.65))'}} />
		<svg width="540" height="960" style={{position: 'absolute', mixBlendMode: 'overlay', opacity: 0.45}}>
			<filter id="hat"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed={Math.floor(random(f) * 1000)} />
				<feColorMatrix type="saturate" values="0" /></filter><rect width="540" height="960" filter="url(#hat)" /></svg>
		<Nhan t="Vignette 0,65 mép + grain overlay 0,45 · seed đổi mỗi khung" /></AbsoluteFill>;
};

// 9. Che riêng tư bám vật: bbox nội suy theo keyframe, mở rộng 15 %, blur 20
const CheRiengTu = () => {
	const f = useCurrentFrame();
	const k = [[0, 150, 560], [22, 250, 520], [44, 330, 600]]; // [khung, x, y] giả lập vật đi qua
	const x = interpolate(f, k.map((a) => a[0]), k.map((a) => a[1]), C), y = interpolate(f, k.map((a) => a[0]), k.map((a) => a[2]), C);
	const w = 120 * 1.15, h = 70 * 1.15;
	return <AbsoluteFill><Img src={A} style={anh} />
		<Img src={A} style={{...anh, filter: 'blur(20px)', clipPath: `inset(${y}px ${540 - x - w}px ${960 - y - h}px ${x}px round 8px)`}} />
		<Nhan t={`Che bám vật · bbox ${w.toFixed(0)}×${h.toFixed(0)} (+15 %) · blur 20 · 3 keyframe`} /></AbsoluteFill>;
};

const CANH = [NhoeHuong, ZoomBlur, Defocus, Kinh, Bloom, LightLeak, TachMau, VignetteGrain, CheRiengTu];
const Vfx = () => <AbsoluteFill style={{background: '#000'}}>{CANH.map((X, i) => <Sequence key={i} from={i * D} durationInFrames={D}><X /></Sequence>)}</AbsoluteFill>;
registerRoot(() => <Composition id="VfxThu" component={Vfx} durationInFrames={CANH.length * D} fps={30} width={540} height={960} />);
