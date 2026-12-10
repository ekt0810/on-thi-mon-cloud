"""Các tình huống mới dùng dữ kiện giả định và dẫn trang PDF của lớp D23."""
from scene import Scene


elastic = [
    Scene("Trước giờ đăng ký, thuê bao nhiêu máy?", "Cloud_Lect01 · tr. 23, 25, 28–30  |  Số liệu giả định", "loads", (
        "Cổng đăng ký môn học mở ba giờ. Nếu giữ nguyên cấu hình cả buổi, bạn sẽ đặt bao nhiêu máy? Trong ví dụ này, tải trong từng giờ giữ ổn định. Một máy xử lý tối đa sáu mươi yêu cầu mỗi phút. Ta tạm bỏ qua thời gian khởi động và phần dự phòng.",
        "Giờ đầu chỉ có bốn mươi yêu cầu mỗi phút. Sang giờ thứ hai, có một trăm sáu mươi. Giờ cuối lại về bốn mươi. Đường ngang trên biểu đồ là khả năng của một máy. Trong giờ cao điểm, một máy còn thiếu một trăm yêu cầu mỗi phút. Nếu khách không bỏ cuộc, hàng đợi sẽ dài ra.",
        "Tính riêng từng giờ. Lấy tải chia cho sáu mươi rồi làm tròn lên. Bốn mươi cần một máy. Một trăm sáu mươi chia sáu mươi lớn hơn hai nên cần ba máy. Giờ cuối lại cần một. Cách tính này giả định các yêu cầu chia đều được và chưa có nút thắt khác.")),
    Scene("Hai phương án khác nhau bao nhiêu máy-giờ?", "Cloud_Lect01 · tr. 23  |  Cloud_Lect02 · tr. 7, 28", "account", (
        "Cách thứ nhất là giữ ba máy qua cả ba giờ để đủ cho đỉnh tải. Hãy đếm các ô máy đang thuê. Ba máy nhân ba giờ là chín máy giờ.",
        "Cách thứ hai là dùng một, rồi ba, rồi một máy. Cộng số ô trong từng cột, ta được năm máy giờ. Phần chênh là bốn máy giờ. Nếu đơn giá mỗi máy giờ như nhau và chỉ tính phần tính toán, ta tiết kiệm bốn phần chín so với phương án giữ ba máy, khoảng bốn mươi bốn phần trăm.",
        "Vì sao phải nói rõ giả thiết? Nếu máy mới cần thời gian sẵn sàng, tăng sau khi đỉnh đến có thể quá muộn. Nếu có phí lưu trữ, truyền dữ liệu và mức thuê tối thiểu, hóa đơn toàn hệ thống sẽ khác. Trong bài thi, ghi đơn vị máy giờ trước khi quy thành tiền.")),
    Scene("Một hình vẽ, hai câu hỏi về mô hình", "Cloud_Lect02 · tr. 36–43  |  Đề cương §1.2", "steps", (
        "Cô Hạnh sử dụng nguyên một phần mềm đăng ký có sẵn. Cô cấu hình học kỳ và danh sách môn. Ở góc nhìn của nhà trường, phần mềm hoàn chỉnh được cung cấp như dịch vụ. Đó là mô hình phần mềm như một dịch vụ.",
        "Khoa quyết định tự viết mã đăng ký. Nếu họ đưa mã lên một nền tảng đã quản lý môi trường chạy, đó là nền tảng như một dịch vụ. Nếu họ thuê máy ảo, tự cấu hình hệ điều hành và môi trường chạy, đó là hạ tầng như một dịch vụ. Hãy hỏi bên nào vận hành từng tầng.",
        "Bây giờ đổi câu hỏi. Hạ tầng dành riêng cho một tổ chức hay được nhà cung cấp chào cho nhiều khách hàng? Đó là cách xét mô hình triển khai. Việc sinh viên phải đăng nhập vào cổng không đủ để kết luận trường đang dùng đám mây riêng."),
        (("SaaS","Nhà trường dùng phần mềm hoàn chỉnh."),("PaaS / IaaS","Triển khai mã trên nền quản lý sẵn / tự quản hệ điều hành máy ảo."),("Kiểu triển khai","Xét đối tượng sử dụng hạ tầng."))),
    Scene("Bài mới: giờ cao điểm chỉ có 115 yêu cầu/phút", "Tự luyện · Đề cương §1.2, §1.4–1.5", "quiz", (
        "Thay dữ kiện. Hai giờ thấp điểm vẫn cần một máy mỗi giờ. Giờ cao điểm chỉ có một trăm mười lăm yêu cầu mỗi phút. Vẫn giả định mỗi máy xử lý sáu mươi và tải được chia đều. Phương án co giãn tối thiểu cần bao nhiêu máy giờ cả buổi? Hãy tính trước khi xem đáp án.",
        "Chọn A. Một trăm mười lăm chia sáu mươi gần bằng một phẩy chín hai, làm tròn lên thành hai máy cho giờ cao điểm. Cộng một, hai và một được bốn máy giờ. Sáu máy giờ là giữ hai máy qua cả ba giờ. Ba máy giờ sẽ thiếu công suất vào giờ thứ hai."),
        ("4 máy-giờ","6 máy-giờ","3 máy-giờ"),0,
        question="Hai giờ thấp điểm cần 1 máy mỗi giờ. Giờ còn lại có 115 yêu cầu/phút, mỗi máy xử lý 60. Cần bao nhiêu máy-giờ?")
]


