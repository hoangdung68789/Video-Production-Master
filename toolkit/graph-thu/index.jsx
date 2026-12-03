// Bằng chứng cách làm graph trong Remotion (TC-20261203-06). Dựng xong đo bằng studio/scripts/do_graph_chuyen_dong.py.
import React from 'react';
import {AbsoluteFill, Composition, Easing, Img, interpolate, registerRoot, Sequence, staticFile, useCurrentFrame} from 'remotion';

const N = 60; // khung mỗi shot
// zoom "đều mắt": nội suy trong không gian log (giống GSAP expoScale)
const zoomLog = (frame, s0, s1, easing) =>
	Math.exp(interpolate(frame, [0, N - 1], [Math.log(s0), Math.log(s1)], {easing, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));

const Shot = ({src, transform}) => (
	<AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
		<Img src={staticFile(src)} style={{position: 'absolute', left: '50%', top: '50%', width: 1800, height: 1600, marginLeft: -900, marginTop: -800, transform}} />
	</AbsoluteFill>
);

const DayTha = () => { // đẩy rồi thả: bezier(0.05,0.7,0.1,1) trên zoom log 1→1.5
	const f = useCurrentFrame();
	return <Shot src="graph-thu/nen0.png" transform={`scale(${zoomLog(f, 1, 1.5, Easing.bezier(0.05, 0.7, 0.1, 1))})`} />;
};
const ZoomTuyenTinh = () => { // lỗi hay gặp: scale tuyến tính 1→2.2 (mắt thấy chậm dần)
	const f = useCurrentFrame();
	return <Shot src="graph-thu/nen1.png" transform={`scale(${interpolate(f, [0, N - 1], [1, 2.2])})`} />;
};
const PanEasyEase = () => { // pan ngang Easy Ease của After Effects = bezier(1/3,0,2/3,1)
	const f = useCurrentFrame();
	const x = interpolate(f, [0, N - 1], [-300, 300], {easing: Easing.bezier(1 / 3, 0, 2 / 3, 1)});
	return <Shot src="graph-thu/nen2.png" transform={`translateX(${x}px)`} />;
};

const Thu = () => (
	<AbsoluteFill>
		<Sequence durationInFrames={N}><DayTha /></Sequence>
		<Sequence from={N} durationInFrames={N}><ZoomTuyenTinh /></Sequence>
		<Sequence from={2 * N} durationInFrames={N}><PanEasyEase /></Sequence>
	</AbsoluteFill>
);

registerRoot(() => <Composition id="GraphThu" component={Thu} durationInFrames={3 * N} fps={30} width={540} height={960} />);
