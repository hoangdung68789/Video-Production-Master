# Phiếu phân tích video mẫu — <tên mẫu>

<!-- Mẫu TC-20261203-03. Chép vào thư mục job hoặc studio/knowledge/mau-da-phan-tich/<tên>/, điền đủ 10 lớp.
Máy kiểm: python studio/scripts/kiem_phan_tich_mau.py <phiếu.md>  (FAIL khi thiếu lớp, thiếu timecode/bằng chứng/vai, còn ô <...>).
Lớp nào video không dùng: xoá bảng, ghi 1 dòng "Không dùng: <lý do + bằng chứng>". Không dùng cũng là quyết định nghệ thuật (mục 6.1).
Bằng chứng = file thật: khung trích (đường dẫn .png + giây), graph.csv/shots.json, số đo. Không ghi cảm nhận không có khung. -->

**Video:** <đường dẫn file>
**Nguồn:** <link hoặc "Dũng gửi"> · **sha256:** <12 ký tự đầu>
**Thời lượng / khổ / fps:** <ví dụ 32,4 s · 1080×1920 · 30>
**Graph đo:** <thư mục chứa shots.json, graph.csv, graph.png — chạy `studio/scripts/do_graph_chuyen_dong.py`>
**Khung trích:** <thư mục ảnh khung, tên file theo giây>

## L01 Bố cục, khung xương câu chuyện
| Timecode | Quan sát (đã dùng gì, thông số) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <0–3 s> | <hook gì, mở bằng cảnh nào, thứ tự các phần> | <khung/0.5s.png> | R06 | <FFmpeg / Remotion…> |

## L02 Nhịp cắt
| Timecode | Quan sát (độ dài shot, cắt theo beat/lời, J/L-cut) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <shot dài TB x s, ngắn nhất, cắt trúng beat nào> | <shots.json> | R08 | <…> |

## L03 Graph chuyển động khung (speed curve, easing, speed ramp, zoom)
| Timecode | Quan sát (nhãn đường cong, tốc độ TB/đỉnh, đỉnh ở đâu so với beat/chữ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <cham_nhanh_cham, đỉnh 120 %w/s tại 4,2 s trùng chữ hiện> | <shots.json + graph.png> | R09 | <keyframe Bezier trong Remotion/GSAP; studio-graph-editor> |

## L04 Motion graphics, icon, đồ hoạ
| Timecode | Quan sát (vật gì, vào/ra kiểu gì, easing, thời lượng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R09 | <…> |

## L05 Effects, VFX
| Timecode | Quan sát (blur, glow, light leak, grain, che mờ, mask…) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R10 | <…> |

## L06 Transition
| Timecode | Quan sát (loại, số khung, có motion blur/âm kèm) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R07 | <…> |

## L07 Caption, phụ đề
| Timecode | Quan sát (vị trí % khung, số chữ/dòng, cách hiện theo lời, highlight từ) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R13 | <…> |

## L08 Typography, chữ động
| Timecode | Quan sát (font/kiểu, cỡ % khung, màu, tracking, animation chữ và easing) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R14 | <…> |

## L09 Màu
| Timecode | Quan sát (tông, độ tương phản, màu chủ đạo đo k-means, LUT nghi dùng) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R15 | <…> |

## L10 Âm thanh (nhạc, SFX, lời, mix)
| Timecode | Quan sát (nhạc gì/BPM, SFX gắn với hình nào, lời, độ to LUFS) | Bằng chứng | Vai | Dựng lại bằng |
|---|---|---|---|---|
| <…> | <…> | <…> | R19 | <…> |

## Ngăn xếp lớp
<!-- TC-20261203-06. Liệt kê MỌI lớp thật có trong video, thứ tự trên → dưới (z lớn = trên cùng), kể cả lớp âm thanh (A1, A2…).
Mỗi lớp: nó là gì, có mặt lúc nào, để làm gì (mục đích với người xem), làm bằng kỹ thuật gì với thông số đo được, phụ thuộc lớp nào.
Cách đếm: trích khung tại mốc phức tạp nhất, tách từng thứ nhìn/nghe thấy. Kỹ thuật theo vai: .claude/skills/ky-thuat-dung/SKILL.md. -->
| z | Lớp | Thời gian | Mục đích (vì sao có lớp này) | Kỹ thuật + thông số | Phụ thuộc | Vai |
|---|---|---|---|---|---|---|
| <9> | <chữ hook> | <0–2 s> | <giữ người xem 2 s đầu> | <sans đậm HOA ~1/3 bề rộng, từng ký tự mờ→sắc 0,25 s> | <mốc từ của lời> | R14 |

**Tổng số lớp:** <số lớp hình + số lớp âm thanh>

## Cốt lõi
<!-- 3–5 điều làm nên phong cách của mẫu: bỏ đi thì video không còn giống mẫu. Mỗi điều kèm số đo/timecode.
Viết dạng "làm X để đạt Y", không phải "video có X". -->
1. <Cắt mỗi 1 beat (0,83 s), cắt sớm 0,1 s → mỗi beat là một cú đẩy thị giác (shots.json, 21–45 s)>
2. <…>
3. <…>

## Công thức dựng lại
<!-- Các bước theo thứ tự làm thật, đủ để người khác dựng ra video cùng kỹ thuật trên footage khác.
Mỗi bước: làm gì, thông số, lệnh hoặc file kỹ thuật, và đo gì để biết đã giống mẫu. -->
| Bước | Làm gì | Thông số | Lệnh / file kỹ thuật | Đo kiểm (so với mẫu) |
|---|---|---|---|---|
| <1> | <lấy beat, lập danh sách cắt> | <1 beat/shot, sớm 0,1 s> | <cutting-rhythm.md 3.1–3.2> | <shot trung vị ≈ 0,8 s> |

## Phối hợp giữa các lớp
<!-- Chỗ các lớp cùng nhấn một khoảnh khắc: ví dụ đỉnh graph + chữ hiện + SFX whoosh cùng 4,2 s. Ít nhất 1 dòng. -->
| Timecode | Các lớp cùng nhấn | Quan sát | Bằng chứng |
|---|---|---|---|
| <…> | <L03 + L08 + L10> | <…> | <…> |

## Bài học rút ra
<!-- Mỗi bài học gắn vai R. Khớp dòng K có sẵn → ghi mã K. Bài mới → ghi MỚI, đề xuất dòng K theo vòng học
(shared-skills/hoang-dung-bds-video-doc/references/vong-hoc-va-nguon-tin-cay.md); ghi vào HO_SO khi Dũng duyệt.
Dòng K có cột Vai → hook `hook_luat.py agent` tự chèn bài học cho đúng vai khi giao việc. -->
| Bài học | Vai | K liên quan / MỚI | Căn cứ (timecode) |
|---|---|---|---|
| <…> | R09 | <K12 hoặc MỚI> | <4,2 s> |
