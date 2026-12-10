"""Đọc hợp đồng theo hai trục và tính thời gian chuyển kho còn cập nhật."""
from scene import Scene


contracts = [
    Scene("Cùng một thư viện, ba cách mua dịch vụ",
          "Đề cương D23, tr. 4 · §1.2  |  Cloud_Lect02, tr. 36–42", "contract-offers", (
        "Thư viện trường cần một cổng mượn sách. Ba nhà cung cấp đưa ra ba gói. Cùng một trang mà sinh viên nhìn thấy, nhưng cán bộ thư viện và nhóm kỹ thuật trường nhận ba thứ khác nhau. Hãy đọc hợp đồng từ góc nhìn bên mua.",
        "Gói một giao một ứng dụng mượn sách hoàn chỉnh. Trường nhập danh mục, cấu hình quy định mượn và cấp tài khoản. Gói hai nhận mã ứng dụng do trường viết rồi vận hành môi trường chạy mã đó. Gói ba giao các máy ảo, trường tự cài hệ điều hành khách và môi trường chạy.",
        "Xác định đơn vị mà trường nhận. Dùng phần mềm có sẵn là phần mềm như dịch vụ. Triển khai mã của mình lên nền được quản lý là nền tảng như dịch vụ. Nhận máy ảo để quản lý các lớp phía trên là hạ tầng như dịch vụ. Trình duyệt của sinh viên có thể trông giống hệt nhau ở cả ba gói.")),
    Scene("Ai phải xử lý khi môi trường chạy cần cập nhật?",
          "Cloud_Lect02, tr. 39, 42, 49, 54, 57  |  Phân công trong hợp đồng minh họa", "contract-roles", (
        "Đọc bảng từ dưới lên. Cả ba gói trong ví dụ đều giao phần cứng và lớp ảo hóa cho nhà cung cấp. Ở gói hạ tầng, trường còn quản lý hệ điều hành khách, môi trường chạy và mã cổng thư viện.",
        "Chuyển sang gói nền tảng. Nhà cung cấp quản lý hệ điều hành khách và bản vá cho môi trường chạy chuẩn theo hợp đồng. Nhóm trường vẫn kiểm tra mã, thư viện do mình mang theo và tính tương thích khi môi trường đổi phiên bản.",
        "Ở gói phần mềm hoàn chỉnh, nhà cung cấp vận hành cả ứng dụng. Phía trường vẫn phải quyết định ai được xem lịch sử mượn của sinh viên và cấu hình quyền theo hợp đồng. Khi gặp đề thi, hãy nêu rõ đang nói về bản vá của lớp nào hoặc quyết định quyền trên dữ liệu nào.")),
    Scene("Một gói PaaS có thể nằm ở đâu?",
          "Đề cương D23 · §1.2  |  Cloud_Lect02, tr. 59–62", "model-grid", (
        "Giữ nguyên gói hai. Khoa gửi mã lên một nền tảng đã quản lý sẵn môi trường chạy. Hạ tầng bên dưới dành riêng cho một trường dù đặt tại nhà cung cấp. Ta có hai nhãn cùng lúc: nền tảng như dịch vụ và đám mây riêng.",
        "Đổi đúng một dòng của hợp đồng. Bây giờ hạ tầng đám mây được nhà cung cấp chào cho công chúng, còn giao diện nộp mã và phân công vận hành giữ nguyên. Nhãn dịch vụ vẫn là nền tảng. Nhãn triển khai đổi sang công cộng.",
        "Đổi một dòng khác từ phương án ban đầu. Hạ tầng vẫn dành riêng cho trường, nhưng thay vì nhận nơi đưa mã lên, trường nhận máy ảo và tự quản môi trường chạy. Nhãn triển khai vẫn là riêng. Nhãn dịch vụ đổi sang hạ tầng. Từng lần chỉ đổi một dữ kiện nên ta thấy được dữ kiện ấy quyết định trục nào.")),
    Scene("Bắt lỗi một câu trả lời thiếu bằng chứng",
          "Cloud_Lect02, tr. 36–42, 59–62  |  Tình huống tự luyện", "steps", (
        "Một bạn trả lời: em dùng trình duyệt nên đây là phần mềm như dịch vụ, và em phải đăng nhập nên đây là đám mây riêng. Cả hai căn cứ đều thiếu. Trình duyệt mô tả cách sinh viên truy cập. Nó chưa cho biết trường đã mua sản phẩm hoàn chỉnh hay tự triển khai mã.",
        "Đăng nhập là kiểm soát truy cập của ứng dụng. Một ứng dụng triển khai trên đám mây công cộng vẫn có thể giới hạn cho sinh viên của trường. Muốn biết kiểu triển khai, phải hỏi hạ tầng đám mây phục vụ riêng tổ chức nào hay được chào cho công chúng.",
        "Câu trả lời có căn cứ có thể viết ngắn như sau. Nếu trường chỉ dùng ứng dụng đã hoàn chỉnh thì gói dịch vụ là phần mềm như dịch vụ. Chưa có thông tin về phạm vi hạ tầng nên chưa kết luận nhãn triển khai. Nêu được dữ kiện còn thiếu cũng là một phần của lời giải."),
        (("Truy cập qua web","Chưa cho biết trường mua ứng dụng, nền tảng hay máy ảo."),
         ("Phải đăng nhập","Cho biết người dùng cần danh tính để vào ứng dụng."),
         ("Hỏi thêm","Bên mua nhận gì? Hạ tầng được dành cho ai?"))),
    Scene("Tự phân loại cả hai trục",
          "Câu tự biên soạn · Đề cương D23 §1.2", "quiz", (
        "Bốn trường có chung quy chế thư viện. Hạ tầng đám mây dành riêng cho cộng đồng bốn trường. Trên hạ tầng này, mỗi trường đưa mã ứng dụng của mình lên môi trường chạy do bên cung cấp quản lý. Cặp nhãn nào phù hợp nhất?",
        "Chọn C: nền tảng như dịch vụ trên đám mây cộng đồng. Dấu hiệu của nền tảng là trường đưa mã của mình lên. Dấu hiệu của cộng đồng là hạ tầng dành cho một nhóm tổ chức có yêu cầu chung. Có nhiều trường chưa đủ để gọi là lai; cần chứng minh các hạ tầng đám mây riêng biệt được liên kết."),
        ("SaaS trên đám mây công cộng","IaaS trên đám mây lai","PaaS trên đám mây cộng đồng"),2,
        question="4 trường cùng quy chế dùng hạ tầng dành riêng cho cộng đồng của họ. Mỗi trường đưa mã lên nền được quản lý. Chọn cặp nhãn.",
        pause_seconds=9)]


