// WF01 Bước 2 (Vòng 3 — tọa độ đo pixel chính xác):
// - Khung 0054: "HẺM RỘNG / 8M THÔNG" (size 78, left 665) lọt trọn trong vùng trời thoáng, số 8 không bị cắt.
// - Khung 0055: "HƠN 6 TỶ" (top 1030, size 102) + nhãn (top 1146, size 26) nằm gọn 100% trên dải đá đen dưới 3 bóng đèn tròn (y=1028..1185).
import React, {useEffect, useState} from 'react';
import gsap from 'gsap';
import {
	AbsoluteFill,
	Composition,
	continueRender,
	delayRender,
	registerRoot,
	staticFile,
	useCurrentFrame,
} from 'remotion';

const FPS = 30;
const TOTAL_FRAMES = 180;

const NGA = '#F7F2E8';
const CHAMPAGNE = '#E6C69A';

const easeExpo = gsap.parseEase('expo.out');
const easeBack = gsap.parseEase('back.out(1.25)');
const easeOut = gsap.parseEase('power3.out');

const FONTS = {
	Anton: 'Anton-Regular.ttf',
	PoppinsMed: 'FZ_Poppins-Medium.ttf',
	IvySemi: 'SVN-IvyMode-SemiBold.otf',
};

const BONG = '0 8px 28px rgba(0,0,0,0.48), 0 2px 6px rgba(0,0,0,0.45)';

const clamp01 = (v) => Math.max(0, Math.min(1, v));
const prog = (t, a, b) => clamp01((t - a) / Math.max(0.001, b - a));
const outFade = (t, end, d = 0.20) => 1 - prog(t, end - d, end);

const useFonts = () => {
	const [h] = useState(() => delayRender('proto-wf01-fonts'));
	useEffect(() => {
		Promise.all(
			Object.entries(FONTS).map(([name, file]) =>
				new FontFace(name, `url(${staticFile(file)})`).load().then((ff) => document.fonts.add(ff))
			)
		).then(() => continueRender(h));
	}, [h]);
};

const ProtoMaskedText = () => {
	useFonts();
	const f = useCurrentFrame();
	const t = f / FPS;

	const show1 = t >= 0.15 && t <= 1.88;
	const p1 = easeExpo(prog(t, 0.15, 0.55));
	const sc1 = 0.90 + 0.10 * easeBack(prog(t, 0.15, 0.60));
	const op1 = p1 * outFade(t, 1.88, 0.20) * 0.96;
	const blur1 = (1 - p1) * 14 + prog(t, 1.66, 1.88) * 8;

	const show2 = t >= 1.85 && t <= 3.58;
	const p2 = easeExpo(prog(t, 1.85, 2.25));
	const sc2 = 0.90 + 0.10 * easeBack(prog(t, 1.85, 2.30));
	const op2 = p2 * outFade(t, 3.58, 0.22) * 0.96;
	const blur2 = (1 - p2) * 14;

	return (
		<AbsoluteFill style={{background: 'transparent'}}>
			{show1 && (
				<div
					style={{
						position: 'absolute',
						top: 300,
						left: 665,
						right: 25,
						display: 'flex',
						flexDirection: 'column',
						alignItems: 'center',
						opacity: op1,
						filter: blur1 > 0.2 ? `blur(${blur1.toFixed(1)}px)` : 'none',
						transform: `translateY(${((1 - p1) * 24).toFixed(1)}px) scale(${sc1.toFixed(4)})`,
					}}
				>
					<div
						style={{
							fontFamily: 'PoppinsMed',
							fontSize: 25,
							letterSpacing: 6,
							color: NGA,
							textShadow: BONG,
							marginBottom: 8,
						}}
					>
						HẺM RỘNG
					</div>
					<div
						style={{
							fontFamily: 'Anton',
							fontSize: 78,
							letterSpacing: 2,
							color: NGA,
							lineHeight: 0.98,
							textShadow: BONG,
							whiteSpace: 'nowrap',
						}}
					>
						8M THÔNG
					</div>
				</div>
			)}

			{show2 && (
				<div
					style={{
						position: 'absolute',
						top: 300,
						left: 650,
						right: 30,
						display: 'flex',
						flexDirection: 'column',
						alignItems: 'center',
						opacity: op2,
						filter: blur2 > 0.2 ? `blur(${blur2.toFixed(1)}px)` : 'none',
						transform: `translateY(${((1 - p2) * 24).toFixed(1)}px) scale(${sc2.toFixed(4)})`,
					}}
				>
					<div
						style={{
							fontFamily: 'PoppinsMed',
							fontSize: 28,
							letterSpacing: 6,
							color: NGA,
							textShadow: BONG,
							marginBottom: 10,
						}}
					>
						NHÀ XÂY MỚI
					</div>
					<div
						style={{
							fontFamily: 'Anton',
							fontSize: 116,
							letterSpacing: 3,
							color: NGA,
							lineHeight: 0.98,
							textShadow: BONG,
							whiteSpace: 'nowrap',
						}}
					>
						5 TẦNG
					</div>
				</div>
			)}
		</AbsoluteFill>
	);
};

