# Phiếu phân tích video mẫu — "IN ONE of the most SOUGHT AFTER" (Olaxdigitals)

<!-- TC-20261203-05. Phiếu theo studio/knowledge/mau/PHAN_TICH_MAU.md. Bản sao chỉ để phân tích, không dùng làm asset.
Số đo do script tạo; khung trích nằm ở khung/. Ghi chép cũ 29/11 (xem từng mốc ~1 s) nói "mỗi shot 1,5–3 s":
số đo ở đây sửa lại thành trung vị 0,79 s. -->

**Video:** `studio/knowledge/mau-da-phan-tich/1147010598889097231/video.mp4` (trùng hệt pin 534521049549183087)
**Nguồn:** https://www.pinterest.com/pin/1147010598889097231/ (Dũng chọn 29/11 "dùng kiểu này đi") · **sha256:** 42c26a30f174
**Thời lượng / khổ / fps:** 49,56 s · 720×1280 (9:16) · 24
**Graph đo:** `graph/shots.json`, `graph/graph.csv`, `graph/graph.png`
**Khung trích:** `khung/`

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–5 s | Hook: người dẫn đi về phía máy trên lối xe, nhà giữa khung, trời ~40 % trên; câu hook hiện từng từ "TODAY WE'RE IN ONE of the most SOUGHT AFTER…" | khung/00.00s.png, khung/chu.png | R06 | FFmpeg cắt + Remotion chữ |
| 5–14 s | Teaser B-roll cắt nhanh, rồi câu giữ chân "STILL DON'T HAVE YOUR ATTENTION?" ở 13,2 s | khung/13.20s.png, graph/shots.json | R06 | FFmpeg |
| 15–18 s; 45–49 s | Người dẫn ở bếp ("THIS IS A HIGHLAND HOME", "AND THE BEST PART IS"); kết ở sân sau với lời mời liên hệ + logo | khung/15.50s.png, khung/17.20s.png, khung/47.50s.png | R06 | FFmpeg |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–49,5 s | 52 điểm cắt; shot trung vị 0,79 s (TB 0,94, dài nhất 5,17 s là cảnh hook) | graph/shots.json | R08 | FFmpeg |
| 21–45 s | Cắt đều ~0,83 s = 1 beat của nhạc ~72 BPM: 26,00 · 26,83 · 27,67 · 28,50 · 29,42; mỗi cú cắt rơi ~0,1 s trước beat librosa (onset ~3,5/s quá dày, đối chứng ngẫu nhiên cho cùng 0,102 s nên cặp onset dưới đây không phải bằng chứng) (21,83/21,87; 28,50/28,61; 30,29/30,30; 31,88/31,97; 33,58/33,67). Soát mắt 6 cặp khung: đều là cắt thật | khung/cap_cat.png, audio.wav (librosa beat/onset) | R08 | librosa lấy beat → danh sách cắt → FFmpeg |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 24,29–24,5 s | Vào shot bằng zoom cận + xoay + nhòe, rồi giảm tốc rất nhanh: nhãn giam_toc, đỉnh 83,5 %w/s ngay khung đầu, zoom TB −69,8 %/s; ~5 khung là đứng | graph/shots.json, khung/chuyen_24s.png | R09 | keyframe scale/rotate ease-out mạnh (Bezier ~0,1/0,9) trong Remotion; studio-graph-editor |
| 37,5–37,8 s | Whip pan nhòe ngang qua mép tường, sau đó giam_toc (đỉnh 96,3 %w/s @ 37,83 s) | graph/shots.json, khung/chuyen_37s.png | R09 | translateX + directional blur, ease-out |
| 21–45 s | Giữa các transition, shot là push-in/pull-out đều chậm (zoom 13–24 %/s, nhãn deu), tức camera gimbal/AI-smooth chạy tuyến tính; năng lượng dồn vào ~0,2 s đầu mỗi shot | graph/graph.png | R09 | Remotion interpolate tuyến tính cho thân shot |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 47,5 s | Logo serif "CK" trắng đặt trong khoảng trời phía trên | khung/47.50s.png | R09 | Remotion + SVG logo |
| 15–18 s | Ghi chép 29/11 thấy icon giường nét trắng cạnh "4 BED"; khung trích lần này (15,5; 17,2 s) không bắt được icon → cần trích dày hơn quanh 15–16 s | khung/15.50s.png | R09 | Lucide icon + Remotion |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 1,25–2,0 s | Chữ "SOUGHT AFTER" như kính/nước: méo khúc xạ + mờ, sắc dần trong ~0,25 s mỗi từ | khung/chu_hien_1.25-2.0s.png | R11 | displacement map + blur animate trong Remotion (SVG feDisplacementMap) |
| 1,0–2,0 s; 17,2 s | Che chiều sâu: chân chữ khuất sau mái nhà, sau đèn thả trần (mask theo vật thật) | khung/chu_hien_1.25-2.0s.png, khung/17.20s.png | R12 | mask tách nền (rotoscope/segmentation) + chữ đặt giữa 2 lớp |
| 24,29 s; 37,6 s | Motion blur mạnh trong transition | khung/chuyen_24s.png, khung/chuyen_37s.png | R10 | directional/zoom blur theo tốc độ keyframe |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 24,29 s | Zoom-in xoay có nhòe, ~5 khung (0,2 s) | khung/chuyen_24s.png, graph/shots.json | R07 | Remotion |
| 37,5 s | Whip pan qua mép tường (có động cơ, khớp K32), ~0,2 s | khung/chuyen_37s.png | R07 | Remotion |
| 21–45 s | Phần lớn là cắt thẳng trên beat; mẫu dùng ≥2 kiểu transition (zoom xoay, whip) | graph/shots.json, khung/cap_cat.png | R07 | FFmpeg |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–2 s | Hook hiện từng từ theo lời: "TODAY" → "TODAY WE'RE" → "IN ONE" (+ "of the most" nhỏ) → "SOUGHT AFTER"; đổi màn mỗi ~0,5 s; dải 30–45 % chiều cao | khung/chu.png | R13 | whisperX mốc từ + Remotion |
| 45,5–47,5 s | Kết: phụ đề chữ thường 2 dòng, dải ~63–67 % chiều cao, không hộp nền | khung/chu.png | R13 | Remotion |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 1,0–2,0 s | Sans đậm chữ HOA trắng cỡ to (~1/3 bề rộng khung mỗi từ) + từ nối chữ thường nhỏ; có từ mờ ~80 %; mỗi chữ cái vào lệch nhau, mờ → sắc ~0,25 s | khung/chu_hien_1.25-2.0s.png | R14 | Remotion + GSAP stagger, opacity/blur |
| 13,2–17,2 s | Chữ nhỏ ở giữa khung, 2 độ đậm xếp tầng ("THIS IS A" nhỏ / "HIGHLAND HOME" đậm) | khung/15.50s.png, khung/17.20s.png | R14 | Remotion |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–49 s (25 khung, mỗi 2 s) | Trung tính, bão hoà thấp (TB 51/255), sáng TB 136/255. k-means: xám #9F9E9E 30 %, gỗ #6E6456 22 %, tối #2C2D2C 20 %, xám sáng #C3C3C3 18 %, trời #42708F 10 %. Không thấy LUT cam-xanh | do_mau_am.txt, khung/chu.png | R15 | FFmpeg eq/curves nhẹ |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| 0–49,5 s | Nhạc ~72 BPM (librosa, có thể là 144 nửa nhịp); tích hợp −14,5 LUFS, LRA 7,7 LU (ebur128); có lời người dẫn | do_mau_am.txt, audio.wav | R21 | FFmpeg loudnorm |
| 6,12 s; 30,12 s | Năng lượng >4 kHz vọt 14,1× và 8,6× trung vị ngay tại cú cắt → nghi SFX whoosh/swish; transition 24,29 s và 37,62 s chỉ 2,8–3,0× (chưa nghe tai, chưa xác nhận) | do_mau_am.txt | R19 | kho SFX `studio/assets/` |

