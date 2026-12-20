# Ước lượng backlog LAB-5 theo SWP

Báo cáo HTML của skill `tkm:estimate-swp`: [reports/estimate-swp-sakura-market-lab5-project1-20261220.html](reports/estimate-swp-sakura-market-lab5-project1-20261220.html)

**Tóm tắt:** chấm 158 việc lá (113 issue + 45 sub-issue), tổng **621 SWP**, quy ra **1.095 giờ**; hiệu chỉnh: chấp nhận (`accepted`), mức xử lý `medium`, chạy ngày 2026-12-20.

Mô hình chấm `swp-matrix-v2`: SWP tra từ bảng Scope × Complexity. Độ tin cậy của skill: cao 69, vừa 83, thấp 6 việc. 26 epic và issue cha không chấm riêng, SWP và giờ của chúng là tổng các việc con.

Lưu ý khi đọc HTML: chế độ xem "Giờ" của báo cáo nhân SWP với hệ số mặc định 1, không phải quy tắc 3 + 1 × SWP ở §2; caveat về trường `Giờ ước lượng` trong HTML mô tả lúc chấm điểm, trước khi trường này được ghi lại theo quy tắc. Số giờ chính thức là số trong file này và trên Project.
Số `#n` là số issue trên GitHub, trong ngoặc là mã backlog. Mã S…, A…, D… trỏ tới dòng trong `PREMISE.md`.

## 1. Issue mẫu skill chọn để kiểm tra

Skill tự chọn 5 issue mẫu theo quy tắc cố định. Tôi (PL) xem từng issue hai vòng: chọn mức khó trước, rồi chọn điểm cụ thể.

| Issue | Điểm skill (Scope × Complexity → SWP) | Giá trị chốt của tôi | Lý do |
|---|---|---|---|
| #27 (E02-T05-S1) Viết BM-51 cho SM_USER_ADMIN — skill chọn vì *điểm thấp nhất* | 1 × 1 → **1** | 1 (giữ nguyên) | Một màn, điền theo khuôn BM-51 có sẵn, chỉ cần giữ ID của wireframe; tiêu chí hoàn thành chỉ là đủ mục 4.1–5 và PL review. Không có logic, không có API. Lúc chia backlog tôi cũng ước 4 giờ, quy ước ra 4 giờ: khớp. Đây là mốc thấp nhất của thang, giữ 1. |
| #48 (E03-T08-S1) Khối hồ sơ, danh sách tư cách và lịch sử — skill chọn vì *trung vị* | 3 × 1 → **4** | 4 (giữ nguyên) | Ba khối trên một màn (sửa hồ sơ qua API-PAR-12, danh sách tư cách, lịch sử đổi trạng thái) nên Scope 3 là đúng. Logic chỉ là form thường: ẩn trường theo role, chặn số điện thoại quá 20 ký tự ở cả form lẫn server, nên Complexity 1. Ước trực tiếp 6 giờ, quy ước 7 giờ. Giữ làm mốc giữa thang. |
| #178 (E13-T07) Kiểm thử E2E 5 kịch bản nghiệm thu kiến trúc — skill chọn vì *điểm cao nhất* | 5 × 2 → **8** | 8 (giữ nguyên) | Năm kịch bản Gherkin đã viết sẵn ở DESIGN-SM-001 §9, đi qua năm phân hệ (相対 bị chặn, せり 保留, khóa ngày kèm 訂正, đổi tỷ lệ thưởng, giao hàng offline), mỗi bước Then phải kiểm trên DB hoặc UI. Rộng nhất backlog nên Scope 5. Complexity chỉ 2 vì kịch bản đã có, việc là tự động hóa; lệch mã `M_CMN_11` / `M_BDY_12` đã chốt ở S9. Ước trực tiếp 10 giờ, quy ước 11 giờ. Không nâng: skill giả định 6 việc phụ thuộc đã xong; chưa xong thì là trễ lịch, không làm việc này to ra. |
| #44 (E03-T06-S3) Đổi API-TRD-04 buyer-check theo interface mới — skill chọn vì *lệch xa trung vị* | 1 × 1 → **1** | 1 (giữ nguyên) | Một endpoint thêm tham số `amount` và đổi dạng trả về; phần khó (7 mã kết quả) nằm ở #42 (E03-T06-S1), issue này chỉ gọi lại. Hai tiêu chí hoàn thành đơn giản (vượt hạn mức → `LIMIT_EXCEEDED`, người mua không tồn tại → 400). Đặt cạnh #27 thì cùng cỡ: một việc, theo khuôn. Ước trực tiếp 3 giờ, quy ước 4 giờ. Giữ 1. |
| #121 (E08-T14) Đối chiếu kết quả với test vector chính thức khi nhận Phụ lục C — skill chọn vì *độ tin cậy thấp nhất* | 2 × 1 → **3** | 3 (giữ nguyên) | Skill ít chắc nhất vì bộ vector của khách (Phụ lục C) chưa tới. Tôi giữ 3 vì khung chạy vector do #117 (E08-T13) dựng trước, issue này chỉ nạp thêm vector và lập báo cáo lệch; tiêu chí hoàn thành ghi mỗi chỗ lệch thành một issue riêng kèm quyết định PL, nên phần sửa (nếu có) không dồn vào đây. Ước trực tiếp 4 giờ, quy ước 6 giờ. Rủi ro nằm ở lịch (chờ khách, #123), không ở độ lớn. |