grades = [
    Scene("Một bảng điểm, ba sự cố khác nhau", "Cloud_Lect04 · tr. 9–10, 36–37  |  Tình huống minh họa", "steps", (
        "Phòng đào tạo chuẩn bị công bố điểm. Trong tình huống đầu, một sinh viên đọc được bảng điểm của lớp khác. Giá trị điểm không đổi và trang vẫn mở bình thường. Thứ bị mất là tính bí mật. Dấu hiệu cần quan sát là ai có thể đọc dữ liệu của ai.",
        "Trong tình huống thứ hai, điểm của Minh từ bảy thành chín mà không có phê duyệt. Ở đây ta cần bảo vệ tính toàn vẹn. Nếu một bản ghi vẫn còn và mở rất nhanh nhưng giá trị sai, hệ thống vẫn thất bại.",
        "Tình huống thứ ba: đúng người, điểm vẫn đúng, nhưng cả lớp không thể xem kết quả trước hạn phúc khảo. Yêu cầu bị vi phạm là tính sẵn sàng. Ba câu hỏi tương ứng là ai được xem, dữ liệu có đúng, và người cần có dùng được đúng lúc hay không."),
        (("Bí mật","Một sinh viên đọc điểm của lớp khác."),("Toàn vẹn","Điểm 7 bị đổi thành 9 thiếu phê duyệt."),("Sẵn sàng","Lớp không mở được điểm trước hạn phúc khảo."))),
    Scene("Điền từng ô trong bảng quyền", "Cloud_Lect04 · tr. 10, 32–36  |  Chính sách minh họa", "permissions", (
        "Giả sử trường đã ban hành chính sách như sau. Sinh viên được xem đúng điểm của mình. Biết một người đã đăng nhập mới cho ta biết danh tính, còn hệ thống phải đối chiếu tài khoản với chủ sở hữu bản ghi trước khi hiển thị.",
        "Giảng viên phụ trách được xem và đề xuất sửa điểm thuộc lớp phụ trách. Đề xuất cần người có thẩm quyền duyệt trước khi công bố. Áp dụng bảng quyền cho từng hành động và đối tượng. Một nhãn giảng viên duy nhất còn thiếu điều kiện lớp nào.",
        "Tài khoản sao lưu chỉ làm công việc sao lưu được giao, trong phạm vi quy định, và không duyệt điểm. Để kiểm tra thiết kế, dùng các hồ sơ giả lập: sinh viên xem điểm của mình được, yêu cầu xem điểm lớp khác bị từ chối, và sao lưu tiếp tục hoạt động.")),
    Scene("Lúc nào bảng điểm ở dạng đọc được?", "Cloud_Lect04 · tr. 10, 36  |  Đề cương §4.2", "steps", (
        "Lần theo đường đi của một yêu cầu. Từ trình duyệt đến điểm kết thúc kết nối bảo mật, dữ liệu được bảo vệ trên đường truyền. Việc kiểm tra đúng máy chủ ở đầu kia là một phần của kết nối này.",
        "Tại ứng dụng được phép xử lý điểm, dữ liệu có thể xuất hiện dưới dạng đọc được. Quyền đọc bản ghi và cách quản lý nhật ký vẫn quan trọng. Nhật ký cần đủ để biết ai làm gì và khi nào, đồng thời hạn chế ghi thừa điểm hoặc thông tin riêng tư.",
        "Ở nơi lưu trữ, mã hóa có thể giảm rủi ro nếu bản sao thiết bị bị lộ. Cần bảo vệ quyền sử dụng khóa và có cách khôi phục khóa phù hợp. Nếu dịch vụ hợp lệ đọc được điểm nhưng cấp nhầm quyền xem, mã hóa ổ đĩa không tự sửa chính sách ấy."),
        (("Trên đường truyền","Trình duyệt ↔ điểm kết thúc kết nối bảo mật."),("Lúc xử lý","Kiểm quyền trên bản ghi, hạn chế dữ liệu nhạy cảm trong nhật ký."),("Khi lưu trữ","Quản lý quyền dùng khóa và khả năng khôi phục."))),
    Scene("Tự giải: khôi phục điểm nào mới đáng tin?", "Cloud_Lect04 · tr. 36–39, 44  |  Tự luyện §4.1–4.3", "quiz", (
        "Sau đợt nhập điểm, phòng đào tạo nghi một lô dữ liệu bị ghi sai. Có bản sao, nhật ký thay đổi và bảng điểm đã duyệt lưu riêng. Cách nào cung cấp bằng chứng tốt nhất trước khi cho sinh viên xem lại?",
        "Chọn C. Khôi phục vào vùng thử trước, xác định mốc phù hợp bằng nhật ký, đối chiếu bản ghi với bảng đã duyệt, kiểm thử quyền đọc, rồi mới quyết định dùng bản ấy. Việc giải mã thành công chỉ cho thấy có thể đọc. Mở nhanh chỉ đo một phần sẵn sàng. Cả hai chưa xác nhận điểm là đúng."),
        ("Chọn bản mở nhanh nhất.","Chọn bản giải mã được đầu tiên.","Khôi phục thử, đối chiếu nguồn đã duyệt và kiểm tra quyền."),2,
        question="Nghi bảng điểm bị ghi sai. Có bản sao, nhật ký và bảng đã duyệt. Làm gì trước khi mở lại cho sinh viên?")
]

EXTRA = {
    "co-gian":("Tính công suất và chi phí cho giờ đăng ký môn","CHƯƠNG 1  /  CO GIÃN",elastic),
    "bang-diem":("Bảo vệ bảng điểm từ lúc đăng nhập đến khi khôi phục","CHƯƠNG 4  /  BẢO MẬT",grades),
}