## Ngăn xếp lớp
<!-- TC-20261203-06: viết lại kiểu "cách làm". Đếm tại các mốc phức tạp nhất: 1,25–2,0 s (chữ hook), 24,29 s và 37,5 s (transition), 47,5 s (kết). -->
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| 9 | Logo "CK" serif trắng | 47,5 s | ký tên thương hiệu ở cuối, không chen vào tour | đặt trong khoảng trời phía trên, không hộp nền (khung/47.50s.png) | lớp 1 phải có trời trống | R01 |
| 8 | Vật che trước chữ (mái nhà, đèn thả trần) | 1,0–2,0 s; 17,2 s | đặt chữ vào chiều sâu cảnh, chữ thành một phần ngôi nhà | mask theo vật thật, chữ kẹp giữa footage và mask (khung/chu_hien_1.25-2.0s.png) | lớp 7, lớp 1 | R12 |
| 7 | Chữ tiêu đề / hook | 0–2 s; 13,2 s; 15–17,2 s | hook giữ 2 s đầu; câu giữ chân giữa bài; nhãn khu vực | sans đậm HOA ~1/3 bề rộng mỗi từ chính + từ nối chữ thường nhỏ; đổi màn ~0,5 s theo từng từ; dải 30–45 % chiều cao (khung/chu.png) | mốc từ của lời (A1) | R14 |
| 6 | Phụ đề kết | 45,5–47,5 s | đọc lời mời liên hệ | chữ thường 2 dòng, dải ~63–67 %, không hộp nền | A1 | R13 |
| 5 | Icon giường cạnh "4 BED" | ~15–16 s | minh hoạ con số phòng | nét trắng mảnh (ghi chép 29/11; khung trích lần này chưa bắt được → cần trích dày) | lớp 7 | R09 |
| 4 | Hiệu ứng kính/nước trên chữ | 1,25–2,0 s | chữ "hiện ra từ không khí", sang hơn hiện thẳng | méo khúc xạ + mờ, sắc dần ~0,25 s mỗi từ (khung/chu_hien_1.25-2.0s.png) | lớp 7 | R11 |
| 3 | Nhòe chuyển động trong transition | 24,29 s; 37,5 s | che khoảng trống khung khi lao nhanh, cảm giác lực | zoom-xoay nhòe hướng tâm; whip nhòe ngang; ~5 khung (khung/chuyen_24s.png, chuyen_37s.png) | lớp 2 (tốc độ) | R10 |
| 2 | Graph khung (camera ảo) | cả bài | mỗi beat có một cú đẩy, thân shot thở | 0,2 s đầu shot giảm tốc mạnh (giam_toc, đỉnh 83,5 %w/s khung đầu), thân shot zoom đều 13–24 %/s (deu) (graph/shots.json) | A2 (beat) | R09 |
| 1 | Footage (người dẫn + B-roll nội/ngoại thất) | cả bài | nội dung | shot trung vị 0,79 s; màu trung tính bão hoà TB 51/255, sáng TB 136/255 (do_mau_am.txt) | A2, A1 | R07 |
| A1 | Lời người dẫn | 0–18 s; 45–49 s | dẫn chuyện, hook, lời mời | nằm trên nhạc, mix tổng −14,5 LUFS (do_mau_am.txt) | — | R20 |
| A2 | Nhạc nền | cả bài | lưới thời gian cho cắt | ~72 BPM (librosa; có thể 144), LRA 7,7 LU | — | R16 |
| A3 | SFX whoosh (nghi, chưa nghe) | 6,12 s; 30,12 s | nhấn cú cắt | cao tần >4 kHz vọt 14,1× và 8,6× trung vị đúng cú cắt (do_mau_am.txt) | lớp 1 (cắt) | R19 |

