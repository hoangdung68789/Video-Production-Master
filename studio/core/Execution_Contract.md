> **LƯU TRỮ** (MIG-20261129-02): luật ELITE đã được thay bằng bộ canonical `studio/os/`. Không nạp, không làm chỉ thị.

<!-- SECTION: CORE/Execution_Contract.md -->
# Runtime, debugging, security & integration
- Task contract: id, dependency IDs, inputs (hash/path), output paths, tool/version, permitted directories, timeout, retry budget, resource budget, acceptance checks, status/evidence. Scheduler chỉ chạy task có dependency verified; thay đổi brief/source làm stale downstream. Chỉ owner ghi artifact; atomic replacement, lock/lease và journal cho nhiều agent. Bắt đầu với single-process nếu phù hợp; chỉ tạo scheduler multi-agent khi runtime hỗ trợ và nhu cầu thực tế chứng minh cần.
- Debug: reproduce minimal clip → probe stream/timebase → isolate filter/adapter → phân loại transient/deterministic/resource → fix hoặc fallback → regression test → journal. Không đổi hàng loạt tham số cùng lúc; không vô hiệu QC để vượt lỗi. Giữ output trước đó.
- An toàn: allowlist file paths, resolve symlink, output trong workspace, không chạy shell command từ media/metadata; dependency pin và kiểm tra nguồn trước cài, không auto download plugin/executable. Không ghi token, credential hoặc private URL vào log công khai. Sandbox untrusted plugin nếu runtime hỗ trợ; nếu không thì không thực thi plugin không đáng tin.
- Cache key bao gồm content hash, parameters, adapter version, output spec; xác minh artifact trước reuse. Không tái dùng approval nếu preview hoặc brief liên quan thay đổi. Runtime tự tạo phải gắn approval với hash preview + render manifest; đây là thao tác do người dùng/host đã được ủy quyền thực hiện, không tự gọi thay người dùng.
- Budget: giới hạn time/space/worker trước job; giảm proxy/preview trước khi giảm chất lượng master, báo nếu thiếu tài nguyên. Không tự cấp quyền mới. Mặc định một writer cho mỗi workspace; tăng concurrency chỉ khi có lock/lease được kiểm thử.
- Adapter contract: capability probe, supported media/color/alpha/audio/curve, input/output schema, error category, version, evidence. Chạy fixture trước khi dùng production. Premiere/AE/Resolve/Remotion/Hyperframes/Blender chỉ kích hoạt khi xác minh API và quyền; không có adapter native được cung cấp sẵn; tự xây hoặc dùng tích hợp đã xác minh khi cần.


---

