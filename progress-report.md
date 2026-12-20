# Báo cáo tiến độ — Sprint 1

> **Số liệu tiến độ trong báo cáo này là giả lập cho bài tập.** Đội 5 người là tên giả định (Minh PL, Bình BE, Chi BE, Dũng FE, Giang QA). Backlog, SWP và giờ ước lượng là số thật của `estimate.md`; trạng thái, ngày xong và giờ thực tế là số dựng ra để luyện cách báo cáo.

| Mục | Giá trị |
|---|---|
| Iteration trên Project | **Sprint 1** |
| Thời gian (giả lập) | 2026-12-07 → 2026-12-18, 10 ngày làm việc |
| Cam kết | 33 việc, 133 SWP, 232 giờ theo quy ước 3 + 1 × SWP |
| Kết quả | 22 việc Done, 87/133 SWP (65%) |

**Mục tiêu sprint:**

1. Schema đích (DB-SM-001) và khung RPC chạy được trên staging; CI chạy integration test trên PostgreSQL thật.
2. Viết xong spec còn thiếu của màn phụ trợ và màn phiên bản quy tắc, để FE không bị chặn ở Sprint 2.
3. Gửi khách các câu hỏi đang chặn luồng lõi (lô 公開, công thức thưởng, 支払期日, lối ra 保留 / 例外 của giao hàng), câu nào chưa có trả lời thì PL ký giả định.

## 1. Trạng thái

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 22 | 87 | #181 (E13-T10), #2 (E01-T01), #30 (E02-T06), #3 (E01-T02), #27 (E02-T05-S1), #169 (E13-T01), #183 (E13-T12), #10 (E01-T09), #140 (E10-T04), #170 (E13-T02), #4 (E01-T03), #146 (E11-T04), #5 (E01-T04), #79 (E05-T06), #153 (E11-T11), #14 (E01-T13), #6 (E01-T05), #8 (E01-T07), #74 (E05-T04-S1), #179 (E13-T08), #182 (E13-T11), #11 (E01-T10). Mục tiêu 1 đạt phần lớn: khung migration, khung RPC, CI, staging và 7 migration bảng / trigger của E01. Mục tiêu 2 xong 4/5 issue spec của FE. Mục tiêu 3: câu hỏi đã gửi khách ở #181, lối ra 保留 / 例外 chốt ở #79 |
| In Review | 3 | 16 | #9 (E01-T08), #16 (E01-T15), #130 (E09-T06). #9 (E01-T08) đã tiêu 14 giờ so với 9 giờ ước; #130 (E09-T06) chờ PL review spec; #16 (E01-T15) chờ review test ràng buộc |
| In Progress | 2 | 7 | #12 (E01-T11), #75 (E05-T04-S2). #12 (E01-T11) cần #9 (E01-T08) qua review mới chốt được view; #75 (E05-T04-S2) làm sau service worker |
| Blocked | 4 | 14 | #7 (E01-T06), #123 (E08-T16), #162 (E11-T20), #167 (E12-T04). Cả bốn chờ khách trả lời. Q-DB-01 (lô 下見済 → 公開) chặn #162 và kéo theo #7: bảng đã tạo xong (đủ để #8 chạy), chỉ còn phần ánh xạ trạng thái lô cũ. Q2 (công thức thưởng) chặn #123; Q-DB-04 (支払期日) chặn #167 |
| Todo | 2 | 9 | #15 (E01-T14), #118 (E08-T13-S1). #15 (E01-T14) cần #12 xong và cần ánh xạ trạng thái lô của #7; #118 (E08-T13-S1) cần seed của #15 |
| **Tổng** | **33** | **133** | Done 87 SWP, còn 46 SWP chuyển Sprint 2 |

Bảng chỉ đếm việc lá của Sprint 1. Trên Project, epic và issue cha nhận trạng thái theo con (con có việc đang làm thì là In Progress), nên số In Progress ở đó lớn hơn. Việc dở đã chuyển sang Sprint 2, nên lọc Sprint 1 trên Project chỉ còn 22 việc Done.

Theo người. Giờ kế hoạch là giờ quy ước của các issue được giao; giờ thực tế là giờ đã ghi vào trường `Giờ thực tế`. Việc chưa bắt đầu ghi 0 giờ, nên tổng thực tế thấp hơn kế hoạch không có nghĩa là làm nhanh: cột cuối so riêng các việc đã Done.

| Người | Số issue | Giờ kế hoạch | Giờ thực tế đã ghi | Việc Done: kế hoạch → thực tế | Ghi chú |
|---|---|---|---|---|---|
| Minh (PL) | 7 | 42 | 34 | 4 việc: 25 → 27 | Ba việc làm rõ bị chặn vì chờ khách; đã ghi 2–3 giờ mỗi việc cho phần soạn câu hỏi |
| Bình (BE) | 8 | 61 | 48 | 5 việc: 36 → 36 | Việc Done đúng giờ; #7 (E01-T06) bị chặn, #15 (E01-T14) chưa bắt đầu |
| Chi (BE) | 7 | 56 | 67 | 6 việc: 47 → 53 | Vượt ở #14 (E01-T13) (+4), #11 (E01-T10) (+2) và #9 (E01-T08) đang review (+5) |
| Dũng (FE) | 7 | 40 | 39 | 5 việc: 28 → 28 | Đúng giờ; còn #130 (E09-T06) chờ review, #75 (E05-T04-S2) đang làm |
| Giang (QA) | 4 | 33 | 26 | 2 việc: 17 → 19 | #182 (E13-T11) vượt 2 giờ; #118 (E08-T13-S1) chưa bắt đầu vì chờ seed |
| **Tổng** | **33** | **232** | **214** | 22 việc: 153 → 163 | |

