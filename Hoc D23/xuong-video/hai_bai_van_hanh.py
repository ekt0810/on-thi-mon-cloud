from scene import Scene


models = [
    Scene("Phòng máy có trang đặt chỗ đã là cloud chưa?", "Cloud_Lect02 · tr. 6–7  |  Đề cương D23 §1.1", "requests", (
        "Khoa có hai phòng máy. Cả hai đều cho giảng viên truy cập qua mạng. Ở phòng thứ nhất, giảng viên gửi phiếu rồi chờ kỹ thuật viên cấu hình máy thủ công cho từng lần thực hành. Chỉ nhìn vào trang đặt chỗ, bạn đã thấy được đặc trưng nào của đám mây?",
        "Ở phòng thứ hai, giảng viên chọn cấu hình trong hạn mức. Hệ thống tự cấp tài nguyên từ nhóm máy dùng chung. Khi hết buổi, tài nguyên được trả về nhóm. Ta vừa quan sát tự phục vụ theo nhu cầu và dùng chung nguồn tài nguyên.",
        "Truy cập qua mạng là một đặc trưng, nhưng riêng nó chưa đủ để phân loại phòng thứ nhất. Hãy tìm thêm việc cấp và thu hồi nhanh theo tải, cùng khả năng đo mức sử dụng. Dấu hiệu đáng tin là một hành vi có thể quan sát, ví dụ thời điểm yêu cầu được cấp.")),
    Scene("Tìm bằng chứng cho từng đặc trưng", "Cloud_Lect02 · tr. 7  |  Năm đặc trưng theo NIST SP 800-145", "five", (
        "Bước một, thử yêu cầu và trả máy bằng chính tài khoản giảng viên. Kiểm tra có cần kỹ thuật viên xử lý riêng từng yêu cầu hay không. Sau đó thử truy cập dịch vụ qua mạng bằng các loại thiết bị khách được hỗ trợ. Đó là hai phép kiểm cho tự phục vụ và truy cập mạng rộng.",
        "Bước hai, xem nhiều lớp nhận các phần tài nguyên từ cùng một nhóm và chúng có thể được phân bổ lại. Khi buổi thi tăng tải, hệ thống cấp thêm tài nguyên, sau đó thu hẹp khi hết tải. Dùng chung tài nguyên và co giãn trả lời hai câu hỏi khác nhau: lấy từ đâu và thay đổi theo nhu cầu như thế nào.",
        "Bước ba, mở báo cáo mức sử dụng. Một lớp dùng ba máy trong hai giờ, giả sử các máy tương đương và chạy liên tục, báo cáo sáu máy giờ. Việc có đo, theo dõi và báo cáo được mới là dấu hiệu cần tìm. Nhà trường có thể dùng báo cáo để phân bổ ngân sách nội bộ dù không thu tiền từng sinh viên.")),
    Scene("Ai được dùng hạ tầng liên trường?", "Cloud_Lect02 · tr. 59–62  |  Đề cương D23 §1.2", "deployments", (
        "Ba trường cùng lập một hạ tầng dành riêng cho các trường thành viên, vì họ có chung quy chế khảo thí và yêu cầu bảo vệ hồ sơ. Nhiều tổ chức cùng dùng, nhưng phạm vi phục vụ là một cộng đồng xác định có mối quan tâm chung. Đó là đám mây cộng đồng trong tình huống này.",
        "Đổi dữ kiện thứ nhất. Nếu hạ tầng dành riêng cho một trường, các khoa trong trường vẫn có thể dùng chung. Xét đối tượng sử dụng, đó là đám mây riêng. Đổi dữ kiện thứ hai. Nếu nhà cung cấp chào hạ tầng cho công chúng trên thị trường, đó là đám mây công cộng. Tài khoản ứng dụng vẫn có thể yêu cầu đăng nhập.",
        "Cuối cùng, trường có đám mây riêng và một môi trường công cộng. Nếu hai hạ tầng vẫn riêng biệt nhưng được liên kết để chuyển dữ liệu hay ứng dụng, chẳng hạn chuyển tải kỳ thi theo quy trình đã thiết kế, ta có cơ sở gọi là đám mây lai. Chỉ biết trường mua hai dịch vụ chưa nói được chúng liên kết ra sao.")),
    Scene("Tự phân loại một thay đổi trong hợp đồng", "Tự luyện theo đề cương D23 · §1.1–1.2", "quiz", (
        "Một nhà cung cấp vận hành hạ tầng tại cơ sở của họ. Hợp đồng dành độc quyền hạ tầng đám mây này cho một trường, các khoa trong trường được sử dụng. Chọn mô hình triển khai phù hợp nhất với dữ kiện đã cho.",
        "Chọn A, đám mây riêng. Căn cứ là hạ tầng chỉ phục vụ một tổ chức. Địa điểm đặt thiết bị và việc thuê bên ngoài vận hành không tự biến nó thành đám mây công cộng. Nếu đề hỏi mô hình dịch vụ, phải có thêm thông tin về việc trường sử dụng ứng dụng, nền tảng hay máy ảo."),
        ("Đám mây riêng","Đám mây công cộng","Đám mây cộng đồng"),0,
        question="Hạ tầng đặt tại nhà cung cấp, dành độc quyền cho một trường. Đây là kiểu triển khai nào?",
        pause_seconds=9)]


