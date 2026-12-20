# Cách chia backlog LAB-5

Nguồn: bộ spec LAB-4 (bản nộp 2026-12-18, commit `5efa866`) → `backlog/backlog.json` → issue trên repo này và Project "Sakura Market LAB-5 — Backlog Product A".
Số `#n` là số issue trên GitHub; trong ngoặc là mã trong backlog (E = epic, T = issue, S = sub-issue). Mã S1…, A1…, D1… trỏ tới dòng trong `PREMISE.md`.

## 1. Quy tắc chia

### 1.1 Dừng chia ở đâu

Giờ trong bảng này là giờ ước trực tiếp lúc chia việc (tổng 1.070 giờ), dùng để kiểm độ mịn. Sau khi chấm SWP, trường `Giờ ước lượng` trên Project được ghi lại theo quy ước 3 + 1 × SWP (tổng 1.095 giờ, xem `estimate.md` §2).

| Cấp | Dùng khi | Quy tắc | Thực tế trong backlog |
|---|---|---|---|
| Epic | Một mảng nghiệp vụ, thường khớp một thư mục feature của spec | Người phụ trách là Minh (PL) để theo dõi, không có giờ riêng; giờ = tổng giờ các việc lá bên dưới | 13 epic, tổng 1.070 giờ ước trực tiếp (1.095 giờ quy ước) |
| Issue (lá) | Một người, một role làm xong; ra **một PR review được** và test được riêng | 3–16 giờ | 113 issue, 3–16 giờ, tổng 811 giờ ước trực tiếp. Chỉ 3 issue trên 12 giờ: #59 (14), #63 (14), #92 (16) — một RPC hoặc một màn, chia nữa thì từng phần không test riêng được |
| Issue cha | Việc trên 16 giờ, hoặc tự tách được theo khối màn hình, nhóm test, hay tầng (hàm SQL / route / test tích hợp) | ≥ 12 giờ; giờ = tổng sub-issue; sub-issue có thể khác role với issue cha | 13 issue cha, 15–31 giờ. Ví dụ: tách theo tầng #53 (E04-T01), #83 (E06-T02); theo khối màn #113 (E08-T12); theo nhóm test #117 (E08-T13, 15 giờ nhưng vẫn tách vì fixture phải độc lập với code test) |
| Sub-issue | Một mảnh của issue cha, một role | 2–8 giờ | 45 sub-issue, 3–8 giờ, tổng 259 giờ ước trực tiếp |

Phân bố giờ của 158 việc lá (issue lá + sub-issue): ≤ 4 giờ: 22 · 5–8 giờ: 115 · 9–12 giờ: 18 · 13–16 giờ: 3. Theo role: BE 84, FE 36, QA 23, PL 8, DevOps 7. Theo ưu tiên: P0 118, P1 39, P2 1.

