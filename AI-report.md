# Báo cáo dùng AI — LAB-5

Công cụ: Claude Code (bộ skill Takumi) làm trợ lý chính, chia việc cho các agent con chạy song song. GitHub được điều khiển qua `gh` CLI, đăng nhập bằng tài khoản cá nhân. PL (người) giữ các quyết định: chốt chỗ hở spec, duyệt điểm mẫu, chọn quy tắc quy đổi giờ, kịch bản sprint giả lập.

## 1. Skill đã dùng và cách viết prompt cho từng việc

| Việc | Skill / agent | Cách viết prompt | Đầu ra |
|---|---|---|---|
| Chia backlog | Agent `general-purpose` theo brief viết riêng (không dùng skill có sẵn, vì cần bám spec BM-2-901 của LAB-4) | Brief nêu: đầu vào là bộ spec LAB-4; khuôn của một item (Mục tiêu / Phạm vi / Tham chiếu spec / Tiêu chí hoàn thành / DoD / Phụ thuộc / Ghi chú); mức chia (issue lá 3–16 giờ, quá 16 giờ hoặc tách tự nhiên được thì tạo sub-issue); yêu cầu 完納奨励金 tách theo từng bước tính R1–R9; mọi dòng DB-diff "Phải sửa" phải có issue; chỗ hở thì ghi vào `spec-gaps.md`, không tự đoán | `backlog.json` (184 item), `spec-gaps.md` (G-01..G-26), `spec-to-issue.md`. Agent sinh dữ liệu bằng script Python, kèm script kiểm 16 điều kiện (không có vòng phụ thuộc, đủ 34 dòng "Phải sửa", E08 ≥ 7 việc, không lọt chuỗi cấm…) |
| Đẩy lên GitHub | Script trong `tools/` do AI viết, PL duyệt trước khi chạy | Số issue được tính trước (thứ tự trong backlog + 1) để body trỏ `#số` ngay khi tạo; script dừng nếu GitHub trả số khác. Quan hệ cha – con dùng sub-issue gốc của GitHub | 184 issue, 171 liên kết sub-issue, Project public có 9 trường |
| Chấm SWP | `tkm:estimate-swp`, mức `medium`, nguồn là GitHub Project, `--no-push-kpi` | Làm đúng quy trình của skill: đọc Project qua `gh` (mỗi lệnh qua bộ kiểm `tool_policy.py`, chỉ cho phép đọc) → `selection.py` (158 việc lá, 26 container) → `orchestration.py` (5 nhóm) → 5 worker chấm song song theo một file luật chấm chung (thang Scope / Complexity, ma trận, từ vựng signature, quy tắc chống đếm hai lần) → kiểm hợp đồng → chọn 5 mẫu → PL duyệt → render HTML | `reports/estimate-swp-…-20261220.html`, tổng 621 SWP |
| Quy đổi giờ | Trợ lý chính tính, PL quyết | Yêu cầu AI so ước lượng giờ trực tiếp (làm trước khi chấm SWP) với SWP theo từng mức điểm, tìm phần cố định và hệ số. AI đề xuất 3,38 + 0,86 × SWP; PL làm tròn thành **3 + 1 × SWP** cho dễ áp tay | Giờ cho 158 việc lá, tổng 1.095 giờ |
| Agent ghi SWP lên Project | Script `tools/write_swp_and_hours_to_project.py` | Skill chấm điểm chỉ đọc, nên bước ghi tách riêng: lấy `finalSWP` từ payload đã kiểm của skill, tính giờ theo quy tắc, ghi trường `SWP` và `Giờ ước lượng` bằng GraphQL `updateProjectV2ItemFieldValue` (gộp 50 lệnh mỗi lần; lô nào bị GitHub từ chối thì giảm còn 20). Trước khi ghi, script so tổng SWP của 26 container với số skill đã tính; lệch là dừng | 368 lần ghi, không lệch |
| Báo cáo tiến độ | Script giả lập + agent viết báo cáo | PL định kịch bản Sprint 1 (việc nào xong ngày nào, việc nào bị chặn vì chờ khách). Script tính burndown, vẽ SVG, đưa trạng thái lên Project (đóng issue Done, chuyển việc dở sang Sprint 2). Agent viết `progress-report.md` từ file dữ liệu, mọi con số tính bằng script | `progress-report.md`, `progress/burndown-sprint1.svg` |
| Viết các file nộp | 2 agent `general-purpose` song song | Brief chép đúng mục và cột bắt buộc của đề; buộc mọi `#số` tính từ dữ liệu; cấm chép RFP, tên thật, tiền | `PREMISE.md`, `task-breakdown.md`, `estimate.md`, `progress-report.md` |

## 2. Cách review output của AI

