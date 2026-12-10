"""Bốn video bài tập ứng dụng. Các con số đều là giả định dạy học."""
from dataclasses import dataclass

@dataclass
class Board:
    title: str
    source: str
    rows: list
    speech: list
    kind: str = "board"
    correct: int = 0


chapters = [
    ("Chọn mô hình và kiểm tra liên điều hành", [
        Board("Trường tự viết cổng tuyển sinh", "Đề cương §1.2 · Cloud_Lect02 tr. 35–45", [
            ("Trường giữ mã nguồn","Mã xét tuyển do trường tự viết và cập nhật."),
            ("Nhà cung cấp lo nền chạy","Nhà cung cấp vá hệ điều hành và vận hành runtime."),
            ("Kết luận • PaaS","Tách quyết định mô hình dịch vụ khỏi kiểu triển khai.")
        ],["Giả sử bạn được giao xây cổng tuyển sinh. Trường tự viết chương trình xét tuyển và thay quy tắc điểm hằng năm. Bạn cần xác định trước phần việc nào trường muốn giữ.",
           "Trường không muốn trực đêm để vá hệ điều hành. Nhà cung cấp nhận quản lý hệ điều hành và môi trường chạy, còn nhóm trường đưa mã của mình lên.",
           "Đó là nền tảng dưới dạng dịch vụ. Khi viết bài, hãy viện dẫn ranh giới quản lý vừa xác định. Còn câu hỏi về công cộng hay riêng cần thêm thông tin về hạ tầng phục vụ ai."]),
        Board("Hồ sơ nhận đủ nhưng xếp sai thứ tự", "Đề cương §1.3 · Ví dụ giả định", [
            ("Hệ A gửi","điểm = 8   •   thang tối đa = 10"),
            ("Hệ B đang hiểu","8 trên 100   →   sai ý nghĩa"),
            ("Sau quy đổi","8 / 10 × 100 = 80   →   80 trên 100")
        ],["Hệ mới gửi hồ sơ của An, điểm tám trên mười, sang hệ cũ. Gói tin đến nơi nguyên vẹn. Vì sao An có thể bị xếp sai thứ tự?",
           "Hệ cũ đọc được trường điểm, nhưng mặc định mọi con số đều trên thang một trăm. Nó ghi tám trên một trăm. Vấn đề nằm ở ý nghĩa của dữ liệu trao đổi.",
           "Hai bên cần thống nhất thang điểm và quy tắc làm tròn. Với dữ kiện này, tám chia mười rồi nhân một trăm bằng tám mươi. Dùng hồ sơ mẫu để kiểm tra đầu vào lẫn đầu ra."]),
        Board("Một phép thử nào đủ sức phát hiện lỗi?", "Câu tự luyện · Đề cương §1.3", [
            ("A","Chỉ kiểm tra tệp mở được"),("B","Gửi 8/10, kiểm tra hệ nhận lưu 80/100"),("C","Đếm số máy chủ trong trung tâm dữ liệu")
        ],["Nếu chỉ được chọn một phép thử cho lỗi sai thang điểm, bạn chọn phép nào? Hãy chọn trước khi lời giải xuất hiện.",
           "Chọn phương án B. Tệp mở được chỉ chứng minh cú pháp đọc được. Muốn kiểm tra ý nghĩa, phải có đầu vào cụ thể và kết quả mong đợi tại hệ nhận."],"quiz",1),
    ]),
    ("Tính thời gian và nhận ra lỗi từng phần", [
        Board("Bốn lõi có làm nhanh gấp bốn?", "Đề cương §2.2 · Ví dụ tính lý tưởng", [
            ("Một lõi","2 phút chuẩn bị + 12 phút xử lý = 14 phút"),
            ("Bốn lõi","2 + 12 / 4 = 5 phút"),
            ("Hệ số tăng tốc","14 / 5 = 2,8 lần")
        ],["Trên một lõi, một bộ ảnh cần hai phút chuẩn bị và mười hai phút xử lý. Chỉ phần xử lý có thể chia đều. Hãy dự đoán thời gian khi dùng bốn lõi.",
           "Mười hai phút xử lý chia cho bốn còn ba phút. Hai phút chuẩn bị vẫn nối tiếp. Cộng lại là năm phút trong điều kiện lý tưởng.",
           "Hệ số tăng tốc là mười bốn chia năm, bằng hai phẩy tám lần. Nếu phải chờ ghép ảnh hoặc chuyển dữ liệu, kết quả thực tế có thể kém hơn."]),
        Board("Máy chủ đã ghi, trình duyệt còn chờ", "Đề cương §2.1 và §2.3 · Tình huống phân tán", [
            ("Lần thứ nhất","Máy chủ ghi bài có mã N17."),
            ("Phản hồi bị mất","Trình duyệt hết thời gian chờ. Trạng thái phía máy chủ chưa rõ với người gửi."),
            ("Gửi lại cùng mã","Kiểm tra mã và trả kết quả đã ghi, tránh tạo thêm một bài.")
        ],["Ở bài trước ta chia một việc để tăng tốc. Bây giờ hãy xét hai máy giao tiếp qua mạng. Máy chủ đã ghi bài, nhưng phản hồi thành công chưa đến được trình duyệt.",
           "Từ phía người gửi, hết thời gian chờ chỉ có nghĩa là chưa nhận được phản hồi. Chưa thể kết luận máy chủ chưa ghi.",
           "Giữ cùng mã cho lần thử lại. Phía máy chủ cần kiểm tra và ghi nhất quán theo mã này, kể cả khi hai lần gửi đến gần như đồng thời."]),
        Board("Một thay đổi nào xử lý đúng lỗi nộp trùng?", "Câu tự luyện · Đề cương §2.3", [
            ("A","Đổi mã mới sau mỗi lần thử lại"),("B","Thêm băng thông mà giữ nguyên cách ghi"),("C","Dùng cùng mã và kiểm tra khi ghi")
        ],["Nếu nguyên nhân là mất phản hồi sau khi ghi thành công, giải pháp nào xử lý trực tiếp nhất? Hãy tự giải thích lựa chọn của bạn.",
           "Chọn C. Mã mới làm máy chủ khó nhận ra cùng một lần nộp. Thêm băng thông có thể giảm thời gian chờ nhưng không xử lý được bản chất của lần thử lại."],"quiz",2),
    ]),
    ("Tách thời gian truyền và thời gian ghi", [
        Board("Hai mươi mê-ga-bai mất mấy giây?", "Đề cương §3.1 · Đơn vị thập phân", [
            ("Đổi đơn vị","20 MB × 8 = 160 Mb"),
            ("Thời gian truyền","160 Mb / 40 Mb/s = 4 giây"),
            ("Thời gian đầu cuối","4 giây truyền + 2 giây xử lý và ghi = 6 giây")
        ],["Ta cần gửi một tệp hai mươi mê ga bai. Tốc độ hiệu dụng ổn định là bốn mươi mê ga bít mỗi giây. Đừng chia ngay hai mươi cho bốn mươi.",
           "Một bai có tám bít. Vậy tệp tương đương một trăm sáu mươi mê ga bít. Chia cho bốn mươi, ta được bốn giây truyền.",
           "Nếu ứng dụng và kho cần thêm hai giây, tổng cộng là sáu giây. Dù băng thông tăng gấp đôi, phần hai giây xử lý và ghi vẫn còn."]),
        Board("Ba ứng dụng, ba cách đọc ghi", "Đề cương §3.2–3.3 · Cloud_Lect05 tr. 13, 19", [
            ("Cơ sở dữ liệu cần đĩa","Lưu khối: hệ điều hành nhìn thấy thiết bị đĩa."),
            ("Ứng dụng kế toán cũ","Lưu tệp: hai máy cần mở tệp theo cùng đường dẫn."),
            ("Thư viện ảnh","Lưu đối tượng: mỗi ảnh được lấy theo một khóa.")
        ],["Máy chạy cơ sở dữ liệu cần một ổ đĩa để ghi các khối nhỏ. Ta xét lưu trữ khối vì đó là giao diện mà ứng dụng và hệ điều hành cần.",
           "Ứng dụng kế toán cũ phải mở cùng tệp từ hai máy. Ta cần hệ thống tệp dùng chung và cách phối hợp khi ghi đồng thời.",
           "Với thư viện ảnh, ứng dụng có thể lưu khóa cho từng ảnh, sau đó lấy lại qua giao diện của kho đối tượng. Hãy gọi tên thao tác cần làm trước khi gọi tên dịch vụ."]),
        Board("Tăng băng thông, tổng thời gian còn bao nhiêu?", "Câu tự luyện · Đề cương §3.1", [
            ("A","3 giây"),("B","4 giây"),("C","2 giây")
        ],["Quay lại tệp hai mươi mê ga bai. Tốc độ tăng từ bốn mươi lên tám mươi mê ga bít mỗi giây, phần xử lý cố định vẫn mất hai giây. Tổng thời gian mới là bao nhiêu?",
           "Chọn B. Truyền dữ liệu mất một trăm sáu mươi chia tám mươi, bằng hai giây. Cộng hai giây cố định, tổng là bốn giây. Chỉ phần truyền giảm một nửa."],"quiz",1),
    ]),
    ("Chẩn đoán phân quyền và khôi phục", [
        Board("Đăng nhập hợp lệ, hành động có hợp lệ?", "Cloud_Lect04 tr. 35–39, 47–50", [
            ("Danh tính","Mai đã đăng nhập bằng tài khoản sinh viên."),
            ("Tài nguyên","Bài của Lan thuộc lớp mà Mai không được phép xem."),
            ("Phép thử quyền","Mai đọc bài mình → cho phép. Mai đọc bài Lan → từ chối.")
        ],["Mai đã đăng nhập đúng nhưng đọc được bài riêng của Lan. Đừng dừng ở câu trả lời hệ thống đã xác thực người dùng.",
           "Cần gắn danh tính với hành động đọc và đúng tài nguyên là bài của Lan. Mục tiêu bị ảnh hưởng là tính bí mật.",
           "Sau khi sửa quyền, kiểm tra cả hai chiều. Mai vẫn phải xem được bài của mình và bị từ chối khi xem bài của Lan. Nếu chặn mọi người thì chức năng hợp lệ cũng bị hỏng."]),
        Board("Bản sao có đáp ứng yêu cầu của trường?", "Đề cương §4.1–4.3 · Mở rộng theo bài nhóm phục hồi", [
            ("Mốc phục hồi","RPO 10 phút  •  RTO 30 phút"),
            ("Đo trên bản thử","Bản sao cách nhau 20 phút  •  Phục hồi mất 18 phút"),
            ("Kết luận","Thời gian phục hồi đạt. Khoảng mất dữ liệu có thể quá lớn.")
        ],["Trường chấp nhận mất tối đa mười phút dữ liệu và muốn hệ thống hoạt động lại trong ba mươi phút. Hai giới hạn này đo hai việc khác nhau.",
           "Giả sử bản sao hoàn tất đều mỗi hai mươi phút. Nếu sự cố đến ngay trước lần sao lưu tiếp theo, gần hai mươi phút dữ liệu có thể bị mất. Lần diễn tập phục hồi mất mười tám phút.",
           "Mười tám nhỏ hơn ba mươi, nên lần thử đáp ứng mục tiêu thời gian phục hồi. Nhưng gần hai mươi lớn hơn mười, nên chưa đáp ứng mục tiêu về dữ liệu. Phải thay đổi cách bảo vệ dữ liệu rồi thử lại."]),
        Board("Đã phục hồi nhanh nhưng dữ liệu quá cũ", "Câu tự luyện · Bài toán phục hồi", [
            ("A","Giảm khoảng cách giữa các bản phục hồi dùng được"),("B","Chỉ đổi màu bảng giám sát"),("C","Chỉ nâng băng thông người dùng cuối")
        ],["Giữ nguyên yêu cầu của trường. Nút thắt nằm ở độ cũ của dữ liệu trong bản có thể khôi phục. Can thiệp nào trực tiếp nhất?",
           "Chọn A. Ví dụ, tạo các điểm phục hồi cách nhau tối đa mười phút rồi thử phục hồi và đối chiếu dữ liệu. Lịch sao lưu ghi trên giấy chưa chứng minh các bản đó dùng được."],"quiz",0),
    ])
]