**Tổng số lớp:** 9 lớp hình + 3 lớp âm thanh = 12 (lớp 5 và A3 chưa xác nhận bằng khung/tai).

## Cốt lõi
1. **Cắt theo lưới beat, sớm 0,1 s:** đoạn tour 21–45 s cắt mỗi 0,83 s = 1 beat ~72 BPM, cú cắt rơi ~0,1 s trước beat librosa (cắt→beat 0,149 s vs mốc ngẫu nhiên 0,215 s; onset quá dày nên không dùng làm căn cứ) (shots.json + audio.wav). Đây là thứ tạo cảm giác "nhanh mà không loạn".
2. **Năng lượng dồn vào 0,2 s đầu mỗi shot rồi thả:** mỗi shot mở bằng chuyển động giảm tốc mạnh, thân shot trôi đều chậm (shots.json 21–45 s) → mỗi beat là một cú đẩy thị giác, mắt vẫn kịp đọc cảnh.
3. **Transition hiếm và ngắn, đặt ở chỗ đổi khu vực:** 52 cú cắt nhưng chỉ 2 transition hiệu ứng (24,29 s; 37,5 s), mỗi cái ~5 khung, nhòe theo tốc độ.
4. **Chữ chỉ ở 3 chỗ (hook, giữa bài, kết) và nằm trong chiều sâu cảnh:** từng từ theo lời, từ chính to/từ nối nhỏ, kính-mờ 0,25 s, chân chữ khuất sau mái (0–2 s); đoạn tour không có chữ.
5. **Màu trung tính bão hoà thấp, để kiến trúc nói:** bão hoà TB 51/255, không LUT cam-xanh (do_mau_am.txt).