const ProtoFgAccent = () => {
	useFonts();
	const f = useCurrentFrame();
	const t = f / FPS;

	const show = t >= 3.72 && t <= 5.98;
	const p = easeExpo(prog(t, 3.72, 4.14));
	const sc = 0.88 + 0.12 * easeBack(prog(t, 3.72, 4.24));
	const blurPx = (1 - p) * 14;
	const op = p * outFade(t, 5.98, 0.18);

	const pSub = easeOut(prog(t, 4.18, 4.55));
	const opSub = pSub * outFade(t, 5.98, 0.18);

	return (
		<AbsoluteFill style={{background: 'transparent'}}>
			{show && (
				<>
					<div
						style={{
							position: 'absolute',
							top: 1030, // hoàn toàn dưới mép trần trắng (y=1020) -> không dính bóng đèn tròn!
							left: 65,
							right: 65,
							textAlign: 'center',
							fontFamily: 'Anton',
							fontSize: 102,
							color: CHAMPAGNE,
							letterSpacing: 5,
							lineHeight: 1.0,
							textShadow: '0 8px 30px rgba(0,0,0,0.88), 0 2px 8px rgba(0,0,0,0.92)',
							opacity: op,
							filter: blurPx > 0.2 ? `blur(${blurPx.toFixed(1)}px)` : 'none',
							transform: `translateY(${((1 - p) * 20).toFixed(1)}px) scale(${sc.toFixed(4)})`,
						}}
					>
						HƠN 6 TỶ
					</div>
					<div
						style={{
							position: 'absolute',
							top: 1146, // trên băng đá đen phía trên khung kính tầng 1 (y=1185)
							left: 65,
							right: 65,
							textAlign: 'center',
							fontFamily: 'PoppinsMed',
							fontSize: 26,
							letterSpacing: 6,
							color: NGA,
							textShadow: '0 4px 18px rgba(0,0,0,0.94), 0 1px 4px rgba(0,0,0,0.96)',
							opacity: opSub,
							transform: `translateY(${((1 - pSub) * 12).toFixed(1)}px)`,
						}}
					>
						MIẾU GÒ XOÀI · 4×14 · 5 TẦNG
					</div>
				</>
			)}
		</AbsoluteFill>
	);
};

registerRoot(() => (
	<>
		<Composition
			id="ProtoMaskedText"
			component={ProtoMaskedText}
			durationInFrames={TOTAL_FRAMES}
			fps={FPS}
			width={1080}
			height={1920}
		/>
		<Composition
			id="ProtoFgAccent"
			component={ProtoFgAccent}
			durationInFrames={TOTAL_FRAMES}
			fps={FPS}
			width={1080}
			height={1920}
		/>
	</>
));