restore = [
    Scene("Khôi phục xong có đồng nghĩa đã đạt mục tiêu?", "Cloud_Lect04 · tr. 36–37, 44  |  Tình huống diễn tập giả định", "incident", (
        "Cổng thi ngừng phục vụ lúc mười giờ. Thỏa thuận của trường chấp nhận mất tối đa mười phút dữ liệu đã ghi và cho phép gián đoạn tối đa ba mươi phút. Hãy vẽ hai mũi tên xuất phát từ lúc ngừng phục vụ: một hướng về quá khứ, một hướng tới lúc dịch vụ dùng được.",
        "Mũi tên hướng về trước sự cố đặt câu hỏi dữ liệu còn lại mới đến thời điểm nào. Đó là mục tiêu điểm phục hồi, thường viết là RPO. Mũi tên hướng sang phải đặt câu hỏi dịch vụ có thể gián đoạn tối đa bao lâu. Đó là mục tiêu thời gian phục hồi, gọi là RTO.",
        "Các con số mười và ba mươi là mục tiêu trường chấp thuận. Để kết luận đạt hay trượt, cần thêm hai giá trị đo được trong diễn tập. Đừng lấy thời gian hoàn tất sao lưu thay cho mốc dữ liệu mà bản sao thực sự chứa.")),
    Scene("Bản sao kết thúc lúc 09:58 chứa dữ liệu đến đâu?", "Đề cương D23 · §4.1, §4.3  |  Số liệu tự biên soạn", "recoverypoint", (
        "Báo cáo ghi bản sao hoàn tất lúc chín giờ năm mươi tám. Tuy nhiên, khi đối chiếu các giao dịch mẫu, bản phục hồi chỉ chứa giao dịch tới chín giờ bốn mươi lăm. Giả sử có giao dịch đều đến lúc sự cố và không còn nguồn nào khác để phát lại.",
        "Từ chín giờ bốn mươi lăm đến mười giờ là mười lăm phút. Mục tiêu chỉ cho phép mười phút. Kết quả vượt giới hạn năm phút. Nếu lấy mười giờ trừ giờ hoàn tất tệp sao lưu, bạn sẽ ra hai phút, nhưng hai phút ấy đo nhầm sự kiện.",
        "Trên trục thời gian, mốc dữ liệu muộn nhất phải ít nhất là chín giờ năm mươi mới thỏa mục tiêu. Có thể cải thiện bằng bản sao phù hợp hơn hoặc nhật ký có thể phát lại, rồi diễn tập để xác nhận giao dịch cuối thực sự được khôi phục.")),
    Scene("Máy đã chạy nhưng sinh viên đã dùng được chưa?", "Cloud_Lect04 · tr. 37, 44  |  Điều kiện đạt do tình huống quy định", "recoverytime", (
        "Kỹ thuật viên khởi động máy ứng dụng lúc mười giờ mười tám. Trang kiểm tra nội bộ đã lên, nhưng sinh viên vẫn chưa mở được bài. Trường quy định chỉ coi là phục hồi khi sinh viên được phép có thể mở bài và lưu một câu trả lời thử.",
        "Đến mười giờ hai mươi bảy, phép kiểm đầu cuối ấy mới thành công. Khoảng gián đoạn theo điều kiện đề bài là hai mươi bảy phút. So với mức tối đa ba mươi phút, mục tiêu thời gian đạt với ba phút dư.",
        "Tổng hợp hai trục: phục hồi đủ nhanh nhưng dữ liệu quay về quá xa. Báo cáo đạt cả hai là sai. Ghi riêng mốc bắt đầu, mốc kết thúc của từng phép đo và bằng chứng về giao dịch cuối, thay vì ghi một câu chung rằng đã khôi phục xong.")),
    Scene("Tự giải sau một lần diễn tập mới", "Tự luyện theo đề cương D23 · chương 4", "quiz", (
        "Cũng hai mục tiêu cũ, lần sau cổng ngừng lúc mười một giờ. Dữ liệu phục hồi đến mười giờ năm mươi bốn. Phép thử đầu cuối thành công lúc mười một giờ ba mươi bốn. Đánh giá hai mục tiêu thế nào?",
        "Chọn B. Mất sáu phút dữ liệu, trong mức cho phép mười phút, nên đạt mục tiêu điểm phục hồi. Gián đoạn ba mươi bốn phút, dài hơn mức ba mươi phút, nên trượt mục tiêu thời gian. Hai kết quả có thể khác chiều vì hai mục tiêu đo hai việc khác nhau."),
        ("Cả hai đều đạt.","Đạt RPO, trượt RTO.","Trượt RPO, đạt RTO."),1,
        question="Sự cố 11:00, dữ liệu đến 10:54, dùng lại 11:34. Mục tiêu RPO ≤ 10 phút, RTO ≤ 30 phút.",
        pause_seconds=9)]