migration = [
    Scene("Sao chép 72 GB trong khi thư viện vẫn mở",
          "Đề cương D23 · §3.1–3.2  |  Cloud_Lect01, tr. 18, 31–32  |  Số liệu giả định", "copy-rate", (
        "Thư viện chuyển kho ảnh bìa sách sang một nơi lưu mới. Bản dữ liệu ở mốc bắt đầu có bảy mươi hai ghi ga bai. Tốc độ nội dung hiệu dụng ổn định là tám mươi mê ga bít mỗi giây. Trong bài dùng đơn vị thập phân: một ghi ga bai bằng một nghìn mê ga bai.",
        "Đổi từ bít sang bai bằng cách chia cho tám. Tám mươi mê ga bít mỗi giây thành mười mê ga bai mỗi giây. Nhân sáu mươi giây, ta có sáu trăm mê ga bai mỗi phút, bằng không phẩy sáu ghi ga bai mỗi phút. Mỗi giờ truyền được ba mươi sáu ghi ga bai.",
        "Bảy mươi hai chia ba mươi sáu bằng hai giờ. Đó là thời gian sao chép bản ban đầu. Nếu dữ liệu nguồn tiếp tục đổi trong hai giờ này, việc truyền xong bản ban đầu chưa bảo đảm rằng nơi mới đã bắt kịp mọi cập nhật.")),
    Scene("Tại cuối giờ thứ hai còn thiếu bao nhiêu?",
          "Cloud_Lect01, tr. 31  |  Ví dụ đồng bộ theo thay đổi của đề D23 §3.1", "copy-backlog", (
        "Giả sử trong lúc chép bản ban đầu, trường vẫn cho sửa ảnh. Các thay đổi cần chuyển thêm phát sinh đều sáu ghi ga bai mỗi giờ. Trong mô hình bài tập, lượng này đã tính theo dữ liệu thực sự cần chuyển. Hệ thống có cơ chế ghi nhận thay đổi đầy đủ và theo đúng thứ tự.",
        "Sau một giờ, đã chuyển ba mươi sáu ghi ga bai của bản ban đầu và tích thêm sáu ghi ga bai thay đổi. Sau hai giờ, bảy mươi hai ghi ga bai ban đầu đã chuyển xong, nhưng có mười hai ghi ga bai thay đổi đang chờ.",
        "Nếu lúc này tạm ngừng ghi mới, mười hai ghi ga bai cần hai mươi phút để truyền ở tốc độ không phẩy sáu ghi ga bai mỗi phút. Giả sử đối chiếu và đổi nơi phục vụ cần thêm năm phút nối tiếp. Cửa sổ ngừng ghi là hai mươi lăm phút, vượt mức trường chấp nhận là mười lăm phút.")),
    Scene("Cho đồng bộ chạy thêm trước khi ngừng ghi",
          "Đề cương D23 · §3.1  |  Giả định tốc độ truyền và tốc độ cập nhật ổn định", "copy-catchup", (
        "Vẫn từ cuối giờ thứ hai, ta chưa ngừng ghi. Đường truyền chuyển được ba mươi sáu ghi ga bai mỗi giờ, nhưng trong cùng giờ nguồn sinh thêm sáu. Khi còn tồn đọng, phần tồn giảm ròng ba mươi ghi ga bai mỗi giờ, tức nửa ghi ga bai mỗi phút.",
        "Chạy thêm mười hai phút, ta giảm sáu ghi ga bai tồn. Từ mười hai còn sáu. Đến đây trường ngừng ghi mới.",
        "Khi ghi đã ngừng, để truyền sáu ghi ga bai còn lại phải dùng tốc độ truyền đầy đủ là không phẩy sáu mỗi phút, vì không còn thay đổi mới chen vào.",
        "Chặng cuối mất mười phút truyền và năm phút đối chiếu, tổng đúng mười lăm phút. Phương án vừa chạm giới hạn theo đề và chưa có đệm thời gian. Nếu cập nhật phát sinh nhanh bằng hoặc nhanh hơn năng lực truyền, chỉ chờ thêm trong khi vẫn cho ghi sẽ không giảm được lượng tồn theo mô hình này.")),
    Scene("Bằng chứng nào cho phép đổi sang kho mới?",
          "Cloud_Lect05, tr. 13, 15  |  Đề cương D23 · §3.2  |  Minh họa kiểm nghiệm", "steps", (
        "Một đồng hồ đếm về không chỉ giải quyết phần thời gian. Để cho người dùng đọc và ghi ở nơi mới, hệ thống phải biết đã áp dụng mọi thay đổi đến mốc chốt. Trong ví dụ, ta chốt ghi ở nguồn cũ rồi đối chiếu dấu mốc cập nhật cuối cùng ở đích.",
        "Tiếp đó, đối chiếu danh mục, phiên bản và nội dung theo tiêu chí đã đặt. Kiểm thử một ảnh đã đổi và một ảnh đã bị xóa trong thời gian đồng bộ. Chỉ đếm tổng số ảnh có thể bỏ sót trường hợp một ảnh thiếu nhưng lại có một ảnh thừa.",
        "Cuối cùng thử đọc, ghi và quyền truy cập bằng danh tính kiểm thử. Chỉ cho phép ghi tại nơi mới khi các điều kiện đã đạt. Nếu kiểm tra thất bại trước khi bật ghi ở đích, tiếp tục dùng theo phương án quay lại nguồn đã chuẩn bị. Nêu rõ mốc ghi giúp tránh hai nơi cùng nhận những bản cập nhật khác nhau."),
        (("Chốt thay đổi","Đích đã áp dụng đủ cập nhật đến mốc ngừng ghi."),
         ("Đối chiếu dữ liệu","Xác nhận cả ảnh đã sửa và ảnh đã xóa bằng dữ liệu thử."),
         ("Mở phục vụ","Thử đọc, ghi và quyền trước khi chuyển nơi nhận ghi."))),
    Scene("Tự tính một cửa sổ ngừng ghi khác",
          "Tự luyện theo đề cương D23 · §3.1–3.2", "quiz", (
        "Trong lần chuyển thử, lúc ngừng ghi còn chín ghi ga bai. Tốc độ truyền vẫn là không phẩy sáu ghi ga bai mỗi phút. Đối chiếu và đổi nơi phục vụ cần ba phút sau khi truyền. Trường chỉ cho ngừng ghi mười lăm phút. Kết luận nào đúng?",
        "Chọn B. Chín chia không phẩy sáu bằng mười lăm phút truyền. Cộng ba phút ở cuối thành mười tám, vượt ba phút. Nếu giữ nguyên những điều kiện khác, lượng tồn khi chốt chỉ được tối đa bảy phẩy hai ghi ga bai, vì còn mười hai phút truyền trong ngân sách mười lăm phút."),
        ("Vừa đạt, tổng 15 phút.","Vượt 3 phút, tổng 18 phút.","Vượt 6 phút, tổng 21 phút."),1,
        question="Lúc ngừng ghi còn 9 GB. Truyền 0,6 GB/phút. Đối chiếu và đổi nơi phục vụ mất thêm 3 phút. Hạn 15 phút. Có đạt?",
        pause_seconds=9)]


CASEBOOK_FILMS={
    "hai-truc-hop-dong":("Đọc hợp đồng thư viện theo hai trục dịch vụ và triển khai","CHƯƠNG 1  /  MÔ HÌNH DỊCH VỤ",contracts),
    "chuyen-kho-72gb":("Chuyển kho ảnh 72 GB với 15 phút ngừng ghi","CHƯƠNG 3  /  TRUYỀN VÀ ĐỒNG BỘ",migration),
}