**Vì sao không sửa issue nào:** năm mẫu phủ cả đáy, giữa, đỉnh, điểm lệch và điểm mơ hồ nhất; đặt cạnh nhau thì điểm tăng đúng theo độ rộng thật của việc (1 → 4 → 8), và giờ ước trực tiếp (làm trước khi chấm) chênh giờ quy ước không quá 2 giờ ở cả năm mẫu. Sửa một mẫu sẽ kéo theo hiệu chỉnh các việc cùng nhóm trong 153 việc còn lại mà không có bằng chứng, nên tôi giữ nguyên và skill ghi trạng thái `accepted`.

## 2. Cách quy đổi ra giờ

**Cách chọn:** quy ước cố định theo SWP, không lấy giờ ước trực tiếp từng issue.

**Vì sao:** lúc chia backlog tôi đã ước giờ trực tiếp cho từng issue (theo role, 6 giờ tập trung/ngày), tổng 1.070 giờ. Xếp số đó theo SWP thì thấy một phần chi phí cố định: SWP 1 có trung vị 4,5 giờ, SWP 3 là 6 giờ, SWP 5–6 là 8 giờ. Lý do là việc lá nào cũng gánh cùng một DoD: PR, review, integration test trong CI, cập nhật spec. Hồi quy bình phương tối thiểu giờ trực tiếp theo SWP ra ≈ 3,38 + 0,86 × SWP; tôi làm tròn thành 3 + 1 × SWP để ai cũng tính tay được.

**Quy tắc:** giờ việc lá = 3 + 1 × SWP. Epic và issue cha = tổng giờ con.

**Áp dụng nhất quán:** script ghi SWP và giờ cho cả 158 việc lá lên trường `SWP`, `Giờ ước lượng` của Project, rồi cộng lên 26 epic / issue cha; không sửa tay việc nào. Kết quả: 1.095 giờ so với 1.070 giờ ước trực tiếp, trung bình mỗi việc lệch 1,4 giờ.

| SWP | Số việc lá | Giờ theo quy ước | Trung vị giờ ước trực tiếp | Khoảng giờ ước trực tiếp |
|---|---|---|---|---|
| 1 | 6 | 4 | 4,5 | 3–6 |
| 2 | 12 | 5 | 5,5 | 3–6 |
| 3 | 54 | 6 | 6 | 3–10 |
| 4 | 29 | 7 | 8 | 4–12 |
| 5 | 31 | 8 | 8 | 4–16 |
| 6 | 25 | 9 | 8 | 6–14 |
| 8 | 1 | 11 | 10 | 10–10 |
| **Tổng** | **158** | **1.095** | — | tổng ước trực tiếp 1.070 |

**Danh sách theo dõi.** Lọc việc có tỷ số giờ trực tiếp / SWP lệch quá 2 lần so với trung vị (1,67 giờ/SWP): 6 việc.

