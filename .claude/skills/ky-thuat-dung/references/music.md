# Nhạc: chọn, cắt, nối, đặt theo cấu trúc video (R16 chọn nhạc, R17 biên tập nhạc, R18 nhạc theo hình; phối R08, R21, R22)

> Bản 04/12/2026 (TC-20261203-06). Số đo từ `do_mau_am.json` của 12 mẫu; lệnh mục 4 đã chạy thật 04/12 trên `838…/audio.wav`.
> Mix, ducking, LUFS cuối: audio.md (R21, R22). File này lo **phần nhạc trước khi mix**.

## 0. Hiểu nhầm hay gặp
- Không có luật "mọi cú cắt phải trúng beat". Đo 12 mẫu: chỉ 6/12 cắt trúng beat nhiều hơn mức ngẫu nhiên; duy nhất 991 (video AI, nhạc là chính) trúng rõ (50,6 % so với ngẫu nhiên 12,6 %). Video có lời dẫn thì cắt theo **lời** trước, beat sau (layer-sync.md).
- `librosa` có thể bỏ sót beat ở đoạn intro mềm. Ví dụ 838: gần mốc 10 s không có beat nào, beat gần nhất là 12,35 s. Phải xem danh sách beat trước khi chọn điểm kết.
- `loudnorm` **một lượt** không trúng đích: đặt −18 mà ra −20,0 LUFS. **Hai lượt** ra đúng −18,0 LUFS, đỉnh −1,7 dBFS (đo 04/12).

## 1. Thành phần của lớp nhạc
| # | Thành phần | Quyết định | Căn cứ |
|---|---|---|---|
| 1 | Cảm xúc + thể loại | khớp cảm xúc chính trong ý đồ chung (K06, K17 sang trọng) | y_do.md, mẫu Dũng chọn |
| 2 | Tempo | BPM hợp nhịp cắt mong muốn (shot 0,5–1 s ↔ 120–140 BPM; shot 2–4 s ↔ 70–100) | bảng mục 2 |
| 3 | Cấu trúc | intro / build / drop / outro → map vào hook, thân, kết | nghe + `onset_strength` |
| 4 | Điểm vào, ra | vào ở khung 0 hoặc beat đầu; kết trên beat + fade 0,3–0,8 s | beat list |
| 5 | Nối / rút ngắn | cắt ở downbeat, `acrossfade` 0,2–0,5 s | mục 4 |
| 6 | Chỗ né lời | dải tần lời, chừa khoảng cho ducking (K25) | audio.md |
| 7 | Nguồn + quyền | file Dũng đưa (không hỏi lại quyền, #61) hoặc thư viện đã ghi | `studio/assets/README.md` |

## 2. Số đo 12 mẫu
| Pin | BPM | LUFS I | LRA | Cắt trúng beat / ngẫu nhiên | Shot trung vị (s) |
|---|---|---|---|---|---|
| 1147 tour | 71,8 | −14,5 | 7,7 | 0,149 / 0,215 | 0,79 |
| 1023 nói | 95,7 | −16,9 | 5,5 | 0,185 / 0,159 | 4,88 |
| 1123 nói | 95,7 | −18,0 | 3,0 | 0,197 / 0,156 | 1,43 |
| 328 explainer | 99,4 | −17,0 | 3,1 | 0,151 / 0,150 | 4,03 |
| 838 cinematic | 112,3 | −13,1 | 3,6 | 0,220 / 0,167 | 1,57 |
| 692 nói | 117,5 | −14,3 | 1,8 | 0,099 / 0,132 | 1,68 |
| 991 drone AI | 117,5 | −9,8 | 2,7 | 0,506 / 0,126 | 36,45 |
| 442 nói | 123,0 | −14,1 | 5,4 | 0,069 / 0,122 | 2,75 |
| 1100 nói | 129,2 | −14,6 | 3,3 | 0,150 / 0,127 | 1,89 |
| 774 tour+nói | 129,2 | −14,3 | 6,7 | 0,161 / 0,125 | 1,02 |
| 127 sản phẩm | 136,0 | −14,9 | 3,8 | 0,101 / 0,129 | 1,17 |
| 1086 collage | 143,6 | −14,2 | 1,9 | 0,103 / 0,105 | 0,64 |

LUFS ở đây là của bản Pinterest đã nén lại, không phải chuẩn giao. Chuẩn giao của studio là K35.

## 3. Cách làm
1. **Đọc ý đồ chung + storyboard**: cảm xúc, độ dài, chỗ có lời.
2. **Đo nhạc ứng viên**: BPM, danh sách beat, độ to (lệnh mục 4). Ghi vào `nhac.json` của job.
3. **Map cấu trúc**: drop/đỉnh năng lượng ↔ khoảnh khắc mạnh nhất (K05: chỉ nhấn ở khoảnh khắc nổi bật); riser chỉ ở 3 s đầu (K23).
4. **Rút ngắn / kéo dài**: cắt ở downbeat, nối `acrossfade`; kết trên beat + fade.
5. **Chuẩn hoá** −18 LUFS bằng loudnorm hai lượt trước khi đưa sang R21 mix.
6. **Kiểm** (mục 6), rồi giao R21 kèm `nhac.json`.

## 4. Lệnh đã chạy (04/12)
```python
y,sr=librosa.load(wav,sr=None,mono=True)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units='time')   # 838: 112,3 BPM
end=beats[np.argmin(abs(beats-muc_tieu))]                      # điểm kết trên beat
```
```
# lượt 1: đo
ffmpeg -i in.wav -t <end> -af loudnorm=I=-18:TP=-1.5:LRA=11:print_format=json -f null -
# lượt 2: áp số đo + fade kết
ffmpeg -i in.wav -t <end> -af "loudnorm=I=-18:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true,afade=t=out:st=<end-0.5>:d=0.5" -ar 48000 nhac.wav
# nối 2 đoạn tại downbeat
ffmpeg -i a.wav -i b.wav -filter_complex acrossfade=d=0.3:c1=tri:c2=tri out.wav
# kiểm
ffmpeg -i nhac.wav -af ebur128=peak=true -f null -
```
Tách nhạc khỏi lời (stem): model HTDemucs có trong cache HuggingFace nhưng **gói `demucs` chưa cài** → muốn dùng phải xin Dũng cài.

## 5. Lúc nào dùng gì
| Tình huống | Làm |
|---|---|
| Video nói, nhịp chậm | nhạc nền 70–100 BPM, thấp dưới lời; cắt theo câu, không ép beat |
| Tour nhanh / reveal | 110–140 BPM; cú cắt chính và đỉnh graph ở beat (layer-sync.md) |
| Nhạc dài hơn video | bỏ đoạn giữa ở downbeat, giữ intro và outro thật |
| Nhạc ngắn hơn | lặp 1 đoạn 4/8 beat, nối acrossfade |
| Nhạc có lời hát trùng lời dẫn | đổi nhạc hoặc xin tách stem; không để 2 giọng chồng nhau |

## 6. Kiểm trước khi giao R21
- Kết trên beat, không cụt; điểm nối không lộ (nghe + nhìn sóng).
- −18,0 ± 0,5 LUFS, đỉnh ≤ −1,5 dBFS (đo bằng ebur128).
- Đỉnh năng lượng nằm đúng khoảnh khắc mạnh của storyboard; không có riser giữa video (K23).