| Bước | Ai review | Vấn đề phát hiện | Xử lý |
|---|---|---|---|
| Sau khi chia backlog | PL | Agent nêu 9 điểm không tự quyết được (thứ tự khóa khi tính thưởng, mốc lô 公開, cách tính hạn trả, dòng 訂正差額 âm, lối ra giao hàng 保留/例外, quy tắc hủy giao dịch, phạm vi thanh toán…) | PL chốt 13 quyết định L5-01..L5-13, chép vào issue liên quan (mục "Quyết định PL") và vào `PREMISE.md` |
| Script kiểm backlog | Máy | Chạy lại sau mỗi lần sửa; thử cài một chuỗi cấm để chắc script bắt được | 16/16 điều kiện đạt |
| Khi viết PREMISE / task-breakdown | Agent viết tài liệu | Body #110 vẫn ghi "payable có thể âm", trái L5-05; tiêu chí của #116 còn câu "recon_manager là người gửi", trái L5-13 | Sửa `backlog.json` và body 2 issue trên GitHub, thêm ghi chú quyết định PL |
| Kiểm hợp đồng của skill | Máy (`estimate_swp.py validate`) | 5 việc PL (làm rõ spec, hỏi khách) bị worker xếp discipline `Unknown` nhưng để độ tin cậy `medium`, sai luật của skill | Hạ xuống `low` theo đúng luật, không đổi trục điểm; ghi vào caveat của báo cáo |
| Duyệt điểm mẫu | PL | 5 mẫu skill chọn (nhỏ nhất, trung vị, lớn nhất, lệch xa, ít chắc nhất), mỗi mẫu 2 vòng: mức khó rồi số điểm | Giữ cả 5 → trạng thái `accepted`, không lan điều chỉnh sang issue khác |
| Quy tắc giờ | PL | So hai cách: giờ trực tiếp từng issue và quy ước theo SWP. 6 việc lệch quá 2 lần, trong đó #103, #105 của 完納奨励金 chỉ được 1 SWP | Giữ quy tắc chung, không sửa tay; đưa 2 việc này vào danh sách theo dõi và bảng rủi ro |
| Biểu đồ burndown | Trợ lý chính (render rồi xem ảnh) | Nhãn "Thực tế" và "Lý tưởng" đè lên đường | Dời nhãn, render lại |
| Review độc lập toàn bộ bài | Agent review riêng, không tham gia viết, kiểm bằng script với dữ liệu gốc và Project đang chạy | Số liệu khớp (215 tham chiếu `#số` đúng issue, 184/184 item có SWP, giờ, trạng thái). Phát hiện: (1) S1 tạo `payments` lúc chốt nhưng S4 chỉ cho hủy khi "chưa có thanh toán", tức không hủy được giao dịch nào; (2) `task-breakdown.md` trộn giờ ước trực tiếp và giờ quy ước; (3) Sprint 2 gán cho issue cha thay vì việc lá; (4) chế độ "Giờ" trong HTML dùng hệ số 1; (5) G-18 dùng giả định ngầm; (6) vài chỗ lệch nhỏ giữa các file | (1) Sửa S4 thành "chưa ghi ngày trả, hủy thì ghi dòng bù âm", sửa body #61 trên GitHub và thêm phụ thuộc #164; (2) ghi rõ hai cơ sở giờ; (3) chuyển Sprint xuống việc lá, bỏ ở issue cha; (4) thêm lưu ý trong `estimate.md`; (5) thêm giả định A10; (6) sửa cho thống nhất |

Sự cố kỹ thuật và cách xử lý:
- Mạng tới GitHub rớt giữa chừng khi gắn issue vào Project. Script lưu trạng thái từng bước nên chạy lại không bị trùng; thêm tự thử lại khi lỗi kết nối.
- GitHub từ chối một lô 50 lệnh GraphQL ("Resource limits exceeded"). Giảm còn 20 lệnh mỗi lô.
- Agent worker chuyên dụng của skill chấm điểm không có công cụ đọc file trong môi trường này. Dán toàn bộ dữ liệu vào prompt thì quá nặng (~90.000 ký tự), nên chuyển sang agent model Sonnet (đúng model của worker chuẩn), chỉ cho đọc 2 file (luật chấm, gói dữ liệu) và ghi 1 file kết quả. Chỗ lệch này có ghi trong caveat của báo cáo HTML.

## 3. Điều đặc biệt

**Làm tốt**
- Tính trước số issue nên body issue trỏ được `#số` của nhau ngay khi tạo, không phải sửa lần hai.
- Skill SWP chấm theo hai trục (Scope × Complexity) và tra ma trận cố định, nên cùng một mô tả cho cùng một điểm. PL chỉ duyệt 5 mẫu thay vì 158 issue.
- Mọi con số trong file nộp đều tính bằng script từ dữ liệu, không gõ tay. Container trên Project khớp đúng tổng skill tính.
- Tách bước "ghi lên Project" ra khỏi skill chấm điểm (vốn chỉ đọc): dễ kiểm và dễ chạy lại.

**Cần cải thiện khi làm thật**
- SWP của AI nén khoảng cách: việc 1 SWP cần trung vị 4,5 giờ, việc 6 SWP chỉ 8 giờ. Logic nghiệp vụ nhiều biến (#103, #105) bị chấm thấp vì mỗi issue nhìn riêng thì nhỏ. Làm thật nên cho skill thêm ngữ cảnh (spec TECH-SM-008, test vector) qua bước hỏi chuyên gia, và chọn mẫu duyệt theo từng epic rủi ro, không chỉ 5 mẫu toàn backlog.
- Hệ số 3 + 1 × SWP được khớp từ ước lượng trực tiếp của chính AI, chưa có giờ thực tế của đội. Sau 2–3 sprint thật nên khớp lại bằng "Giờ thực tế".
- Câu hỏi cho khách là đường găng thật (chuỗi #162 → #7 → #15 → #118 trong Sprint 1). AI tách được issue làm rõ nhưng không rút ngắn được thời gian chờ khách; PL cần ký giả định có thời hạn sớm hơn.
- Đăng nhập `gh` bằng mã thiết bị: hai lần hết hạn vì không nhấn Enter ở terminal trước khi nhập mã trên trình duyệt.
