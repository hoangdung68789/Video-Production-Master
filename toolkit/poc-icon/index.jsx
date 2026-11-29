// Video thử icon động 5 s (29/11/2026). Nền 0054 6,38–11,38 s đã che biển (nen_0054.py). Mốc = ASR large-v3 + 0,12 s (lệch sớm, MEMORY).
// Icon Lucide (ISC) vẽ nét → rơi nhẹ → nhấp nhô khi lời còn nói (K19). Màu: Dũng duyệt cho bản thử 29/11.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Audio, Composition, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, registerRoot, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const FPS = 30, NGA = '#F7F2E8', TROI = '#A0C7E9', CH = '#E4C59C';
const T = {pin: 1.32, cho: 2.0, doiCanh: 3.24, gia: 3.36, sau: 4.26, hetLoi: 4.72};
const FONTS = {Anton: 'Anton-Regular.ttf', IvySemi: 'SVN-IvyMode-SemiBold.otf', IvyItalic: 'SVN-IvyMode-Italic.otf', Poppins: 'FZ_Poppins-Medium.ttf'};
const ICON = {
	pin: ['M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0', {c: [12, 10, 3]}],
	store: ['M15 21v-5a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v5',
		'M17.774 10.31a1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.451 0 1.12 1.12 0 0 0-1.548 0 2.5 2.5 0 0 1-3.452 0 1.12 1.12 0 0 0-1.549 0 2.5 2.5 0 0 1-3.77-3.248l2.889-4.184A2 2 0 0 1 7 2h10a2 2 0 0 1 1.653.873l2.895 4.192a2.5 2.5 0 0 1-3.774 3.244',
		'M4 10.95V19a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8.05'],
};
const sec = (f) => f / FPS;
const ramp = (t, a, b) => interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const bong = '0 4px 18px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.6)';

const useFonts = () => {
	const [h] = useState(() => delayRender('fonts'));
	useEffect(() => {
		Promise.all(Object.entries(FONTS).map(([n, f]) => new FontFace(n, `url(${staticFile(f)})`).load().then((ff) => document.fonts.add(ff))))
			.then(() => continueRender(h));
	}, [h]);
};

// Lớp tối thích ứng (K11): dải chữ đo trung vị 190–210/255 → alpha = (205−100)/140 × 150/255 ≈ 0,44 như kb60, mép mềm
const LopToi = ({hien}) => (
	<AbsoluteFill style={{opacity: hien, background: 'linear-gradient(180deg, rgba(10,8,6,0) 14%, rgba(10,8,6,.44) 22%, rgba(10,8,6,.44) 50%, rgba(10,8,6,0) 58%)'}} />
);

// Đĩa kính tối sau icon: icon xanh trời không chìm vào nền trời
const Dia = ({size, children}) => (
	<div style={{width: size, height: size, borderRadius: '50%', display: 'flex', alignItems: 'center', justifyContent: 'center',
		background: 'rgba(10,8,6,.42)', backdropFilter: 'blur(14px) brightness(.55)'}}>{children}</div>
);

// Icon vẽ nét: pathLength=1 nên dashoffset 1→0 là vẽ từ đầu tới cuối nét
const Icon = ({hinh, size, mau, ve}) => (
	<svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={mau} strokeWidth={1.9} strokeLinecap="round" strokeLinejoin="round"
		style={{filter: 'drop-shadow(0 4px 10px rgba(0,0,0,.55))', overflow: 'visible'}}>
		{ICON[hinh].map((p, i) => typeof p === 'string'
			? <path key={i} d={p} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ve} />
			: <circle key={i} cx={p.c[0]} cy={p.c[1]} r={p.c[2]} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ramp(ve, 0.5, 1)} />)}
	</svg>
);

// Nhãn: Poppins Medium ngà trên viên kính tối (K11)
const Nhan = ({text, y, hien}) => (
	<div style={{position: 'absolute', top: y, width: '100%', display: 'flex', justifyContent: 'center', opacity: hien, transform: `translateY(${(1 - hien) * 14}px)`}}>
		<div style={{fontFamily: 'Poppins', fontSize: 34, letterSpacing: 9, color: NGA, padding: '14px 34px 12px 43px', borderRadius: 999,
			background: 'rgba(10,8,6,.38)', backdropFilter: 'blur(16px) brightness(.6)'}}>{text}</div>
	</div>
);

const Chu = ({children, y, font, size, mau, hien, extra = {}}) => (
	<div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', fontFamily: font, fontSize: size, color: mau, textShadow: bong,
		opacity: hien, transform: `translateY(${(1 - hien) * 22}px)`, lineHeight: 1, ...extra}}>{children}</div>
);