maintenance=[
    Scene("Ai cập nhật hệ điều hành nào?", "Đề cương D23, tr. 5 · §4.3–4.4  |  Cloud_Lect02 · tr. 54–55", "owners", (
        "Trường thuê ba máy ảo theo mô hình hạ tầng như dịch vụ để tra cứu phiếu điểm. Trong hợp đồng minh họa, trường quản trị hệ điều hành khách. Nhà cung cấp quản trị máy vật lý và lớp giám sát máy ảo. Giả sử trường cần cập nhật hệ điều hành trước ngày công bố điểm.",
        "Hãy đọc hình từ trên xuống. Dịch vụ tra cứu và hệ điều hành khách đều nằm trong phạm vi trường quản lý. Với ba máy, việc cập nhật thành công máy thứ nhất chưa cho biết trạng thái của hai máy còn lại.",
        "Lớp giám sát máy ảo và máy vật lý nằm dưới đường ranh trách nhiệm. Việc cập nhật hệ điều hành khách không thay cho bảo trì lớp bên dưới. Ngược lại, khi nhà cung cấp bảo trì phần cứng, trường vẫn cần kiểm tra dịch vụ và dữ liệu của mình sau thay đổi.")),
    Scene("Trước khi tách một máy, kiểm tra công suất", "Đề cương D23 · §4.3  |  Số liệu bảo trì giả định", "canary", (
        "Mỗi máy xử lý được ba mươi lượt tra cứu mỗi giây. Tải ổn định là năm mươi lượt mỗi giây. Giả sử tải chia đều và kho dữ liệu chưa bị nghẽn. Cả ba máy có tổng công suất chín mươi lượt mỗi giây.",
        "Chuẩn bị một máy thử với bản cập nhật từ nguồn tin cậy, đối chiếu phiên bản và chạy thử nghiệp vụ trên dữ liệu giả. Khi chuyển sang cụm đang phục vụ, rút một máy khỏi nhóm nhận yêu cầu mới và chờ xử lý nốt các yêu cầu đang chạy. Hai máy còn lại có công suất sáu mươi, đủ so với năm mươi trong giả thiết.",
        "Nếu cùng lúc rút thêm máy thứ hai, chỉ còn ba mươi lượt mỗi giây. Phần thiếu là hai mươi. Do đó trong ví dụ này, phải xác nhận máy đầu đã thực sự phục vụ tốt trở lại trước khi rút máy kế. Với hệ thống thật còn phải xét tải đỉnh, độ trễ và phần dự phòng.")),
    Scene("Máy khởi động được, phiếu điểm có mở đúng?", "Cloud_Lect04 · tr. 36–39, 44  |  Đề cương D23 · §4.3", "acceptance", (
        "Sau cập nhật, hệ điều hành khởi động thành công. Ghi nhận phiên bản đang chạy, kiểm tra các dịch vụ cần thiết, và đối chiếu cấu hình quyền với cấu hình đã duyệt. Một biểu tượng máy xanh chỉ là tín hiệu lớp hệ thống.",
        "Tiếp đến, dùng hồ sơ thử có kết quả biết trước. Người học được phép phải mở được đúng phiếu của mình, còn tài khoản thử ở ngoài phạm vi phải bị từ chối. Đo độ trễ và lỗi trong lúc đưa một phần yêu cầu trở lại máy vừa cập nhật.",
        "Nếu phép thử nghiệp vụ thất bại, giữ máy ấy ngoài nhóm nhận tải, đối chiếu nhật ký thay đổi và dùng phương án khôi phục đã thử. Chỉ tiếp tục triển khai khi kết quả đầu cuối đạt. Nhật ký cần giúp truy ra thời điểm và máy liên quan mà không đưa điểm thật vào thông báo lỗi.")),
    Scene("Bản chụp máy ảo mang theo những gì?", "Đề cương D23 · §4.3–4.4  |  Cloud_Lect04 · tr. 10, 35–36", "snapshot", (
        "Trước khi nâng cấp, nhóm đã chụp một bản trạng thái đĩa máy ảo. Nội dung bản chụp có thể bao gồm cấu hình và dữ liệu nhạy cảm từng nằm trên đĩa. Vì thế quyền đọc và khôi phục bản chụp cũng cần được giới hạn.",
        "Hãy phân biệt bản chụp máy với bản sao dữ liệu nghiệp vụ. Trong tình huống này bảng điểm nằm ở một cơ sở dữ liệu ngoài máy. Quay lại đĩa hệ điều hành cũ không tự đưa bảng điểm ngoài máy về cùng một thời điểm.",
        "Khi thử khôi phục, ta cần biết phần nào nằm trong bản, phần nào được giữ ở dịch vụ khác, và phiên bản ứng dụng có còn đọc được dữ liệu hiện tại không. Dùng môi trường thử được cô lập và kiểm tra bằng hồ sơ giả trước khi ra quyết định phục hồi dịch vụ.")),
    Scene("Tự giải khi một máy còn ngoài nhóm phục vụ", "Tự luyện theo đề cương D23 · §4.3–4.4", "quiz", (
        "Một máy đã cập nhật nhưng phép thử đọc phiếu bị lỗi nên vẫn ngoài nhóm. Hai máy khác chịu năm mươi lượt mỗi giây, mỗi máy có công suất ba mươi. Theo giả thiết này, nhóm nên làm gì?",
        "Chọn C. Giữ hai máy còn tốt tiếp tục phục vụ, xác định lỗi hoặc khôi phục máy thử, rồi đánh giá lại trước lần thay đổi kế. Nếu rút tiếp một máy, công suất còn ba mươi sẽ thấp hơn tải năm mươi. Nếu đưa máy lỗi trở lại ngay, một phần người học có thể nhận kết quả sai hoặc không mở được phiếu."),
        ("Rút ngay máy thứ hai.","Đưa máy lỗi trở lại nhận toàn bộ tải.","Giữ hai máy tốt và xử lý máy vừa cập nhật."),2,
        question="1 máy đã vá nhưng chưa đọc được phiếu. 2 máy tốt còn lại phục vụ 50 lượt/giây, mỗi máy chịu 30. Làm gì tiếp?",
        pause_seconds=9)]

OPERATIONS_FILMS={
    "nhan-dien-cloud":("Phòng máy của trường có đủ năm đặc trưng cloud?","CHƯƠNG 1  /  MÔ HÌNH ĐÁM MÂY",models),
    "moc-khoi-phuc":("Đọc nhật ký sự cố để chấm RPO và RTO","CHƯƠNG 4  /  PHỤC HỒI",restore),
    "bao-tri-may-ao":("Cập nhật máy ảo trong lúc trường công bố điểm","CHƯƠNG 4  /  HỆ ĐIỀU HÀNH VÀ ẢO HÓA",maintenance),
}