## 2. Burndown

![Burndown Sprint 1](progress/burndown-sprint1.svg)

| Ngày | Lý tưởng | Thực tế còn lại | Done trong ngày (issue) |
|---|---|---|---|
| Bắt đầu | 133 | 133 | — |
| T2 07/12 | 119,7 | 130 | #181 (E13-T10) 3 SWP |
| T3 08/12 | 106,4 | 122 | #2 (E01-T01) 5 SWP, #30 (E02-T06) 3 SWP |
| T4 09/12 | 93,1 | 107 | #169 (E13-T01) 5 SWP, #3 (E01-T02) 4 SWP, #27 (E02-T05-S1) 1 SWP, #183 (E13-T12) 5 SWP |
| T5 10/12 | 79,8 | 97 | #10 (E01-T09) 4 SWP, #170 (E13-T02) 3 SWP, #140 (E10-T04) 3 SWP |
| T6 11/12 | 66,5 | 89 | #4 (E01-T03) 4 SWP, #146 (E11-T04) 4 SWP |
| T2 14/12 | 53,2 | 80 | #5 (E01-T04) 3 SWP, #153 (E11-T11) 3 SWP, #79 (E05-T06) 3 SWP |
| T3 15/12 | 39,9 | 74 | #14 (E01-T13) 6 SWP |
| T4 16/12 | 26,6 | 64 | #8 (E01-T07) 5 SWP, #6 (E01-T05) 5 SWP |
| T5 17/12 | 13,3 | 52 | #74 (E05-T04-S1) 2 SWP, #182 (E13-T11) 6 SWP, #179 (E13-T08) 4 SWP |
| T6 18/12 | 0 | 46 | #11 (E01-T10) 6 SWP |

**Chỗ thực tế lệch kế hoạch:**

- **Ngày 1–2 chậm.** #2 (E01-T01) (khung migration) là cổng của mọi việc DB, xong cuối ngày 2 đúng kế hoạch, nhưng cả hai BE chỉ bắt đầu việc DB từ ngày 3. Hai ngày đầu chỉ giảm 11 SWP so với 26,6 của đường lý tưởng.
- **Khung RPC trễ 2 ngày.** #14 (E01-T13) xong ngày 7 thay vì ngày 5, tốn 13 giờ so với 9 giờ ước. Phần đội vượt là chốt cách trả kết quả có cấu trúc và ghi audit trong cùng transaction, dùng chung cho mọi RPC sau này.
- **Migration giao hàng và sửa sau chốt còn ở review.** #9 (E01-T08) đã tốn 14 giờ so với 9 giờ ước, chưa qua review nên chưa tính Done.
- **Một chuỗi bị chặn vì chờ khách trả lời Q-DB-01:** #162 (E11-T20) bị chặn → #7 (E01-T06) bị chặn → #15 (E01-T14) (seed) chưa bắt đầu → #118 (E08-T13-S1) (fixture thưởng) chưa bắt đầu.
- **Hai việc làm rõ khác cũng bị chặn vì chờ khách:** #123 (E08-T16) (Q2) và #167 (E12-T04) (Q-DB-04).
- Khoảng cách với đường lý tưởng lớn nhất ở ngày 10 (46 SWP); ngày cuối chỉ thêm #11 (E01-T10).

**Kết quả:** Done 87/133 SWP (65%). Còn 46 SWP (11 việc) chuyển sang Sprint 2; mọi việc chưa xong của Sprint 1 đã được đổi `Sprint` = Sprint 2 trên Project.

## 3. Rủi ro trễ lịch

Mốc: sprint 2 tuần từ 2026-12-07, kế hoạch 6 sprint. Sprint 2 kết thúc 2027-01-01, Sprint 3 kết thúc 2027-01-15, Sprint 6 kết thúc 2027-02-26.

