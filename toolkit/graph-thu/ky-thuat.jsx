// Chạy thử các đoạn code trong .claude/skills/ky-thuat-dung/references (TC-20261203-06): chữ từng ký tự mờ→sắc,
// icon spring + idle, stagger, chuẩn bị+vượt đích, đường cung, whip có nhòe SVG theo tốc độ.
import React from 'react';
import {AbsoluteFill, Composition, Easing, Img, interpolate, registerRoot, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'};
const Chu = ({text, batDau, co, dam}) => {
	const f = useCurrentFrame(); const {fps} = useVideoConfig();
	return <span style={{fontSize: co, fontWeight: dam}}>{[...text.normalize('NFC')].map((c, i) => {
		const p = interpolate(f, [batDau + i * 1.2, batDau + i * 1.2 + 0.25 * fps], [0, 1], {easing: Easing.bezier(0, 0, 2 / 3, 1), ...C});
		return <span key={i} style={{opacity: p, filter: `blur(${(1 - p) * 12}px)`, display: 'inline-block', whiteSpace: 'pre',
			transform: `translateY(${(1 - p) * 0.15 * co}px)`}}>{c}</span>;
	})}</span>;
};
const Icon = ({vao, ra}) => {
	const f = useCurrentFrame(); const {fps} = useVideoConfig();
	const s = spring({frame: f - vao, fps, config: {damping: 14}});
	const o = interpolate(f, [ra - 6, ra], [1, 0], {easing: Easing.bezier(1 / 3, 0, 1, 1), ...C});
	const tho = 1 + 0.02 * Math.sin((f - vao) / fps * Math.PI * 2 * (72 / 60));
	return <Img src={staticFile('graph-thu/bed-double.svg')} style={{width: 96, opacity: Math.min(s, 1) * o,
		transform: `scale(${(0.6 + 0.4 * s) * tho})`, filter: 'invert(1) drop-shadow(0 2px 6px rgba(0,0,0,.35))'}} />;
};
const Stagger = ({batDau}) => {
	const f = useCurrentFrame(); const {fps} = useVideoConfig();
	return ['4 phòng ngủ', 'Sân vườn', 'Gần trường'].map((it, i) => {
		const s = spring({frame: f - (batDau + i * 3), fps, config: {damping: 200}});
		return <div key={i} style={{opacity: s, transform: `translateY(${(1 - s) * 40}px)`, fontSize: 34, color: '#fff'}}>{it}</div>;
	});
};
const Cung = ({a, b}) => { // chuẩn bị + vượt đích, đi theo cung, xoay theo hướng
	const f = useCurrentFrame();
	const t = interpolate(f, [a, b], [0, 1], {easing: Easing.bezier(0.36, -0.2, 0.3, 1.15), ...C});
	const P0 = {x: 40, y: 860}, P1 = {x: 270, y: 500}, P2 = {x: 470, y: 760};
	const x = (1 - t) ** 2 * P0.x + 2 * (1 - t) * t * P1.x + t ** 2 * P2.x;
	const y = (1 - t) ** 2 * P0.y + 2 * (1 - t) * t * P1.y + t ** 2 * P2.y;
	const g = Math.atan2(2 * (1 - t) * (P1.y - P0.y) + 2 * t * (P2.y - P1.y), 2 * (1 - t) * (P1.x - P0.x) + 2 * t * (P2.x - P1.x));
	return <div style={{position: 'absolute', left: x - 12, top: y - 12, width: 24, height: 24, background: '#f5c26b', transform: `rotate(${g}rad)`}} />;
};
const W = 540, N = 60, T = 3;
const wipX = (f) => -interpolate(f, [N - T, N - 1], [0, 1], {easing: Easing.bezier(1 / 3, 0, 1, 1), ...C}) * 1.2 * W;
const Nen = ({src, x, blur}) => (
	<AbsoluteFill style={{overflow: 'hidden'}}>
		<Img src={staticFile(src)} style={{position: 'absolute', left: -630 + x, top: -320, width: 1800, height: 1600, filter: blur ? `url(#${blur})` : undefined}} />
	</AbsoluteFill>
);
const Thu = () => {
	const f = useCurrentFrame();
	const x = wipX(f); const v = Math.abs(x - wipX(f - 1));
	const pB = interpolate(f, [N, N + T], [1, 0], {easing: Easing.bezier(0.05, 0.7, 0.1, 1), ...C});
	const vB = Math.abs(pB - interpolate(f - 1, [N, N + T], [1, 0], {easing: Easing.bezier(0.05, 0.7, 0.1, 1), ...C})) * 1.2 * W;
	return <AbsoluteFill style={{background: '#000', fontFamily: 'Arial, sans-serif', color: '#fff'}}>
		<svg width="0" height="0"><filter id="whipA"><feGaussianBlur stdDeviation={`${v * 0.35} 0`} /></filter>
			<filter id="whipB"><feGaussianBlur stdDeviation={`${vB * 0.35} 0`} /></filter></svg>
		{f < N ? <Nen src="graph-thu/nen0.png" x={x} blur="whipA" /> : <Nen src="graph-thu/nen2.png" x={pB * 1.2 * W} blur="whipB" />}
		{f < N - T && <div style={{position: 'absolute', top: 180, width: '100%', textAlign: 'center'}}>
			<Chu text="NGÔI NHÀ " batDau={4} co={58} dam={800} /><br /><Chu text="đáng sống" batDau={16} co={26} dam={400} /></div>}
		{f < N - T && <div style={{position: 'absolute', top: 420, left: 60}}><Icon vao={20} ra={N - T} /></div>}
		{f < N - T && <div style={{position: 'absolute', top: 430, left: 190}}><Stagger batDau={24} /></div>}
		{f >= N && <Cung a={N + 4} b={N + 28} />}
	</AbsoluteFill>;
};
registerRoot(() => <Composition id="KyThuatThu" component={Thu} durationInFrames={N + 30} fps={30} width={540} height={960} />);
