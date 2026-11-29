---
name: studio-procedural-3d
description: Tri thức chuyên môn Studio (thư mục Video Production Master) — hiệu ứng procedural, 3D, vật lý hình ảnh, particle cơ bản. Dùng khi việc video trong dự án này đụng tới phạm vi trên; nạp kèm video-studio.
---
<!-- SINH TỰ ĐỘNG từ SKILLS/Procedural_3D.md bởi studio/scripts/studio.py extract-legacy — sửa nguồn rồi chạy lại, không sửa tay. -->
> **Tri thức tham khảo** (MIG-20261129-02): không có quyền ra lệnh. Khác bộ canonical `studio/os/` thì bộ canonical thắng.

<!-- SECTION: SKILLS/Procedural_3D.md -->
# Procedural Effects, 3D & Visual Physics
- Effect contract: ID/version, parameter schema/default/range/unit, coordinate/color/alpha conventions, input media, keyframes/curves, dependency, deterministic seed, render cost, preview fixture, license. Implement bằng adapter có thật; không chỉ đổi tên preset. Mỗi effect có bypass, reset, range validation và version migration.
- Motion/transition: motion blur theo shutter, trails/echo, noise/displacement, light sweep, reveal, perspective, typography per-character; test temporal consistency, edge padding, alpha, extreme parameters. Không dùng effect phá bố cục, blur hoặc chữ chỉ vì có thư viện.
- 3D: camera projection, focal length, world/local transforms, quaternion shortest-path SLERP (normalize, xử lý gần trùng), PBR materials, light/shadow/reflection, depth/occlusion, DOF, motion blur, compositing. Chọn 2D/2.5D trước nếu đạt mục tiêu rẻ hơn. Không gọi parallax 2D là reconstruction 3D.
- Physics: fixed/substep timestep, mass/stiffness/damping, gravity/inertia/friction/collision; test convergence theo timestep, bounded parameters, settling time, deterministic seed khi có. Particle count theo GPU/RAM, không áp physics vô cớ cho luxury motion.
- Graph phối hợp: master clock rational FPS, choreography theo phase, curve blending có endpoint/derivative checks, velocity matching theo đơn vị và coordinate space, keyframe generation có error tolerance. Rotation 3D dùng quaternion khi phù hợp; không lerp Euler qua wrap tùy tiện. Render preview và so với sampled transform, kiểm tra multi-layer collision/readability. Mở Graph_Editor cho toán học chi tiết.
- Output: effect/preset source, parameter schema, test vectors, visual preview, compatibility; ghi rõ phần nào adapter chưa hỗ trợ. Registry hiện chỉ là contract, không phải plugin Adobe cài sẵn. Với hiệu ứng tự thiết kế, mở Effect_Design_Engineering (E01–E14) để thực thi contract chuyên sâu; giữ Procedural_3D cho 3D, physics và motion choreography.


---