Quy tắc kèm theo:
- Màn hình chưa có BM-51 thì có issue viết spec trước, issue code sau (ví dụ #27 → #29, #130 → #131).
- Chỗ spec chưa đủ để code thì tạo issue PL làm rõ riêng, 3–6 giờ (#123, #162, #167, #181), không giấu trong issue code.
- Mỗi issue có đủ: Mục tiêu, Phạm vi, Tham chiếu spec, Tiêu chí hoàn thành (kiểm được), DoD chung, Phụ thuộc, Ghi chú. Phụ thuộc đã kiểm bằng script: không có vòng.

### 1.2 Định nghĩa hoàn thành (DoD chung, chép trong mọi issue và sub-issue)

- [ ] Code đã merge qua PR, có ít nhất 1 người review khác người làm
- [ ] Unit test cho logic thuần; integration test trên PostgreSQL thật cho RPC / trigger / ràng buộc; CI xanh
- [ ] Không còn lỗi typecheck / build
- [ ] Spec LAB-4 liên quan được cập nhật nếu cách làm lệch thiết kế (ghi vào lịch sử sửa đổi của file)

Epic không chép DoD chung mà có tiêu chí hoàn thành riêng ở mức cả mảng (ví dụ #101: TV-01..TV-16 xanh, không có đường nào sửa số đã chốt).

### 1.3 Epic → issue → sub-issue trên Project

| Thành phần | Cách dùng |
|---|---|
| Quan hệ cha – con | Dùng sub-issue gốc của GitHub: epic là cha của issue, issue cha là cha của sub-issue. Thanh "Sub-issues progress" cho thấy tiến độ |
| Trường `Loại` | Epic / Issue cha / Issue / Sub-issue |
| Cộng giờ | Chỉ cộng `Loại` = Issue và Sub-issue (158 việc lá, 1.095 giờ). Epic và Issue cha đã mang tổng của con, cộng vào sẽ bị đếm hai, ba lần |
| `Status` | Todo / In Progress / In Review / Blocked / Done |
| `Sprint` | Vòng lặp 2 tuần, Sprint 1 bắt đầu 2026-12-07 |
| `Người phụ trách (giả định)` | Minh (PL), Bình (BE), Chi (BE), Dũng (FE), Giang (QA) — tên giả định |
| `Ưu tiên`, `Epic` | P0 / P1 / P2; tên epic để lọc và gom nhóm |
| `SWP`, `Giờ ước lượng`, `Giờ thực tế` | SWP điền ở bước chấm điểm SWP; giờ ước lượng ghi theo quy ước 3 + 1 × SWP sau bước chấm (lúc chia việc dùng giờ ước trực tiếp `estimateHours`); giờ thực tế điền khi đóng việc |
| Nhãn | `area:*` (be, fe, qa, db, ops), `epic:*`; 22 việc của 完納奨励金 và epic #101 có thêm `special:kanno-shoreikin` |

## 2. Spec → issue

Danh sách chỉ ghi việc (không ghi epic). Việc dùng nhiều spec thì có mặt ở nhiều dòng.

| Spec | Epic | Issue/sub-issue | Phần spec không thành issue và lý do |
|---|---|---|---|
| PREMISE (LAB-4) | E01, E02, E03, E07, E08, E13 | #4, #18, #35, #51, #96, #103, #104, #110, #181 | R-1 (28 màn chưa thiết kế), R-3 (upsale), R-4 (in PDF, ảnh bằng chứng, chuyển dữ liệu 7 năm): chưa có spec để chia; chỉ lấy phần tối thiểu bắt buộc cho luồng lõi (E12, #98). LAB-4 G-05 CSV kế toán bỏ (S14) |
| SAKURA_DESIGN | E01, E02, E04, E05, E08, E10, E11, E13 | #2, #10, #13, #19, #22, #23, #56, #65, #73, #80, #122, #138, #140, #141, #161, #169–#181, #183 | EV4 / D7 CSV kế toán: ngoài phạm vi (S14). D4, D6 nhắc SCR-083, SCR-054 không được định nghĩa (S12). EV2 nhắc 失効間近: để mở (G-13) |
| SAKURA_DB (DB-SM-001) | E01, E03, E05, E07, E08, E10, E11, E12, E13 | #3–#13, #15, #16, #35, #46, #79, #95, #98, #102, #105, #123, #137, #147, #149, #162, #164–#167, #174, #181 | Câu hỏi Q-DB không chặn việc thì để mở; câu chặn việc có issue làm rõ (#123, #162, #167, #181) |
| DB-diff (bảng đối chiếu 67 dòng) | E01–E12 | #3–#11, #13–#15, #18, #23, #24, #33, #38–#41, #46, #53, #58, #59, #61, #67, #71, #82, #83, #87, #90, #94–#96, #98, #102, #106, #109, #111, #112, #125–#127, #137, #138, #147–#150, #161, #164, #165 | 34/34 dòng "Phải sửa" và 27/27 dòng "Nên sửa" có issue. 5 dòng "Chấp nhận" (dòng 57–61 của bảng) giữ như prototype nên không có issue; dòng 49 cũng "Chấp nhận" nhưng ghi chú trong #106 vì nằm trong logic chọn phiên bản |
| ADR-001 (kiến trúc, hạ tầng) | E01, E13 | #2, #169 | Đã phủ hết |
| ADR-002 (xác thực, MFA, phiên) | E02, E05 | #18–#25, #28, #30, #77 | Đã phủ hết |
| ADR-003 (phiên bản quy tắc) | E01, E08, E09 | #6, #12, #106, #128 | Q-DB-08 / Q-DB-17 (rollback có cần người thứ hai) để mở, làm theo ADR-003 (D2) |
| ADR-004 (相対 chặn, せり 保留) | E04 | #59 | Đã phủ hết |
| ADR-005 (tạm lưu offline) | E05 | #73, #74, #77 | Đã phủ hết |
| ADR-006 (sửa sau chốt ghi thêm) | E01 | #12 | Đã phủ hết; phần 訂正 nằm ở dòng correction bên dưới |
| ADR-007 (role) | E13 | #182 | Đã phủ hết |
| ADR-008 (RPC, thứ tự khóa) | E01, E03, E04, E05, E06, E13 | #2, #11, #14, #16, #33, #34, #41, #43, #53, #54, #61, #68, #82, #86, #170 | Thứ tự khóa sửa theo S2. `cancel_trade`, `request_correction` không có TECH → BM-53 ngắn viết trong #61, #82 |
| participant-qualification (TECH-SM-001, TECH-SM-002, SPEC-SM-001) | E03, E10 | #32–#35, #37, #38, #41–#43, #45–#51, #138 | Người nhận email khi đổi trạng thái tư cách (SPEC-SM-001 Q3) chưa chốt → làm theo giả định A10 (TECH-SM-001 §4.7), hỏi ở #181 (G-18) |
| trade (TECH-SM-003, TECH-SM-004, SPEC-SM-002, SPEC-SM-003) | E04, E12 | #53–#60, #63–#65, #164 | Đã phủ hết; bước tạo `payments` thêm theo S1 |
| delivery (TECH-SM-005, SPEC-SM-004) | E05 | #67–#71, #73, #75, #76, #78–#80 | Lối ra 保留 / 例外 chưa thiết kế → #79 viết thiết kế trước (S3), issue code tách sau |
| correction (TECH-SM-006, SPEC-SM-005) | E05, E06, E08 | #79, #82–#90, #92, #109 | Đã phủ hết |
| business-day-close (TECH-SM-007, SPEC-SM-006) | E06, E07 | #88, #94–#96, #98–#100 | Màn mở khóa SCR-062 ngoài phạm vi chi tiết (LAB-4 D8) → #98 chỉ làm API và phần tối thiểu |
| incentive (TECH-SM-008, SPEC-SM-007) | E08, E10, E12 | #103–#123, #139, #165–#167 | §5.3: RPT-07 và chuyển kế toán ngoài phạm vi; xuất kết quả thưởng chỉ có #122 (P2, chờ định dạng — G-20) |
| rule version (TECH-SM-009) | E09, E10 | #125–#135, #139 | SCR-083 không có trong TECH (S12) |
| api-list | E01–E09, E11, E13 | #14, #18–#20, #24–#26, #28, #33, #36, #38–#40, #44, #46, #50, #55, #57, #58, #60, #62, #67, #69, #71, #72, #82, #83, #89–#91, #94, #96–#98, #108, #111, #112, #125–#129, #131, #143–#145, #150, #154, #156–#162, #171, #172, #182 | §1 (API giữ nguyên như prototype) không thành issue; chỉ API mới hoặc đổi ở §2–§3 |
| error-codes | (theo issue dùng mã) | Mã lỗi nằm trong tiêu chí hoàn thành của issue dùng nó, ví dụ #108, #111, #112, #116, #128, #178 | Không có issue riêng cho bảng mã: tách ra thì không test được độc lập. Lệch `M_CMN_11` / `M_BDY_12` sửa theo S9 |
| common-spec | E11 | #144 | Phần còn lại là quy ước dùng chung, áp qua DoD và review chứ không thành việc riêng |
| wireframes (README + wireframe từng màn) | E02–E09, E11, E13 | #21, #26, #27, #29, #30, #47, #63, #64, #78, #92, #99, #113, #130, #143, #145, #146, #148, #150–#160, #182 | R-2: 13 màn có wireframe nhưng chưa có BM-51 → mỗi màn có issue viết BM-51 trước khi code. Màn R-1 không có wireframe nên không chia |

Ngoài bảng: #183 (E13-T12) lập kế hoạch kiểm thử và ánh xạ AC → test cho toàn bộ TECH-SM-001…009; #184 (E13-T13) gom các dòng sửa thiết kế từ `backlog/spec-gaps.md`.

## 3. Ràng buộc đặc biệt của đề (完納奨励金 phải tách task riêng)

Epic #101 (E08) có 22 việc, tổng 130 giờ quy ước (118 giờ ước trực tiếp), mang nhãn `special:kanno-shoreikin`. Mỗi quy tắc (hoặc cặp quy tắc dùng chung dữ liệu, như R1+R2) trong R1–R9 của TECH-SM-008 và mỗi bước của chốt hai bước là một việc riêng, có biến đầu vào ghi trong phần Ghi chú và tiêu chí hoàn thành bám test vector TV-xx.

| Ràng buộc | Issue | Vì sao tách |
|---|---|---|
| Bảng lưu: kết quả đã chốt, chênh lệch chuyển kỳ, đơn 確定申請 (chỉ ghi thêm, kỳ dạng YYYY-MM, mỗi kỳ một đơn đang chờ) | #102 (E08-T01) | Ràng buộc DB (CHECK, unique một phần, trigger) review riêng trước khi có logic; mọi việc sau đứng trên nó |
| R1 kỳ = tháng theo 業務日, R2 dùng giá trị hiệu lực sau 訂正. Biến: `period`, `business_date`, `status`, `v_trade_effective.amount` | #103 (E08-T02) | Sai ranh giới tháng hoặc dùng giá trị gốc là lỗi riêng, test bằng giao dịch ngày cuối tháng / ngày 1 tháng sau |
| R3 phân loại khoản trả: 期日内 / 期日超過 / 未入金 / 判定待ち, quá hạn = 0, không ân hạn. Biến: `paid_date`, `paid_amount`, `due_date`, `payment_type`, ngày hôm nay JST | #104 (E08-T03) | Điểm biên `paid_date = due_date` (TV-05) và trễ 1 ngày (TV-03); dính hai giả định A2, A3 nên cần chỗ sửa gọn khi khách trả lời |
| R4 căn cứ tính theo từng giao dịch, chặn trên bằng giá trị hiệu lực, tổng âm → 0. Biến: tiền trả trong hạn theo giao dịch, giá trị hiệu lực | #105 (E08-T04) | Chặn trên là chỗ DB mô tả thiếu (S10); TV-10, TV-11 bắt đúng lỗi này |
| R5 một kỳ một phiên bản (bản 承認済 ở ngày cuối kỳ), R6 chọn bậc 「以上」. Biến: ngày cuối kỳ, trạng thái và ngày hiệu lực phiên bản, `rate_tiers` | #106 (E08-T05) | Đổi quy tắc giữa kỳ (TV-12), bản chưa duyệt (TV-13), bản đã rollback (TV-14) là lỗi khác hẳn lỗi tính tiền; nối với E09 |
| R7 công thức làm tròn xuống trên số nguyên với hệ số 110/100, R8 tính lại bằng phiên bản cũ ra đúng số cũ; ghép `compute_incentive_rows` thành nguồn tính duy nhất. Biến: căn cứ, `rate_bp` | #107 (E08-T06) | Làm tròn và chỗ áp 110/100 là điểm khách còn hỏi (Q2, #123); so kết quả SQL với hàm TS của prototype |
| Xem trước 「計算」: không ghi gì; kỳ đã 確定 đọc số đã lưu; trả danh sách điều kiện chưa đạt | #108 (E08-T07) | Tách đường đọc khỏi đường ghi; bỏ kỳ mặc định cứng của prototype |
| Chênh lệch sau chốt (訂正承認 / 入金訂正) dùng phiên bản của kỳ gốc, gọi lại không cộng trùng. Biến: `trade_id`, `reason_type`, `correction_id` hoặc `payment_id`, người thao tác | #109 (E08-T08) | Chạy trong transaction của `decide_correction`, dính thứ tự khóa (S2, D1); TV-11, TV-15 |
| Kết chuyển 前期差額 vào kỳ đích: `carryover`, `payable`; người chỉ có chênh lệch vẫn có dòng | #110 (E08-T09) | Cách xử lý `payable` âm còn là giả định (A4); tách để đổi một chỗ khi khách trả lời Q-DB-06 |
| 確定申請: kiểm điều kiện theo đúng thứ tự, lưu ảnh chụp kết quả, báo người duyệt | #111 (E08-T10) | Bước 1 của chốt hai bước; role gửi đã đổi (S11) |
| 承認 / 却下: tính lại so với ảnh chụp, lệch thì đơn 無効; người duyệt ≠ người gửi; hai người duyệt cùng lúc chỉ một thành công | #112 (E08-T11) | Bước 2, có xử lý đồng thời (TV-16) và R9 (kỳ đã chốt không bị ghi đè) |
| Màn SCR-070 (issue cha) | #113 (E08-T12) | 18 giờ, vượt 16 → chia theo khối màn |
| Khối A–D: chọn kỳ, phiên bản và bậc, điều kiện ○/✕, bảng kết quả | #114 (E08-T12-S1) | Phần chỉ xem, làm được ngay khi có API xem trước |
| Khối E–F: chi tiết 前期差額, lịch sử 確定申請 | #115 (E08-T12-S2) | Phụ thuộc dữ liệu chênh lệch (#109, #110), không chặn khối xem |
| Khối G–I: nút theo trạng thái kỳ × role, hộp thoại gửi / duyệt / từ chối | #116 (E08-T12-S3) | Cần API của #111, #112; kiểm quyền ở giao diện tách khỏi phần hiển thị |
| Bộ test vector TV-01..TV-16 (issue cha) | #117 (E08-T13) | Chia theo nhóm test để đáp án viết độc lập với code |
| Fixture dữ liệu và bảng kết quả kỳ vọng | #118 (E08-T13-S1) | Đáp án do QA viết, BE chỉ review; không dùng dữ liệu thật |
| TV-01..TV-10: phần tính (R1–R7) | #119 (E08-T13-S2) | Chạy được sớm, ngay khi #107 xong; có bước đột biến tay (đổi ≤ thành <) để chứng minh test bắt lỗi |
| TV-11..TV-16: phiên bản, chênh lệch, đồng thời (R5, R8, R9) | #120 (E08-T13-S3) | Cần `decide_correction` thật và hai phiên duyệt song song, nên chờ E06 |
| Đối chiếu với test vector chính thức khi có Phụ lục C | #121 (E08-T14) | Bị chặn tới khi khách gửi; tách để không giữ #117 mở |
| Xuất CSV kết quả kỳ đã chốt | #122 (E08-T15) | Spec LAB-4 không thiết kế (G-20), P2, chờ PL chốt định dạng |
| Làm rõ với khách: trước / sau thuế, ai được thưởng, chỗ áp 110/100, `payable` âm, trả một phần | #123 (E08-T16) | Câu hỏi chặn công thức; để riêng cho PL theo dõi, không lẫn vào issue code |

## 4. Chỗ hở / mâu thuẫn trong spec LAB-4 phát hiện khi chia

Chi tiết từng dòng ở `backlog/spec-gaps.md`. G-01 có hai phần xử lý khác nhau nên tách hai dòng.

| # | Spec | Chỗ hở/mâu thuẫn | Xử lý | Issue |
|---|---|---|---|---|
| G-01a | DB-SM-001 §4.19; TECH-SM-003, TECH-SM-004 | DB bắt giao dịch 確定 có dòng `payments` 通常, nhưng không RPC chốt nào tạo | đã sửa thiết kế (PREMISE dòng S1) | #164 |
| G-01b | DB-SM-001 Q-DB-04 | Công thức `due_date` chưa có | giả định (PREMISE dòng A2) | #164, #167 |
| G-02 | PREMISE LAB-4 R-1; DB-diff dòng 47; TECH-SM-008 | Thưởng cần `paid_date` nhưng màn ghi tiền trả nằm ngoài phạm vi | đã sửa thiết kế (PREMISE dòng S6) | #163, #165, #166 |
| G-03 | TECH-SM-006 §4.4 No7; TECH-SM-008 R3 | Dòng 訂正差額 âm không bao giờ "được trả": hoặc chặn 確定申請, hoặc thổi phồng số quá hạn | giả định (PREMISE dòng A3) | #104, #167 |
| G-04 | ADR-008; TECH-SM-008 §4.4; TECH-SM-009 §4.4 | Khóa `incentive` lấy trong hàm đang giữ khóa chuỗi; hai hàm băm khác nhau | đã sửa thiết kế (PREMISE dòng S2) | #109, #87, #127 |
| G-05 | DB-SM-001 Q-DB-01; LAB-4 D14; API-TRD-02/03 | Không ai chuyển lô 下見済 → 公開, nên không bán được lô nào | giả định (PREMISE dòng A1) | #162, #149 |
| G-06 | TECH-SM-005 §5; SPEC-SM-004 §6; DB-SM-001 §4.16 | Header giao hàng vào 保留 / 例外 thì không có đường ra | đã sửa thiết kế (PREMISE dòng S3) | #79 |
| G-07 | DB-diff dòng 27; ADR-008 | `cancel_trade` không có TECH; hủy khi đã giao / đã trả chưa rõ | đã sửa thiết kế (PREMISE dòng S4) | #61, #164 |
| G-08 | ADR-008; API-TRD-07 | `request_correction` không có TECH | đã sửa thiết kế (PREMISE dòng S5) | #82 |
| G-09 | DESIGN §7; TECH-SM-009 §4.5; API-INC-18 | Role rollback phiên bản: `rule_admin` hay `recon_manager` | đã sửa thiết kế (PREMISE dòng S7) | #128, #184 |
| G-10 | DESIGN §10 D4, D6 | Nhắc SCR-083, SCR-054 không có ở đâu | đã sửa thiết kế (PREMISE dòng S12) | #184 |
| G-11 | TECH-SM-009 §5.4 | Q-DB-10 vẫn ghi là câu hỏi mở dù đã chốt | đã sửa thiết kế (PREMISE dòng S13) | #184 |
| G-12 | DB-SM-001 §4.22; DESIGN §8 N3 | `audit_logs` phân vùng theo tháng hay theo năm | đã sửa thiết kế (PREMISE dòng S8) | #10, #184 |
| G-13 | DESIGN §5 EV2; TECH-SM-001 §4.6 | EV2 nói có nhắc 失効間近, batch 失効 không gửi nhắc | để mở và vì sao: F-005 (nhắc trước hạn) chưa chia vào LAB-5, ghi vào DESIGN là phạm vi sau | — |
| G-14 | PREMISE LAB-4 G-05; DESIGN EV4, D7; LAB-4 D7 | CSV kế toán vẫn trong baseline dù D7 đã loại | đã sửa thiết kế (PREMISE dòng S14) | #184 |
| G-15 | DESIGN §9; error-codes | Kịch bản chờ `M_CMN_11`, trigger trả `M_BDY_12` | đã sửa thiết kế (PREMISE dòng S9) | #178, #184 |
| G-16 | TECH-SM-002 Q4 | Không có phiên bản quy tắc áp dụng thì chốt giao dịch thế nào | giả định (PREMISE dòng A5) | #42, #181 |
| G-17 | DB-SM-001 §4.20; TECH-SM-008 R4; LAB-4 D8 | Mô tả `base_amount` thiếu chặn trên | đã sửa thiết kế (PREMISE dòng S10) | #105, #184 |
| G-18 | SPEC-SM-001 Q3 | Ai nhận email khi đổi trạng thái tư cách | tạo issue làm rõ (#181); trong lúc chờ làm theo giả định A10 (PREMISE) | #181 |
| G-19 | DESIGN §11 Q15 | Chưa chọn dịch vụ gửi email | tạo issue làm rõ (#140) | #140 |
| G-20 | TECH-SM-008 §5.3 | Không thiết kế xuất kết quả thưởng dù 照合事務局 cần đối chiếu | để mở và vì sao: PL chưa chốt định dạng, không chặn luồng tính và chốt; đã có #122 mức P2 | #122 |
| G-21 | DB-SM-001 Q-DB-14; DESIGN Q8 | Ngưỡng khóa tạm khi đăng nhập sai chưa có | giả định (PREMISE dòng A6) | #23 |
| G-22 | DB-SM-001 §4.11, §4.14 | Số lượng là số nguyên, hàng theo kg có thể cần số lẻ | để mở và vì sao: chưa hỏi khách, đã đưa vào #181; đổi kiểu cột sau chỉ là một migration | #181 |
| G-23 | PREMISE LAB-4 (11:00 JST); DESIGN §8 N1 | Mốc 11:00 JST khác khung khả dụng 02:00–10:00 JST | giả định (PREMISE dòng A7) | #172, #184 |
| G-24 | SPEC-SM-007 §5; DESIGN §7 | Role gửi 確定申請: SPEC cho cả hai, DESIGN chỉ `recon` | đã sửa thiết kế (PREMISE dòng S11) | #111, #184 |
| G-25 | TECH-SM-008 §4.5; TECH-SM-009 §4.3 | "Thông báo trong app" không có chỗ hiển thị | giả định (PREMISE dòng A8) | #139 |
| G-26 | TECH-SM-004 (bảng đối chiếu) | Số dòng không theo thứ tự (dòng 11 đứng trước dòng 10) | đã sửa thiết kế (PREMISE dòng S15) | #184 |

Tổng: sửa thiết kế 15 dòng · giả định 7 · tạo issue làm rõ 2 · để mở 3.
