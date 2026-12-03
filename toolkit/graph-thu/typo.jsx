// Dựng lại 8 kỹ thuật chữ đo từ video mẫu (TC-20261203-06, typography). Màu lấy từ studio/scripts/boc_chu.py
// (studio/knowledge/mau-da-phan-tich/typo/boc_chu_10_khung.json). Nền là khung mẫu 1100 @13 s, chỉ để phân tích.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Composition, Easing, Img, Sequence, continueRender, delayRender, interpolate, registerRoot, spring,
	staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const P = (f) => staticFile(`typo-thu/${f}`);
const FONT = {Impact: 'UTM Impact.ttf', Mont: 'Montserrat-Black.ttf', Pop: 'FZ Poppins-Bold.ttf', PopX: 'FZ Poppins-ExtraBold.ttf',
	Play: 'PlayfairDisplay-BoldItalic.ttf', Bahn: 'bahnschrift.ttf', Geo: 'georgia.ttf'};
const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const NEN = P('nen1100_13.0.jpg');
const D = 54; // khung mỗi cảnh

const useFonts = () => {
	const [h] = useState(() => delayRender('font'));
	useEffect(() => {
		Promise.all(Object.entries(FONT).map(([k, f]) => new FontFace(k, `url("${P('fonts/' + f)}")`).load().then((x) => document.fonts.add(x))))
			.then(() => continueRender(h));
	}, [h]);
};
const vao = (f, a, b, e = Easing.bezier(0.16, 1, 0.3, 1)) => interpolate(f, [a, b], [0, 1], {easing: e, ...C});
const Nen = ({toi = 0, mo = 0}) => <Img src={NEN} style={{position: 'absolute', width: 540, height: 960, filter: `brightness(${1 - toi}) blur(${mo}px)`}} />;
const Nhan = ({t}) => <div style={{position: 'absolute', bottom: 18, left: 0, right: 0, textAlign: 'center', font: '600 15px Bahn',
	color: '#fff', background: 'rgba(0,0,0,.55)', padding: 6}}>{t}</div>;

// 1. 1023: số neon nghiêng đặc, quầng sáng màu chữ, nền tối 60 % + lưới trắng mảnh
const Neon = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 9);
	const luoi = 'linear-gradient(rgba(255,255,255,.22) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.22) 1px,transparent 1px)';
	return <AbsoluteFill><Nen toi={0.6} /><AbsoluteFill style={{backgroundImage: luoi, backgroundSize: '54px 54px'}} />
		<div style={{position: 'absolute', top: 190, width: 540, textAlign: 'center', font: '92px Impact', color: '#32FAA4',
			transform: `skewX(-9deg) scale(${0.6 + 0.4 * p})`, opacity: p,
			textShadow: '0 0 6px rgba(50,250,164,.9),0 0 22px rgba(50,250,164,.6),0 0 44px rgba(50,250,164,.35)'}}>2 MILLION</div>
		<Nhan t="1023 · neon #32FAA4 + glow 3 lớp · nền tối 60 % + lưới" /></AbsoluteFill>;
};

// 2. 1023: hộp phụ đề trắng bo góc, chữ xanh #1B7DE8, từ hiện dần theo lời
const Karaoke = () => {
	const f = useCurrentFrame(); const tu = '500,000 up to 2 million.'.split(' ');
	return <AbsoluteFill><Nen toi={0.6} />
		<div style={{position: 'absolute', top: 640, left: 50, right: 50, display: 'flex', justifyContent: 'center'}}>
			<div style={{background: '#F9F9F6', borderRadius: 12, padding: '8px 16px', font: '30px Pop', color: '#1B7DE8',
				transform: `scale(${spring({frame: f, fps: 30, config: {damping: 15}})})`}}>
				{tu.map((w, i) => <span key={i} style={{opacity: f >= 4 + i * 6 ? 1 : 0}}>{w} </span>)}</div></div>
		<Nhan t="1023 · hộp #F9F9F6 bo 12 · chữ #1B7DE8 · từ theo lời 6 khung/từ" /></AbsoluteFill>;
};

