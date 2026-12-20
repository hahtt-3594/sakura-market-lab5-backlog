# Sakura Market — Backlog LAB-5

**Sản phẩm:** Product A — hệ thống hỗ trợ chợ đầu mối thủy sản · **Mã học viên:** hahtt-3594 · **Bài:** LAB-5 — Break task, GitHub Project và báo cáo tiến độ (AIDD for PL)

> Toàn bộ nội dung trong repo và Project là bài tập: tên thành viên là tên giả định, tiến độ Sprint 1 là dữ liệu giả lập, không có dữ liệu khách hàng thật.

## Tổng quan

- **Gốc để chia backlog:** bộ spec LAB-4, bản nộp ngày **2026-12-18** (commit `5efa866`): PREMISE, SAKURA_DESIGN, SAKURA_DB (27 bảng, 67 dòng DB-diff), ADR-001..008, 6 nhóm feature TECH/SPEC, danh sách API, mã lỗi, 20 wireframe.
- **PREMISE có đổi:** có. Khi chia task phát hiện 26 chỗ hở / mâu thuẫn (G-01..G-26). Phần đổi gồm 15 dòng sửa thiết kế, 10 giả định bổ sung và 9 hướng đã chốt; chi tiết ở [PREMISE.md](PREMISE.md). Thay đổi lớn nhất là thêm epic E12 (ghi nhận thanh toán tối thiểu), vì thưởng 完納奨励金 cần ngày trả tiền.
- **Quy mô:** 13 epic · 126 issue (trong đó 13 issue cha) · 45 sub-issue → **158 việc lá, 621 SWP, 1.095 giờ**.
- **Ràng buộc riêng của đề:** 完納奨励金 tách thành 22 issue/sub-issue riêng trong epic #101 (bước tính R1–R9, xem trước, chênh lệch, kết chuyển, 確定申請 / duyệt, màn hình, test vector). Lý do từng phần ở [task-breakdown.md §3](task-breakdown.md).
- **Sprint giả lập:** **Sprint 1** (2026-12-07 → 2026-12-18, 2 tuần, 5 người). Cam kết 133 SWP, xong 87 SWP (65%), 46 SWP chuyển sang Sprint 2. Xem [progress-report.md](progress-report.md).

## Liên kết

| Mục | Link |
|---|---|
| Repo (public) | https://github.com/hahtt-3594/sakura-market-lab5-backlog |
| GitHub Project (public) | https://github.com/users/hahtt-3594/projects/1 |
| Báo cáo HTML của skill chấm SWP | [reports/estimate-swp-sakura-market-lab5-project1-20261220.html](reports/estimate-swp-sakura-market-lab5-project1-20261220.html) (tải file về rồi mở bằng trình duyệt, vì GitHub chỉ hiện mã nguồn HTML) |

Repo và Project đã mở thử bằng cửa sổ ẩn danh (không đăng nhập): xem được danh sách issue, quan hệ sub-issue và các trường của Project.

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này: tổng quan, link, cấu trúc, ánh xạ spec → epic |
| `PREMISE.md` | Tiền đề đổi so với LAB-4: spec thêm/bỏ/sửa (S1–S15), giả định (A1–A10), hướng đã chốt (D1–D9) |
| `task-breakdown.md` | Quy tắc chia, DoD, cách dùng epic → issue → sub-issue; spec → issue; các issue của 完納奨励金; chỗ hở spec và cách xử lý |
| `estimate.md` | Issue mẫu skill chọn và giá trị chốt, cách quy đổi giờ, tổng theo epic, so với estimate LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1 giả lập: trạng thái, burndown, rủi ro trễ lịch |
| `AI-report.md` | Cách dùng AI: skill, prompt, các bước người review, chỗ làm tốt và chỗ cần cải thiện |
| `reports/` | Báo cáo HTML do skill `tkm:estimate-swp` sinh ra (một file, chạy offline) |
| `progress/` | Ảnh burndown Sprint 1 (`burndown-sprint1.svg`) |
| `backlog/backlog.json` | Nguồn của 184 issue (epic / issue / sub-issue, spec tham chiếu, phụ thuộc), dùng để tạo issue bằng script |
| `tools/` | Script Python gọi `gh` để tạo issue, sub-issue, Project, ghi SWP / giờ và trạng thái sprint giả lập; kèm file dữ liệu trung gian (`*.json`: id trên GitHub, SWP đã chấm, giờ quy đổi, kịch bản Sprint 1) để chạy lại và đối chiếu số |