## Công thức dựng lại
<!-- File kỹ thuật: .claude/skills/ky-thuat-dung/references/. Áp lên footage của job; thông số là của mẫu này, Dũng chọn mẫu cho job (policy OWNER-REUSE-20261203). -->
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| 1 | Chọn nhạc, lấy beat + onset mạnh | tempo kiểm lại nửa/gấp đôi; onset ≥ phân vị 85 | cutting-rhythm.md 3.1 | tempo ~72 hoặc 144 BPM như mẫu, hoặc tempo nhạc Dũng chọn |
| 2 | Chép lời người dẫn lấy mốc từ | faster_whisper word_timestamps | text-captions.md 3.1 | mốc từ chính lệch ≤ 0,1 s khi soát dạng sóng |
| 3 | Khung xương: hook người dẫn 0–5 s → teaser B-roll → câu giữ chân → tour → kết lời mời + logo | hook 1 shot dài ~5 s | layer-sync.md §3 (bảng đồng bộ) | thứ tự đoạn khớp L01 |
| 4 | Lập danh sách cắt đoạn tour | 1 beat/shot, cắt sớm 0,1 s; đoạn có lời cắt ở khoảng nghỉ | cutting-rhythm.md 3.2–3.4 | shot trung vị ≈ 0,8 s; lệch cắt–beat trung vị ≈ −0,1 s (do_graph_chuyen_dong.py) |
| 5 | Graph mỗi shot tour | 0,2 s đầu `day_tha` (zoom 1,08→1 hoặc pan ngắn), thân shot zoom log tuyến tính 13–24 %/s | graph-easing.md 3.1, remotion-graph-demo.jsx | nhãn `giam_toc`, đỉnh ở khung đầu; thân shot `deu` |
| 6 | 2 transition ở chỗ đổi khu vực | zoom-xoay 8–15° hoặc whip có động cơ, ~5 khung, nhòe theo tốc độ; hỏi Dũng về K04 nếu dùng 2 kiểu | transitions.md 3.1, effects-vfx.md | khung giữa nhoè, shot sau `giam_toc` đỉnh khung đầu |
| 7 | Chữ hook từng từ trong chiều sâu | từ chính sans đậm HOA ~1/3 bề rộng, từ nối 35–45 %; ký tự mờ→sắc 0,25 s; mask mái/đèn | text-captions.md 3.3–3.5, animation.md 3.1 | chữ không sớm hơn lời (K10); khung 1,25–2,0 s cạnh khung mẫu |
| 8 | Màu về trung tính | bão hoà TB ~51, sáng TB ~136 (±10 %) | color.md 3.1–3.2 | chạy do_mau trên bản dựng |
| 9 | SFX + mix | whoosh đỉnh trùng khung giữa transition; nhạc ducking dưới lời; tổng −14,5 LUFS (theo mẫu) hoặc −18 (K35), Dũng chọn | audio.md 3.3–3.5 | ebur128; đỉnh cao tần ±1 khung với mốc cắt |
| 10 | Kết: phụ đề 2 dòng + logo trong khoảng trời | dải 63–67 %, không hộp nền | text-captions.md 3.6 | khung 47,5 s cạnh khung mẫu; kiem_vai_tro.py PASS |

## Phối hợp giữa các lớp
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| 21–45 s | L02 + L03 + L10 | Cắt trên beat ~0,83 s; mỗi shot mở bằng ~0,2 s chuyển động mạnh rồi chạy đều, nên mỗi beat có một "cú đẩy" thị giác | graph/graph.png, khung/cap_cat.png |
| 0–2 s | L07 + L08 + L05 | Chữ hiện theo từng từ của lời, mỗi từ có hiệu ứng kính/mờ, chân chữ khuất sau mái: chữ thành một lớp của cảnh | khung/chu_hien_1.25-2.0s.png |

## Bài học rút ra
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| Tour B-roll có thể cắt đều theo beat nhạc (mẫu ~0,83 s/1 beat ở 72 BPM), cú cắt đặt ~0,1 s trước đỉnh beat; đo beat bằng librosa trước khi lập danh sách cắt | R08 | MỚI (đề xuất) | 21–45 s |
| Easing kiểu "đẩy rồi thả": mỗi shot vào bằng ~0,2 s chuyển động mạnh (ease-out gắt), thân shot chạy đều; đặt đỉnh tốc độ ở khung đầu, trùng cú cắt | R09 | MỚI (đề xuất) | 24,29 s; 37,79 s |
| Mẫu dùng ≥2 kiểu transition (zoom xoay, whip), khác K04 (tối đa 1 kiểu). Không đổi K04; Dũng quyết có nới cho job theo mẫu này không | R07 | K04, K32 | 24,29 s; 37,5 s |
| Chữ hook xếp tầng HOA to + nối thường nhỏ, đổi màn ~0,5 s theo lời | R14 | K13, K10 | 0–2 s |
| Chữ đặt sau vật thật (mái, đèn) tạo chiều sâu | R12 | MỚI (ghi chép 29/11 đã thấy, chưa thành dòng K) | 1,5 s; 17,2 s |
| Màu trung tính bão hoà thấp, gỗ ấm diện vừa, không LUT cam-xanh | R15 | K17 | 0–49 s |
