import React from 'react';
import {AbsoluteFill, Composition, interpolate, registerRoot, spring, useCurrentFrame, useVideoConfig} from 'remotion';

const XinChao = () => {
	const frame = useCurrentFrame();
	const {fps} = useVideoConfig();
	const scale = spring({frame, fps, config: {damping: 12}});
	const opacity = interpolate(frame, [0, 15, 130, 150], [0, 1, 1, 0], {extrapolateRight: 'clamp'});
	return (
		<AbsoluteFill style={{background: 'linear-gradient(160deg,#0b1d3a,#1e4d8c)', justifyContent: 'center', alignItems: 'center'}}>
			<div style={{fontFamily: 'Segoe UI, Arial, sans-serif', fontWeight: 800, fontSize: 180, color: '#fff', opacity, transform: `scale(${scale})`}}>
				Xin chào
			</div>
		</AbsoluteFill>
	);
};

registerRoot(() => (
	<Composition id="XinChao" component={XinChao} durationInFrames={150} fps={30} width={1080} height={1920} />
));