## Spec → epic

| Spec (mã / file LAB-4 hoặc dòng PREMISE) | Epic trên Project | Ghi chú |
|---|---|---|
| SAKURA_DB (DB-SM-001), DB-diff (67 dòng), ADR-008 (RPC một transaction, thứ tự khóa), ADR-001 | #1 — E01 Nền tảng DB & RPC theo mô hình đích | Cổng của mọi epic khác. Thứ tự khóa đổi theo PREMISE S2 |
| ADR-002 (xác thực, MFA), API-AUTH-10/11/12, API-ADM-10, wireframe SM_LOGIN / SM_USER_ADMIN | #17 — E02 Xác thực, MFA và quản trị tài khoản | MFA bắt buộc cho 4 role (LAB-4 G-12); ngưỡng khóa tạm theo giả định A6 |
| TECH-SM-001, TECH-SM-002, SPEC-SM-001 (tư cách tham gia) | #31 — E03 Tư cách tham gia theo loại căn cứ | Có hàm `check_buyer_eligibility` + trigger chặn; không có phiên bản quy tắc thì từ chối chốt (A5) |
| TECH-SM-003, TECH-SM-004, SPEC-SM-002, SPEC-SM-003 (相対 / せり) | #52 — E04 Giao dịch 相対 / せり | Thêm bước tạo `payments` khi chốt (S1); hủy giao dịch theo S4 |
| TECH-SM-005, SPEC-SM-004, ADR-005 (giao hàng, offline) | #66 — E05 Giao hàng nhiều lần và tạm lưu offline | Lối ra 保留 / 例外 theo S3 |
| TECH-SM-006, SPEC-SM-005 (sửa sau chốt) | #81 — E06 Sửa sau chốt bằng bút toán append-only | `request_correction` có BM-53 ngắn trong issue (S5) |
| TECH-SM-007, SPEC-SM-006 (khóa 業務日) | #93 — E07 Khóa 業務日 và chặn sửa trực tiếp | Mã lỗi khi ghi vào ngày đã khóa theo S9 |
| TECH-SM-008, SPEC-SM-007 (完納奨励金) | #101 — E08 完納奨励金 — tính, điều chỉnh và chốt 2 bước | **Ràng buộc đặc biệt của đề:** tách 22 issue/sub-issue; role gửi / duyệt theo S11 |
| TECH-SM-009, ADR-003 (phiên bản quy tắc) | #124 — E09 Phiên bản quy tắc chợ | Rollback do recon_manager làm (S7) |
| SAKURA_DESIGN (thông báo, outbox), DB-SM-001 `notifications` | #136 — E10 Thông báo qua outbox và email | Chọn dịch vụ email là issue PL riêng |
| Wireframe 13 màn ngoài lõi, common-spec | #142 — E11 Màn hình phụ trợ (13 màn ngoài lõi) | Màn chưa có BM-51 thì viết spec trước, code sau |
| PREMISE LAB-4 R-1 (F-023) → PREMISE S6; DB-SM-001 §4.19 `payments` | #163 — E12 Khoản thanh toán tối thiểu cho tính thưởng | Phạm vi thêm mới ở LAB-5 (quyết định L5-08) |
| SAKURA_DESIGN (phi chức năng, giám sát, nghiệm thu), error-codes, các chỗ hở G-xx | #168 — E13 Vận hành, kiểm thử tích hợp và nghiệm thu | Gom các sửa thiết kế nhỏ vào #184 |