// 3. 774: chữ lấp ảnh (background-clip:text) + gradient chồng lên
const LapAnh = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 12);
	return <AbsoluteFill><Nen />
		<div style={{position: 'absolute', top: 360, width: 540, textAlign: 'center', font: '150px Impact', lineHeight: 1,
			backgroundImage: `linear-gradient(180deg,rgba(225,230,120,.85),rgba(110,103,69,.6)),url(${NEN})`, backgroundSize: '540px 960px',
			backgroundPosition: `0 ${-360 + (1 - p) * 40}px`, WebkitBackgroundClip: 'text', color: 'transparent',
			filter: 'drop-shadow(0 4px 10px rgba(0,0,0,.45))', clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`}}>Buyers</div>
		<Nhan t="774 · chữ lấp ảnh + gradient #E1E678→#6E6745 · lộ trái→phải" /></AbsoluteFill>;
};

// 4. 1100: chữ kim loại vàng SAU người (người tách GrabCut đè lên), có vệt sáng lướt
const SauNguoi = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 10); const s = interpolate(f, [10, 40], [-60, 160], C);
	return <AbsoluteFill><Nen />
		<div style={{position: 'absolute', top: 205, width: 540, textAlign: 'center', font: '170px Mont', letterSpacing: -4,
			backgroundImage: `linear-gradient(100deg,transparent ${s - 12}%,rgba(255,255,240,.95) ${s}%,transparent ${s + 12}%),` +
				'linear-gradient(180deg,#F2E9B8 0%,#CBC198 45%,#8E8455 55%,#D8CFA2 100%)',
			WebkitBackgroundClip: 'text', color: 'transparent', opacity: p, transform: `translateY(${(1 - p) * 30}px)`,
			filter: 'drop-shadow(0 3px 0 #6b6440) drop-shadow(0 8px 14px rgba(0,0,0,.35))'}}>the</div>
		<Img src={P('nguoi1100_13.png')} style={{position: 'absolute', width: 540, height: 960}} />
		<Nhan t="1100 · vàng kim #CBC198 gradient 4 điểm + vệt sáng · người đè lên chữ" /></AbsoluteFill>;
};

// 5. 1100: chữ trắng tròn đậm, mờ→nét + quầng sáng mềm
const MoNet = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 14);
	return <AbsoluteFill><Nen />
		<div style={{position: 'absolute', top: 470, width: 540, textAlign: 'center', font: '64px PopX', color: '#F4ECE8',
			filter: `blur(${(1 - p) * 14}px)`, opacity: p, transform: `scale(${1.25 - 0.25 * p})`,
			textShadow: '0 0 18px rgba(255,255,255,.55)'}}>hours</div>
		<Nhan t="1100 · trắng ấm #E7DCD8 · blur 14→0 px + scale 1,25→1 · glow mềm" /></AbsoluteFill>;
};

// 6. 442: serif chữ hoa giãn rộng, đen trên trời
const Gian = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 30, Easing.bezier(0.33, 0, 0.2, 1));
	return <AbsoluteFill><Nen mo={0} />
		<div style={{position: 'absolute', top: 90, width: 540, textAlign: 'center', color: '#141416', opacity: Math.min(1, p * 2)}}>
			<div style={{font: '34px Geo', letterSpacing: 4}}>I AM</div>
			<div style={{font: '68px Geo', letterSpacing: `${0.1 + 0.18 * p}em`, marginRight: `-${0.1 + 0.18 * p}em`}}>TESSA</div></div>
		<Nhan t="442 · serif hoa #141416 · tracking 0,10→0,28 em · chữ nhỏ trên chữ lớn" /></AbsoluteFill>;
};

// 7. 991: chữ 3D đùn khối đứng trong phối cảnh + viền neon đỏ trên mặt đất
const Khoi = () => {
	const f = useCurrentFrame(); const p = vao(f, 0, 16);
	const day = Array.from({length: 14}, (_, i) => `0 ${i + 1}px 0 hsl(40,3%,${62 - i * 2.5}%)`).join(',');
	return <AbsoluteFill><Nen toi={0.15} /><AbsoluteFill style={{perspective: 700}}>
		<div style={{position: 'absolute', top: 560, left: 70, width: 400, height: 170, border: '3px solid #ff3b3b', borderRadius: 4,
			boxShadow: '0 0 12px #ff2a2a,inset 0 0 12px #ff2a2a', transform: 'rotateX(68deg)', opacity: p}} />
		<div style={{position: 'absolute', top: 470, width: 540, textAlign: 'center', font: '120px Mont', color: '#DBD8DB',
			transform: `rotateX(18deg) rotateY(-14deg) translateY(${(1 - p) * 120}px)`, textShadow: day + ',0 26px 22px rgba(0,0,0,.5)'}}>
			220m<sup style={{fontSize: 56}}>2</sup></div></AbsoluteFill>
		<Nhan t="991 · chữ #DBD8DB đùn 14 lớp bóng · xoay phối cảnh · khung neon đỏ" /></AbsoluteFill>;
};

// 8. 692: chồng nhiều font/màu theo vai chữ (chữ khoá to, chữ nối nhỏ)
const Chong = () => {
	const f = useCurrentFrame(); const {fps} = useVideoConfig();
	const w = [['Here\'s', '62px PopX', '#F6F7F7', 0], ['the', '26px Pop', '#fff', 5], ['key', '64px PopX', '#E58213', 9], ['to', '26px Pop', '#fff', 13],
		['luck', '60px PopX', '#E96FED', 17]];
	const sp = (d) => spring({frame: f - d, fps, config: {damping: 12, stiffness: 180}});
	return <AbsoluteFill><Nen toi={0.25} />
		<div style={{position: 'absolute', top: 150, width: 540, textAlign: 'center', lineHeight: 1}}>
			<div style={{...st(w[0]), transform: `scale(${sp(0)})`}}>{w[0][0]}</div>
			<div>{w.slice(1).map((x) => <span key={x[0]} style={{...st(x), display: 'inline-block', margin: '0 3px', transform: `translateY(${(1 - sp(x[3])) * 40}px)`, opacity: Math.min(1, sp(x[3]))}}>{x[0]}</span>)}</div>
			<div style={{font: '70px PopX', marginTop: 140, backgroundImage: 'linear-gradient(90deg,#4FE3F0,#2BB3A8)', WebkitBackgroundClip: 'text', color: 'transparent',
				opacity: Math.min(1, sp(24)), filter: 'drop-shadow(0 3px 6px rgba(0,0,0,.4))'}}>in 2026</div></div>
		<Nhan t="692 · chữ khoá to màu riêng, chữ nối nhỏ trắng · bật spring lệch 4 khung" /></AbsoluteFill>;
};
const st = ([, font, color]) => ({font, color, textShadow: '0 3px 8px rgba(0,0,0,.45)'});

const CANH = [Neon, Karaoke, LapAnh, SauNguoi, MoNet, Gian, Khoi, Chong];
const Typo = () => {
	useFonts();
	return <AbsoluteFill style={{background: '#000'}}>{CANH.map((X, i) => <Sequence key={i} from={i * D} durationInFrames={D}><X /></Sequence>)}</AbsoluteFill>;
};
registerRoot(() => <Composition id="TypoThu" component={Typo} durationInFrames={CANH.length * D} fps={30} width={540} height={960} />);