const IconThu = () => {
	useFonts();
	const f = useCurrentFrame(), {fps} = useVideoConfig(), t = sec(f);
	const raA = 1 - ramp(t, T.doiCanh - 0.12, T.doiCanh + 0.06); // cảnh A rút ngay trước "giá"
	// ghim: vẽ 0,45 s, rơi bằng spring, sau đó nhấp nhô ±6 px nhịp 1,2 s tới hết cảnh A
	const vePin = ramp(t, T.pin, T.pin + 0.45);
	const roi = spring({frame: f - T.pin * fps, fps, config: {damping: 11, stiffness: 160}});
	const nhip = t > T.pin + 0.45 ? Math.sin((t - T.pin - 0.45) / 1.2 * 2 * Math.PI) * 6 : 0;
	const vong = t > T.pin + 0.3 ? ((t - T.pin - 0.3) % 1.0) : 0; // vòng toả dưới chân ghim, lặp 1 s
	const veCho = ramp(t, T.cho, T.cho + 0.35), hienCho = ramp(t, T.cho, T.cho + 0.25);
	const so = spring({frame: f - T.sau * fps, fps, config: {damping: 9, stiffness: 180}});
	const vol = (fr) => 1 - ramp(sec(fr), T.hetLoi - 0.1, T.hetLoi); // cắt lời trước "Anh chị cùng em…"
	return (
		<AbsoluteFill style={{background: '#000'}}>
			<OffthreadVideo src={staticFile('nen_0054.mp4')} volume={vol} />
			<Audio src={staticFile('nhac_nen.wav')} volume={(fr) => 0.12 * ramp(sec(fr), 0, 0.4) * (1 - ramp(sec(fr), 4.5, 5))} />
			<Sequence from={Math.round((T.pin - 0.013) * fps)}><Audio src={staticFile('POP_3_APPEAR_1.wav')} volume={0.5} /></Sequence>
			<Sequence from={Math.round((T.cho - 0.009) * fps)}><Audio src={staticFile('CLICK.wav')} volume={0.4} /></Sequence>
			<Sequence from={Math.round((T.sau - 0.227) * fps)}><Audio src={staticFile('CASH.wav')} volume={0.45} /></Sequence>

			<LopToi hien={ramp(t, T.pin - 0.15, T.pin + 0.1)} />
			{/* CẢNH A — tiện lợi: vị trí */}
			<AbsoluteFill style={{opacity: raA}}>
				<Nhan text="VỊ TRÍ" y={380} hien={ramp(t, T.pin, T.pin + 0.25)} />
				<div style={{position: 'absolute', top: 480, width: '100%', display: 'flex', justifyContent: 'center',
					transform: `translateY(${(1 - roi) * -46 + nhip}px)`, opacity: t >= T.pin ? 1 : 0}}>
					<div style={{position: 'absolute', top: 168, width: 120, height: 30, borderRadius: '50%', border: `3px solid ${TROI}`,
						opacity: (1 - vong) * 0.7 * (vong > 0 ? 1 : 0), transform: `translateY(${-nhip}px) scale(${0.4 + vong})`}} />
					<Dia size={200}><Icon hinh="pin" size={130} mau={TROI} ve={vePin} /></Dia>
				</div>
				<Chu y={735} font="IvySemi" size={104} mau={NGA} hien={ramp(t, T.pin, T.pin + 0.3)}>Lê Văn Quới</Chu>
				<div style={{position: 'absolute', top: 868, width: '100%', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 20,
					opacity: hienCho, transform: `translateY(${(1 - hienCho) * 18}px)`}}>
					<Dia size={104}><Icon hinh="store" size={62} mau={TROI} ve={veCho} /></Dia>
					<span style={{fontFamily: 'IvyItalic', fontSize: 84, color: NGA, textShadow: bong, lineHeight: 1}}>chợ Gò Xoài</span>
				</div>
			</AbsoluteFill>

			{/* CẢNH B — giá trị: nhấn giá */}
			<Nhan text="GIÁ CHỈ HƠN" y={420} hien={ramp(t, T.gia, T.gia + 0.25)} />
			<Chu y={640} font="Anton" size={280} mau={CH} hien={t >= T.sau ? 1 : 0}
				extra={{transform: `scale(${0.6 + 0.4 * so})`, letterSpacing: 4}}>6 TỶ</Chu>
		</AbsoluteFill>
	);
};

registerRoot(() => <Composition id="IconThu" component={IconThu} durationInFrames={150} fps={FPS} width={1080} height={1920} />);