| Issue | SWP | Giờ quy ước | Giờ ước trực tiếp | Nhận xét |
|---|---|---|---|---|
| #27 (E02-T05-S1) Viết BM-51 cho SM_USER_ADMIN | 1 | 4 | 4 | Chỉ lọt lưới vì SWP 1 làm tỷ số cao; giờ trực tiếp bằng giờ quy ước, không cần theo dõi |
| #50 (E03-T08-S3) Khối đơn chờ duyệt 解除 của 仲卸 | 1 | 4 | 5 | Một khối màn nhỏ; lệch 1 giờ, chấp nhận |
| #103 (E08-T02) Xác định giao dịch thuộc kỳ và giá trị hiệu lực (R1, R2) | 1 | 4 | 6 | Logic 完納奨励金 (R1 kỳ theo 業務日, R2 giá trị hiệu lực sau 訂正); sai ranh giới tháng là sai tiền thưởng. Rủi ro ước thấp |
| #105 (E08-T04) Tính căn cứ theo từng giao dịch, chặn trên bằng giá trị hiệu lực (R4) | 1 | 4 | 6 | R4 chặn trên bằng giá trị hiệu lực, đúng chỗ DB mô tả thiếu (S10); TV-10, TV-11 bắt lỗi này. Rủi ro ước thấp |
| #132 (E09-T07-S1) SCR-080 danh sách phiên bản | 1 | 4 | 4 | Chỉ lọt lưới vì SWP 1 làm tỷ số cao; giờ trực tiếp bằng giờ quy ước, không cần theo dõi |
| #171 (E13-T03) Cấu hình Vercel Cron cho batch và job gửi email | 5 | 8 | 4 | Ngược chiều: quy ước cao hơn ước trực tiếp 4 giờ. Cấu hình cron đơn giản; nếu thực tế chỉ khoảng 4 giờ thì đây là phần dư, không phải rủi ro trễ |

Tôi giữ quy tắc cho cả #103 và #105, không nâng tay: nâng riêng hai việc thì quy tắc không còn áp đều. Thay vào đó ghi thành rủi ro ước lượng và so giờ thực tế ở sprint đầu tiên làm E08 (đang xếp Sprint 2, xem `progress-report.md`). Nếu hai việc này vượt 6 giờ thì chấm lại các quy tắc R còn lại của E08 trước khi lên kế hoạch sprint sau.

Ngoài lưới trên, có 7 việc mà quy ước thấp hơn giờ ước trực tiếp từ 4 giờ trở lên, chủ yếu là RPC và màn hình lớn: #92 (E06-T06) 8 so với 16, #63 (E04-T08) 8 so với 14, #59 (E04-T04) 9 so với 14, #64 (E04-T09) 7 so với 12, #78 (E05-T05) 8 so với 12, #98 (E07-T05) 8 so với 12, #99 (E07-T06) 6 so với 10. Nhóm này cũng nằm trong danh sách theo dõi khi tới lượt làm.

Kiểm sơ bộ bằng Sprint 1 (số giả lập): 22 việc Done có giờ quy ước 153, giờ ước trực tiếp 146, giờ thực tế 163. Thực tế vượt quy ước 7%, phần vượt lớn nhất ở #14 (E01-T13) +4 giờ, #11 (E01-T10) +2 giờ. Một sprint chưa đủ để đổi quy tắc; xem lại sau Sprint 3.

## 3. Tổng theo epic

Chỉ cộng việc lá; epic và issue cha đã mang tổng của con, cộng vào sẽ đếm hai lần.

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 (E01) Nền tảng DB & RPC theo mô hình đích | 15 issue lá (15 issue) | 75 | 120 | Nền cho mọi RPC; gần hết nằm trong Sprint 1 |
| #17 (E02) Xác thực, MFA và quản trị tài khoản | 11 issue lá (4 issue + 7 sub-issue) | 36 | 69 | MFA (#18) là issue cha có sub-issue |
| #31 (E03) Tư cách tham gia theo loại căn cứ (許可 / 承認 / 登録) | 17 issue lá (6 issue + 11 sub-issue) | 55 | 106 |  |
| #52 (E04) Giao dịch 相対 / せり | 12 issue lá (9 issue + 3 sub-issue) | 52 | 88 | Quy ước thấp hơn ước trực tiếp nhiều nhất (-18 giờ): RPC chốt giao dịch và màn SM_AITAI_ENTRY lớn, cần theo dõi |
| #66 (E05) Giao hàng nhiều lần và tạm lưu offline | 12 issue lá (5 issue + 7 sub-issue) | 46 | 82 | Có việc PL #79 thiết kế lối ra 保留 / 例外 (S3, D6) |
| #81 (E06) Sửa sau chốt bằng bút toán append-only | 10 issue lá (5 issue + 5 sub-issue) | 42 | 72 |  |
| #93 (E07) Khóa 業務日 và chặn sửa trực tiếp | 7 issue lá (7 issue) | 29 | 50 |  |
| #101 (E08) 完納奨励金 — tính, điều chỉnh và chốt 2 bước | 20 issue lá (14 issue + 6 sub-issue) | 70 | 130 | Epic của ràng buộc đặc biệt: mỗi quy tắc R1–R9 và mỗi bước chốt hai bước là một issue riêng, nhãn `special:kanno-shoreikin`. Có việc PL làm rõ #123 (Q2). Quy ước cao hơn ước trực tiếp +12 giờ |
| #124 (E09) Phiên bản quy tắc chợ | 10 issue lá (7 issue + 3 sub-issue) | 38 | 68 |  |
| #136 (E10) Thông báo qua outbox và email | 5 issue lá (5 issue) | 20 | 35 | Có việc PL #140 chọn dịch vụ email |
| #142 (E11) Màn hình phụ trợ (13 màn ngoài lõi) | 20 issue lá (20 issue) | 75 | 135 | 13 màn phụ trợ; có việc PL #162 chốt lô 下見済 → 公開 (Q-DB-01) |
| #163 (E12) Khoản thanh toán tối thiểu cho tính thưởng | 4 issue lá (4 issue) | 17 | 29 | Phạm vi thêm theo L5-08 (S6, A9, D8): chỉ phần thanh toán tối thiểu để thưởng chạy được. Có việc PL #167 (Q-DB-04) |
| #168 (E13) Vận hành, kiểm thử tích hợp và nghiệm thu | 15 issue lá (12 issue + 3 sub-issue) | 66 | 111 | Gồm 3 việc PL (#179, #181, #184). Quy ước cao hơn ước trực tiếp +17 giờ vì nhiều việc nhỏ, mỗi việc cộng 3 giờ DoD |
| **Tổng** | **158 issue lá (113 issue + 45 sub-issue)** | **621** | **1.095** | Ước trực tiếp lúc chia backlog: 1.070 giờ |

