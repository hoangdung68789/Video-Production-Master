// Kiểm tra mọi thư viện đã cài nạp được (import thật, không chỉ xem thư mục).
import {createRequire} from 'node:module';
const require = createRequire(import.meta.url);
const libs = ['svgo', 'satori', 'gsap', 'animejs', 'motion', '@rive-app/canvas', 'lottie-web', 'remotion', '@remotion/renderer',
	'@motion-canvas/core', '@motion-canvas/2d', 'three', '@react-three/fiber', '@react-three/drei', '@react-three/rapier',
	'postprocessing', 'howler', 'mediabunny'];
let fail = 0;
for (const name of libs) {
	let ver = '?';
	try { ver = require(`${name}/package.json`).version; } catch {}
	try { await import(name); console.log(`OK   ${name}@${ver}`); }
	catch (e) {
		// Thư viện chỉ chạy trong trình duyệt (cần window/document) vẫn tính là đã cài nếu có package.json.
		const browserOnly = /window|document|self|navigator|HTMLElement|ResizeObserver/.test(String(e));
		console.log(`${browserOnly ? 'OK*' : 'FAIL'} ${name}@${ver}  ${browserOnly ? '(chỉ chạy trong trình duyệt)' : e.message.split('\n')[0]}`);
		if (!browserOnly) fail++;
	}
}
process.exit(fail);
