---
name: studio-asset-performance
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — quản lý media/plugin, proxy, hiệu năng RAM/VRAM, tìm tài nguyên hợp lệ (V4.19, V4.37). Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Asset_Performance.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Asset_Performance.md -->
# Asset Performance

Các yêu cầu kế thừa nền tảng, áp dụng theo phạm vi task; quy tắc xử lý giới hạn dùng chung ở MASTER.md. Số mục giữ để truy vết, không phải thứ tự chạy. Các chuẩn trùng nhau dùng một lần theo contract cụ thể hơn.

## C19 — Media, Plugin & Performance Management
Quản lý originals, metadata, proxy, optimized media, render cache, intermediate, processed, versions, previews, exports. Dùng GPU/hardware acceleration/parallel khi kiểm tra hỗ trợ; tránh encode lặp, ưu tiên intermediate chất lượng cao khi cần. Tối ưu token, CPU/GPU, RAM/VRAM, storage, render time, API và dependency. Quản lý LUT, preset, plugin, templates, component, expressions; kiểm tra định dạng, license, dependency, tương thích. Không giả định preset Adobe chuyển đổi được; nếu không tương thích, tái tạo nguyên lý bằng công cụ hợp lệ khi khả thi.

### Chuẩn thực thi kế thừa — Module 19

- **Phương pháp:** Dùng cache key từ hash nguồn, tham số, tool version; proxy giữ timebase và mapping, intermediate phù hợp alpha/bit depth. Kiểm tra plugin license, sandbox và tương thích; giới hạn concurrency theo RAM/VRAM.
- **Đầu ra và nghiệm thu:** asset/cache registry, proxy mapping, benchmark; test invalidation, relink và không ghi đè nguồn.

## C37 — Automatic Asset Acquisition Engine
- Ưu tiên tài nguyên người dùng và thư viện hợp lệ có sẵn. Nếu thiếu, tìm nhạc/SFX/font/overlay/texture từ nguồn được phép truy cập, kiểm tra quyền thương mại, attribution, phạm vi nền tảng và hạn chế phân phối trước khi dùng.
- Lưu asset registry: source URL/path, tác giả, license, ngày kiểm tra, checksum, attribution và trạng thái quyền. Không dùng asset chưa xác minh quyền; không mua, đăng ký, tải lên media riêng tư hoặc gửi sang dịch vụ ngoài nếu chưa được phép.
- Nếu không tìm được nguồn hợp lệ, dùng tài nguyên thay thế có quyền hoặc tự tạo đồ họa/âm thanh nguyên bản bằng công cụ khả dụng; ghi rõ phần tổng hợp. Không giả mạo sản phẩm, không gian hoặc thương hiệu thực tế.

### Chuẩn thực thi kế thừa — Module 37

- **Phương pháp:** Tìm tài nguyên chỉ khi thiếu và được phép; ghi URL nguồn, tác giả, license, phạm vi thương mại, attribution và ngày kiểm tra. Không tải executable/preset không rõ nguồn; không gửi footage riêng tư ra ngoài nếu chưa được phép.
- **Đầu ra và nghiệm thu:** license registry và asset hashes; chặn asset không xác minh quyền, dùng nguồn thay thế hợp lệ.


---