## 4. So sánh với estimate LAB-1

LAB-1 lấy cột giờ đã điều chỉnh trong `backlog/lab1-effort.md` (MD thô × 2,6 cho dev, × 1,3 cho design, 1 MD = 8 giờ). LAB-5 là giờ quy ước của việc lá, gom theo trường `lab1Function` của từng issue. Chênh = LAB-5 − LAB-1.

| Phần (chức năng → epic) | LAB-1 (giờ) | LAB-5 (giờ) | Chênh | Vì sao |
|---|---|---|---|---|
| FG-01 認証・アカウント → E02 | 733 | 76 | -657 (10%) | Chỉ có màn đăng nhập, quản trị tài khoản và MFA đã thiết kế ở LAB-4. Ngưỡng khóa tài khoản theo giả định A6, không đổi giờ |
| FG-02 参加者管理 → E03 (+ E01) | 858 | 125 | -733 (15%) | Phần tư cách theo loại căn cứ thiết kế kỹ ở LAB-4 nên là nhóm lớn nhất của LAB-5. F-005, F-006 chưa có issue (F-006 thuộc R-1) |
| FG-03 ロット管理 → E11 lô + E01-T06 | 972 | 67 | -905 (7%) | Chỉ phần thêm/sửa so với prototype. Nút 「公開」 theo A1 / D9 đã nằm trong giờ hiện có |
| FG-04 取引管理 → E04 (+ E11 màn giao dịch) | 1.019 | 122 | -897 (12%) | Thêm bước tạo `payments` khi chốt (S1) và quy tắc hủy giao dịch (S4, D7) làm LAB-5 nhiều việc hơn thiết kế cũ; vẫn thấp vì API giữ như prototype không thành issue |
| FG-05 訂正・承認 → E06 | 936 | 80 | -856 (9%) | F-010 chưa chia vì luồng xin / duyệt chưa thiết kế. Thêm BM-53 ngắn cho `request_correction` (S5) |
| FG-06 引渡し管理 → E05 | 1.139 | 67 | -1.072 (6%) | Màn ngoại lệ giao hàng SCR-053 vẫn ở R-1; chỉ thêm lối ra tối thiểu cho 保留 / 例外 (S3, D6) |
| FG-07 照合・締め → E07, E12 | 1.388 | 79 | -1.309 (6%) | F-020, F-022 chưa có issue (đối soát ngày, tranh chấp thuộc R-1). Ghi nhận thanh toán chỉ làm bản tối thiểu ở E12 (S6, A9, D8): phạm vi thêm so với LAB-4 nhưng nhỏ hơn SCR-063 đầy đủ |
| FG-08 完納奨励金 → E08 | 577 | 124 | -453 (21%) | LAB-4 thiết kế trọn nhóm này và backlog tách mỗi quy tắc thành issue riêng, nên LAB-5 gần LAB-1 nhất (21%). Đổi thiết kế S2 / D1 (thứ tự khóa), S10, S11, A3, A4 không thêm issue; rủi ro ước thấp ở #103, #105 |
| FG-09 規程・マスタ管理 → E09 | 629 | 70 | -559 (11%) | F-027 (danh mục cơ bản) thuộc R-1. Rollback chuyển sang `recon_manager` (S7, D2) và bỏ SCR-083 / SCR-054 (S12) không đổi giờ |
| FG-10 通知 → E10 | 619 | 35 | -584 (6%) | F-029 (cấu hình thông báo) thuộc R-1; thông báo trong app chỉ ở mức tối thiểu (A8) |
| FG-11 報告・データ出力 → E11 RPT-01, E08 CSV thưởng | 1.227 | 31 | -1.196 (3%) | Chỉ RPT-01 có wireframe. CSV kế toán bỏ khỏi baseline (S14) nên F-032, F-033 không có issue; còn CSV kết quả thưởng P2 |
| FG-12 監査 → E01 audit, E11 | 473 | 43 | -430 (9%) | Audit nằm rải trong khung RPC của E01. Phân vùng `audit_logs` theo tháng (S8, D3) không đổi giờ |
| FG-13 運用基盤 → E05 PWA, E13 | 1.217 | 63 | -1.154 (5%) | F-038, F-045, F-041 thuộc R-1 (chứng từ, in PDF, hạn lưu trữ). Mốc giám sát 10:15 JST theo A7 |
| FG-14 データ移行 → — | 801 | 0 | -801 (0%) | Chưa có thiết kế chuyển đổi dữ liệu cũ nên chưa chia; chỉ có seed mới #15 (E01-T14), không gắn F |
| Việc không gắn chức năng LAB-1 → E01, E13 | — | 113 | +113 | 15 việc nền và vận hành: khung migration, index, seed, test ràng buộc DB, CI, E2E, load test, runbook, câu hỏi khách, sửa spec #184 (gom S1–S15). LAB-1 không tách riêng các việc này |
| **Tổng** | **12.589** | **1.095** | **-11.494 (8,7%)** | |

