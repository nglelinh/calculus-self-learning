"""Lời dẫn tiếng Việt cho reel calc_1105_backprop_chain_rule.py."""

SEGMENTS = [
    (0.40, 4.80, "Một mạng nơ-ron có hàng trăm triệu tham số. Làm thế nào máy tính tính được đạo hàm riêng cho tất cả chúng chỉ trong tích tắc?"),
    (5.00, 10.50, "Phần một: vì sao không thể tính từng đạo hàm riêng lẻ."),
    (11.00, 36.00, "Nếu tính gradient cho một trăm triệu trọng số bằng cách nhích từng trọng số một, ta phải chạy xuôi mạng một trăm triệu lần cho mỗi bước học! Thuật toán lan truyền ngược giải quyết triệt để vấn đề này chỉ bằng đúng một lượt xuôi và một lượt ngược!"),
    (38.00, 43.50, "Phần hai: lượt xuôi trên đồ thị tính toán."),
    (44.00, 70.00, "Trong lượt xuôi từ trái sang phải, biểu thức phức tạp được tách thành từng phép toán sơ cấp như nhân, cộng và hàm kích hoạt. Mọi giá trị trung gian đều được lưu lại trong bộ nhớ để chuẩn bị cho lượt quay về!"),
    (73.00, 78.50, "Phần ba: lượt ngược áp dụng quy tắc chuỗi."),
    (79.00, 106.00, "Bắt đầu từ hàm mất mát L ở cuối với đạo hàm bằng một, tín hiệu gradient truyền ngược từ phải sang trái. Mỗi nút chỉ việc lấy gradient nhận từ phía sau nhân với đạo hàm cục bộ của chính nó, đúng hệt quy tắc chuỗi hàm hợp!"),
    (109.00, 114.50, "Phần bốn: tính tay một ví dụ cụ thể."),
    (115.00, 142.00, "Với L bằng mở ngoặc w x cộng b trừ y đóng ngoặc bình phương, lượt xuôi ra sai số e bằng hai và L bằng bốn. Lượt ngược đẩy về đạo hàm theo e là bốn, nhân với x bằng hai ra ngay đạo hàm theo w bằng tám và theo b bằng bốn!"),
    (145.00, 150.50, "Phần năm: ứng dụng trong kiểm tra gradient và trí tuệ nhân tạo."),
    (151.00, 178.00, "Khi tự cài đặt lan truyền ngược, kỹ sư luôn kiểm chứng lại bằng sai phân trung tâm. Còn các thư viện như PyTorch hay JAX đều tự động hóa hoàn toàn quy tắc chuỗi ngược này để huấn luyện mọi mô hình AI hiện đại!"),
]