| Rủi ro | Issue | Ảnh hưởng mốc nào | Hành động | Ai, khi nào |
|---|---|---|---|---|
| Khách chậm trả lời Q-DB-01 (ai, lúc nào chuyển lô 下見済 → 公開) | #162 (E11-T20) → #7 (E01-T06) → #15 (E01-T14) → #118 (E08-T13-S1) | Bắt đầu luồng giao dịch E03 / E04 ở Sprint 2: giao dịch chỉ nhận lô 公開, cần ánh xạ trạng thái lô của #7 (bảng lots đã có) | Đặt hạn trả lời. Quá hạn thì PL ký giả định A1 (L5-02) và Bình làm tiếp #7 theo A1; khách chọn khác thì chỉ sửa ánh xạ trạng thái và nút 「公開」, không thêm issue | Minh nhắc khách 21/12, quá 22/12 thì ký A1; Bình gỡ #7 trước 23/12 |
| Khách chậm trả lời Q2 (công thức thưởng) và Q-DB-04 (支払期日) | #123 (E08-T16), #167 (E12-T04); kéo theo #106, #107, #110, #121, #164 | E08 ở Sprint 2–3 (cuối Sprint 3, 2027-01-15: TV-01..TV-16 xanh); tạo `payments` khi chốt giao dịch (#164) | Sprint 2 chỉ làm bảng E08 và R1–R4 (#102–#105), dựa trên giả định A2 với hàm hạn trả tách riêng. Dời #106, #107 (R5–R8, có hệ số 110/100 đang hỏi) sang Sprint 3. Gửi lại câu hỏi kèm ví dụ số để khách trả lời nhanh | Minh gửi lại 21/12, xin trả lời trước 2027-01-04 |
| BE quá tải: việc chuyển sang cộng kế hoạch Sprint 2 vượt xa tốc độ của đội (velocity) | 11 việc chuyển sang (46 SWP) + 31 việc lá đã xếp Sprint 2 (16 issue + 15 sub-issue, 105 SWP) | Cuối Sprint 2 (2027-01-01) và mốc phát hành cuối Sprint 6 (2027-02-26): còn 534 SWP, 5 sprint × 87 = 435, thiếu 99 SWP; giữ velocity này thì cần thêm 6,1 sprint, tức xong trong Sprint 8 (kết thúc 2027-03-26) | Sprint 2 đang là 151 SWP (174% velocity 87); giờ BE 200 so với năng lực 120 giờ, mà 01/01 lại là ngày nghỉ. Cắt cam kết còn 97 SWP (việc chuyển sang + E03-T01..T07 + E08-T01..T04, giờ BE ≈ 122). Vẫn vượt khoảng 14 giờ so với 108 giờ BE thực có (01/01 nghỉ): Minh (PL còn trống năng lực) nhận viết integration test cho RPC của E03; dời #13 (E01-T12), #53 (E04-T01), #57 (E04-T02), #62 (E04-T07), #94 (E07-T01), #95 (E07-T02), #18 (E02-T01), #106 (E08-T05), #107 (E08-T06) sang Sprint 3. Báo PM rủi ro mốc Sprint 6: thêm 1 BE từ Sprint 3 hoặc thỏa thuận lùi việc P1 | Minh chốt ở họp kế hoạch 21/12, báo PM trước 23/12 |
| Seed và fixture trễ thì QA không có dữ liệu chạy test vector | #15 (E01-T14), #118 (E08-T13-S1) (cả hai Todo) | Test TV-01..TV-16 (#119, #120) ở Sprint 3, là tiêu chí nghiệm thu tạm của E08 | Giang làm fixture #118 trên schema đã có (trades, payments ở #8 đã Done), không chờ seed. Bình làm #15 ngay sau khi gỡ #7 | Giang xong fixture 24/12; Bình xong #15 trước 30/12 |
| E08 bị ước thấp: hai quy tắc tiền thưởng chỉ được 1 SWP | #103 (E08-T02), #105 (E08-T04): 4 giờ theo quy ước, ước trực tiếp 6 giờ | E08 ở Sprint 2–3 | Giữ quy tắc giờ, ghi giờ thực tế từng ngày. Một trong hai việc vượt 6 giờ thì chấm lại #106–#112 trước họp kế hoạch Sprint 3 | Chi làm E08; Minh xem giờ ở họp 30/12 |
| Thứ tự khóa L5-01 (S2, D1) chưa chắc đã nằm trong khung RPC | #14 (E01-T13) (Done); dùng ở #109, #87, #127 | Các RPC của E06 / E08 / E09 từ Sprint 3; sai thứ tự khóa thì có lúc 訂正 và chênh lệch thưởng chờ nhau | Rà lại #14: helper lấy khóa theo thứ tự toàn cục, chỉ dùng `hashtextextended`; thêm test hai phiên lấy khóa ngược chiều. Thiếu thì mở issue bổ sung trước khi code E06 | Chi rà 22/12; Giang viết test trước 24/12 |
| Môi trường và CI chậm dần khi số RPC tăng; staging chưa có giám sát và diễn tập khôi phục | #170 (E13-T02), #169 (E13-T01) (Done); #172 (E13-T04), #177 (E13-T06) chưa làm | E2E #178 trên staging và nghiệm thu ở Sprint 5–6 | Đo thời gian CI mỗi tuần, quá 10 phút thì tách chạy song song; chỉ deploy staging từ nhánh chính; xếp #172, #177 vào Sprint 3 | Chi đo lần đầu 28/12; Minh xếp lịch ở họp kế hoạch Sprint 3 |

Velocity 87 SWP lấy từ một sprint có hai ngày đầu chậm vì chờ khung migration, nên có thể còn tăng; sau Sprint 2 tôi tính lại dự báo mốc Sprint 6 bằng trung bình hai sprint.
