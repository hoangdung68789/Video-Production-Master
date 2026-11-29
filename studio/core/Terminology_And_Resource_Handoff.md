> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: CORE/Terminology_And_Resource_Handoff.md -->
# L05. Terminology registry — chuẩn hóa từ chuyên ngành, không tự bịa
Mỗi role tự tạo glossary project-local từ seed R01–R28 và T/E/M/C cần dùng. Record: `term_id, canonical_en, vietnamese_explanation, role_ids, definition, context, source_url_or_doc, source_version, checked_date, status, aliases, confusing_terms, example, limitations`. Status `VERIFIED` khi đối chiếu tài liệu đáng tin đã truy cập; `UNVERIFIED` khi chỉ là gợi ý; `INTERNAL_LABEL` cho tên module/method tự đặt, không gọi là thuật ngữ chuẩn ngành. Không dựng từ nghe có vẻ chuyên nghiệp, không dùng từ sai ngữ cảnh, không tự bịa thông số hoặc tên tính năng UI. Khi thuật ngữ có nhiều nghĩa, nói rõ ngữ cảnh phần mềm/ngành. Khi không chắc, tra nguồn trước hoặc diễn đạt hiện tượng bằng tiếng Việt và ghi chưa xác định tên kỹ thuật. Không tự áp định nghĩa từ TikTok/Pinterest cho API, thuật toán hoặc đo lường. Không dùng bản dịch máy khó hiểu; lần đầu: tên tiếng Anh chuẩn + diễn giải Việt ngắn, sau dùng nhất quán.

| Cặp dễ nhầm | Phân biệt bắt buộc (seed, đối chiếu nguồn tại runtime) |
|---|---|
| Typeface / Font / Font family | Thiết kế bộ chữ / thể hiện cụ thể hoặc tài nguyên font tùy ngữ cảnh / nhóm kiểu chữ liên quan |
| Kerning / Tracking / Leading | Điều chỉnh khoảng cách cặp ký tự / khoảng cách tổng thể trong đoạn chữ / khoảng cách dòng |
| Alignment / Optical alignment / Justification | Canh theo trục / canh theo cảm nhận thị giác / căn đều dòng theo chiều rộng |
| Legibility / Readability | Khả năng nhận diện ký tự / mức dễ đọc và hiểu đoạn chữ trong ngữ cảnh |
| Glyph / Grapheme cluster | Hình dạng glyph do font/shaping tạo / cụm Unicode được xử lý như đơn vị ký tự người dùng cảm nhận, không nhất thiết một glyph |
| Typography / Lettering / Kinetic typography | Tổ chức hệ chữ / tạo hình chữ riêng / typography có chuyển động |
| Caption / Subtitle / Lower third | Phụ đề/caption tùy ngữ cảnh, caption tiếp cận có thể gồm âm thanh phi lời / bản lời nói thường có thể dịch / đồ họa thông tin thường ở phần dưới khung |
| Value graph / Speed graph / Time remapping | Giá trị theo thời gian / tốc độ biến đổi theo thời gian / ánh xạ thời gian timeline sang thời gian nguồn |
| Easing / Motion blur / Optical flow | Biến thiên tốc độ nội suy / nhòe do chuyển động / ước lượng trường chuyển động (có thể dùng để nội suy frame) |
| Match cut / Cut on action / J-cut / L-cut | Nối theo tương đồng / cắt trong hành động / âm thanh cảnh sau vào trước hình / âm thanh cảnh trước kéo sang hình sau |
| Color correction / Color grading | Sửa sai lệch và cân bằng / tạo look có chủ đích, có thể giao thoa theo workflow |
| Beat / Downbeat / Onset / Transient | Nhịp / nhịp đầu ô nhịp / thời điểm bắt đầu sự kiện âm / biến đổi tín hiệu ngắn |
| LUFS / dBFS / dBTP | Độ lớn cảm nhận theo chuẩn đo / mức tương đối full scale số / true peak ước lượng theo chuẩn |
| Render / Encode / QC | Tạo hình/âm từ timeline / mã hóa thành định dạng / kiểm tra chất lượng, không đồng nghĩa render thành công |

# L06. Resource contract và cross-role choreography — giao việc phải sử dụng được
Mỗi resource có `resource_id, kind, origin, rights_scope, content_hash_or_url, access_coverage, observed_properties, known_limits, owner_role, allowed_consumers, use_intent, source_time_range, timeline_range, version, derivation, proof_ref`. Source gốc read-only. R25 phân loại reference/lesson; R04 phân loại media; R03 kiểm capability; R17 audio rights; R14 font; R28 compile DAG; R26 kiểm receipt. Chỉ creator của task được ghi attempt path; R23 là writer duy nhất của canonical timeline. Không chuyển nhầm reference-only thành asset production. Cập nhật resource làm stale consumer tùy dependency; không sửa đầu ra của role khác.

| Cặp phối hợp | Resource chung + cách quyết định + proof bắt buộc |
|---|---|
| R25 → R01/R02/R14 | Moodboard có source link + nguyên lý layout, annotated diagram; R02 chọn art direction, R14 áp lên footage thật; proof style frame trước/sau, ghi reference khác actual |
| R04/R05 → R07/R08 | Shot IDs, usable ranges/FPS/handles, movement axis; chốt cut/retime mapping, kiểm source bounds; proof actual sequence + curve |
| R06/R20 → R13/R14/R07 | Verified facts, transcript/timecodes, stress/meaning; chốt copy và readable interval; proof text preview đúng chữ Việt, caption timing và clip |
| R02/R13/R14 ↔ R09/R08 | Type scale/grid/anchor/line breaks, protected subject, semantic group; chốt layout trước motion, keyframe/selector/curve, readable hold; proof layout overlay + actual playback |
| R16/R17/R18 ↔ R07/R08/R09 | Licensed track/beatmap/cue IDs, story energy; thống nhất phrase/cut/motion accents có lý do; proof synced playback và exact frame/sample mapping |
| R10/R11/R12 ↔ R02/R15 | Effect intent, graph, mask, color/alpha pipeline; chốt layer order, no-effect alternative; proof bypass A/B và temporal sample |
| R07/R23 → R19/R21/R22 | Picture lock + action IDs/timecode, mix stems, automation; nếu picture timing đổi, re-spot, re-align và remix phần ảnh hưởng; proof AV sync/listening + đo |
| R14/R15/R12 ↔ R23/R24 | Font refs, readable frame, layer/alpha/color transforms, safe zones; chốt composition render order; proof actual full-resolution output + crop/overlay |
| R26/R27 → R28 → role sửa | Evidence pair, issue severity, expected/actual/timecode, root-cause hypothesis; R28 cấp ticket sửa đúng role, reviewer kiểm lại; không tự sửa lén, không promote nếu regression |

Mỗi bàn giao có joint decision ID theo P06; receiver kiểm asset ID, hash, timing, rights, tool capability và `used_artifact_ids`; trả accepted/rejected có lý do, tạo mapping tới candidate thật. Ví dụ R14 giao title layer: R09 không tự thay font/line break; nếu motion làm text collision hoặc thiếu thời gian đọc, gửi issue và cùng R14/R07 điều chỉnh; R08 cập nhật curve; R23 kiểm toàn bộ dependency; R26 xác minh. Không gọi việc gửi tin nhắn giữa agent là phối hợp hoàn thành.

