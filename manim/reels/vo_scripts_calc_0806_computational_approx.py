"""Lời dẫn tiếng Việt cho reel calc_0806_computational_approx.py."""

SEGMENTS = [
    (0.40, 4.80, "Một công thức toán học đúng tuyệt đối trên giấy vẫn có thể cho ra kết quả sai hoàn toàn khi chạy trên máy tính! Tại sao vậy?"),
    (5.00, 10.50, "Phần một: triệt tiêu thảm họa với số dấu phẩy động."),
    (11.00, 36.00, "Máy tính lưu số thực bằng sáu mươi bốn bit theo chuẩn IEEE, chỉ giữ khoảng mười sáu chữ số có nghĩa. Nếu tính căn x bình cộng một rồi trừ x khi x lớn, hai số gần bằng nhau triệt tiêu hết chữ số đầu khiến sai số vọt lên một trăm phần trăm. Chỉ cần nhân liên hợp là hết sạch!"),
    (38.00, 43.50, "Phần hai: cuộc đối đầu giữa sai số chặt cụt và sai số làm tròn."),
    (44.00, 70.00, "Khi tính đạo hàm số bằng hiệu chia h, ta nghĩ h càng nhỏ càng chính xác. Thực tế sai số chặt cụt giảm theo h, nhưng sai số làm tròn tỷ lệ nghịch với h lại bùng nổ khi h quá bé. Đường cong chữ U chỉ ra bước tối ưu là căn của epsilon, cỡ mười mũ trừ tám!"),
    (73.00, 78.50, "Phần ba: sơ đồ Horner tính đa thức cực nhanh."),
    (79.00, 106.00, "Thay vì tính từng lũy thừa x bình, x lập tốn bậc n bình phép nhân, sơ đồ Horner lồng các dấu ngoặc từ trong ra ngoài. Số phép nhân giảm xuống chỉ còn đúng n phép, vừa tăng tốc gấp bội vừa giảm sai số làm tròn!"),
    (109.00, 114.50, "Phần bốn: thu gọn miền trước khi dùng chuỗi Taylor."),
    (115.00, 142.00, "Không thư viện toán học nào thay x bằng một trăm vào chuỗi Taylor cả! Với e mũ x, máy tách x thành k nhân len hai cộng phần dư r nhỏ hơn không phẩy ba lăm, rồi mới chạy Taylor cho e mũ r. Chỉ bảy số hạng là đủ chính xác tuyệt đối!"),
    (145.00, 150.50, "Phần năm: ứng dụng trong trí tuệ nhân tạo và đồ họa."),
    (151.00, 178.00, "Khi huấn luyện AI bằng số mười sáu bit FP16, hiện tượng mất dấu ở gradient nhỏ phải xử lý bằng kỹ thuật nhân thang. Từ game 3D đến mô phỏng tên lửa, hiểu sai số số học giúp phần mềm chạy vừa nhanh vừa chuẩn xác!"),
]