**Vì sao LAB-5 chỉ bằng 8,7% LAB-1.** Hai con số đo hai thứ khác nhau:

1. **Hệ số.** Cột LAB-1 đã nhân 2,6 cho dev (sửa lỗi 0,3 + unit test 0,7, cộng buffer 30%); bỏ hệ số thì LAB-1 thô còn 5.148 giờ. Giờ LAB-5 đã gồm unit test và integration test (nằm trong DoD) nhưng không có buffer và không có quỹ giờ sửa lỗi riêng.
2. **Phạm vi chức năng.** LAB-1 ước cho cả RFP: 164 tính năng, 48 màn. 14 chức năng chưa có issue nào ở LAB-5 (F-005, F-006, F-010, F-020, F-022, F-027, F-029, F-032, F-033, F-038, F-041, F-042, F-043, F-045), chiếm 3.396 giờ LAB-1, trong đó riêng chuyển dữ liệu FG-14 là 801 giờ. Đây là các phần thuộc R-1 (28 màn chưa có wireframe), chuyển dữ liệu cũ chưa thiết kế, hoặc bị bỏ khỏi baseline (S14).
3. **Phạm vi trong từng chức năng.** Kể cả chỉ so các chức năng đã có issue và bỏ hệ số, LAB-1 thô là 3.760 giờ, LAB-5 là 982 giờ (26%). LAB-5 chỉ chia phần LAB-4 đã thiết kế: 7 màn lõi, 13 màn phụ trợ, 3 màn phiên bản quy tắc, và chỉ phần phải thêm / sửa so với prototype (DB-diff, api-list §2–§3); API giữ nguyên như prototype (api-list §1) không thành issue.
4. **Chi phí quản lý.** Bảng MM theo role của LAB-1 còn có PM, BrSE, phiên dịch, viết spec, hạ tầng tính riêng, không nằm trong 12.589 giờ. LAB-5 chỉ đếm giờ của việc lá (dev, test, và 8 việc PL làm rõ / gửi khách), không có giờ họp, điều phối, review spec.

Vì vậy LAB-5 không thay estimate hợp đồng của LAB-1. Phần LAB-5 dùng được để kiểm lại LAB-1 là các nhóm LAB-4 đã thiết kế đủ: ở FG-08 LAB-5 bằng 21% LAB-1 đã điều chỉnh và 55% LAB-1 thô, tức với thiết kế hiện tại LAB-1 không ước thiếu cho 完納奨励金; rủi ro của nhóm này nằm ở công thức khách chưa chốt (Q2, #123) hơn là ở khối lượng. Phần R-1 và chuyển dữ liệu cần ước lại khi có thiết kế; tôi không sửa số LAB-1.
