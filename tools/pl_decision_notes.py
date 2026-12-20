"""PL decisions L5-01..L5-13 (pl-decisions-lab5.md) attached to the issues they affect."""

_D = {
    "L5-01": "L5-01 (G-04): thêm advisory(incentive) vào CUỐI thứ tự khóa ADR-008: buyer → lots → trades → delivery_headers → corrections → business_days → incentive. Thống nhất một hàm băm (hashtextextended).",
    "L5-02": "L5-02 (G-05, giả định chờ khách xác nhận): lưu đánh giá = 下見済; 評価担当 bấm 「公開」 thì lô chuyển 公開. Map lô cũ: 評価済/取引中 → 公開, 取引完了 → 確定.",
    "L5-03": "L5-03 (G-01, giả định): due_date = 業務日 giao dịch + payment_due_days (tham số phiên bản quy tắc, mặc định 7); rơi vào ngày nghỉ chợ thì lùi sang 業務日 kế tiếp.",
    "L5-04": "L5-04 (G-03, giả định): dòng 訂正差額 âm ghi thành payments âm, không tính quá hạn, cộng vào căn cứ kỳ ghi sổ, không chặn 確定申請.",
    "L5-05": "L5-05: giữ issue làm rõ này; trong lúc chờ, chạy theo G-02 của LAB-4, payable âm → 0 và chuyển phần âm sang kỳ sau.",
    "L5-06": "L5-06 (G-06): 保留 → 引渡し中 khi tư cách người mua hợp lệ lại; 例外 → 引渡し中 (sửa số) hoặc 完了 (chấp nhận chênh), lý do bắt buộc, ghi audit.",
    "L5-07": "L5-07 (G-07): chỉ hủy giao dịch 確定 khi chưa có giao hàng và chưa có thanh toán; còn lại đi 訂正.",
    "L5-08": "L5-08: chấp nhận phạm vi E12 tối thiểu (API ghi/sửa thanh toán + màn danh sách đơn giản); SCR-063 đầy đủ vẫn ở R-1.",
    "L5-09": "L5-09 (G-09): rollback phiên bản quy tắc do recon_manager làm (theo TECH-SM-009 / ADR-003).",
    "L5-10": "L5-10 (G-12): audit_logs phân vùng theo tháng.",
    "L5-11": "L5-11 (G-15): ghi vào ngày đã khóa trả M_BDY_12 (câu chữ trùng M_CMN_11).",
    "L5-12": "L5-12 (G-17): sửa mô tả base_amount theo R4 (chặn trên bằng giá trị hiệu lực của từng giao dịch).",
    "L5-13": "L5-13 (G-24): recon gửi 確定申請, recon_manager duyệt; người duyệt phải khác người gửi.",
}

_MAP = {
    "E08-T08": ["L5-01"], "E06-T02-S4": ["L5-01"], "E09-T03": ["L5-01"], "E01-T13": ["L5-01"],
    "E11-T20": ["L5-02"], "E11-T07": ["L5-02"], "E01-T06": ["L5-02"],
    "E12-T01": ["L5-03"], "E12-T04": ["L5-03", "L5-04"], "E08-T03": ["L5-04"],
    "E08-T16": ["L5-05"], "E05-T06": ["L5-06"], "E04-T06": ["L5-07"], "E12": ["L5-08"],
    "E09-T04": ["L5-09"], "E01-T09": ["L5-10"], "E13-T07": ["L5-11"], "E08-T04": ["L5-12"],
    "E08-T10": ["L5-13"], "E08-T09": ["L5-05"], "E08-T12-S3": ["L5-13"],
    "E13-T13": ["L5-09", "L5-10", "L5-11", "L5-12", "L5-13"],
}

PL_NOTES = {k: [_D[d] for d in v] for k, v in _MAP.items()}
