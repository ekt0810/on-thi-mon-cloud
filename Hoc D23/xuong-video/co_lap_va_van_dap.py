"""Cách ly theo tài sản và bài vấn đáp có một phút tự trình bày."""
from scene import Scene


isolation = [
    Scene("Hai lớp có hai máy ảo. Cái gì đang được cách ly?",
          "Đề cương D23, tr. 5 · §4.4  |  Cloud_Lect03, tr. 7, 13, 27","tenant-layers",(
        "Hai lớp thực hành A và B có hai máy ảo riêng trên một máy chủ. Mỗi lớp còn giữ một bản chụp đĩa để phục hồi bài tập. Khi giảng viên hỏi lớp A có xem được bài của B hay không, bạn sẽ kiểm tra những gì trước khi trả lời?",
        "Bắt đầu từ bộ nhớ của máy đang chạy. Mỗi máy ảo có ngữ cảnh ánh xạ riêng. Nếu hai hệ khách cùng nhìn thấy trang số ba, số trang giống nhau chưa làm cho chúng đọc cùng dữ liệu. Ở lớp này, cơ chế ánh xạ và giới hạn truy cập giúp tách hai hệ khách.",
        "Bước sang một tài sản khác: bản chụp của ổ đĩa. Nó là một đối tượng do hệ thống quản lý. Ai được đọc hoặc khôi phục bản chụp phụ thuộc vào quyền trên đối tượng ấy. Một sơ đồ chứng minh bộ nhớ được tách chưa trả lời được ai được đọc bản sao.")),
    Scene("Đọc bảng quyền của ba vai trò", "Cloud_Lect04, tr. 10, 35–36  |  Chính sách minh họa", "tenant-rights",(
        "Trường đặt quy tắc cho dữ liệu thực hành. Nhóm A chỉ được phục hồi bản chụp của A. Nhóm B chỉ được phục hồi bản chụp của B. Vai trò trực vận hành không được phục hồi bản nào theo mặc định; khi diễn tập phải có phân công riêng.",
        "Hãy đọc bảng theo cặp vai trò và tài sản. Chọn hàng nhóm A, cột bản chụp B. Ô mong đợi là từ chối. Kiểm tra tiếp chiều ngược lại: nhóm B trên bản chụp A cũng phải bị từ chối. Một trường hợp thành công chưa kiểm tra được cả ma trận.",
        "Bây giờ kết quả rà soát cấu hình cho thấy nhóm A được phép phục hồi bản chụp B do một quyền chia sẻ cũ. Hãy nhìn ô tô màu ở hàng nhóm A, cột bản chụp B. Đây là lỗi chính sách cho bản chụp. Việc tách A và B ra hai máy vật lý khác nhau vẫn chưa sửa ô quyền bị cấp nhầm.")),
    Scene("Sửa đúng đối tượng và kiểm lại cả hai chiều",
          "Cloud_Lect04, tr. 36, 39, 44  |  Kiểm nghiệm bằng tài sản giả", "steps",(
        "Trong tình huống này, quản trị viên rà lại chính sách hiệu lực của bản chụp B, thu hồi quyền đã cấp nhầm và đối chiếu các bản sao hoặc đối tượng liên quan trong phạm vi quản lý. Nếu chính sách kế thừa từ một nhóm vai trò, cần xử lý ở đúng nơi cấp quyền.",
        "Dùng hai bản chụp thử có dữ liệu đánh dấu khác nhau. Vai trò A được phục hồi bản thử A trong vùng thử của A. Cùng vai trò đó bị từ chối với bản thử B. Sau đó đổi vai trò và làm hai phép kiểm đối xứng cho B.",
        "Ghi mã vai trò, mã tài sản, thao tác, thời điểm và kết quả của phép thử. Kết quả đạt xác nhận chính sách tại thời điểm kiểm. Muốn biết trước đó có thao tác hay bản sao nào liên quan, cần đối chiếu nhật ký và lịch sử bản sao riêng."),
        (("Sửa tại nơi cấp quyền","Đối chiếu quyền hiệu lực của bản chụp B và các quyền kế thừa."),
         ("Thử bằng hai tài sản giả","A → A, B → B được phép; hai yêu cầu chéo bị từ chối."),
         ("Lưu dấu vết","Ghi vai trò, tài sản, thao tác và kết quả tại thời điểm thử."))),
    Scene("Cách ly quyền và chịu lỗi có cùng bằng chứng?",
          "Cloud_Lect03, tr. 4–7  |  Cloud_Lect04, tr. 35–37", "tenant-failure",(
        "Sau khi bảng quyền đã đúng, trường chuyển sang một câu hỏi khác: nếu máy chủ chung mất nguồn, hai lớp có tiếp tục chạy được ngay không? Hãy lần theo vị trí máy ảo và điểm phụ thuộc của chúng.",
        "A và B có hai hệ khách và hai bộ quyền riêng, nhưng cả hai đang chạy trên cùng máy H. Trong giả thiết chưa có chuyển dự phòng, khi H ngừng hoạt động, cả hai tiến trình trên H đều dừng. Tính bí mật của bản chụp và tính sẵn sàng của dịch vụ phải được xét riêng.",
        "Một lời giải thi tốt nêu rõ tài sản, loại sự cố, biện pháp và bằng chứng. Với chia sẻ nhầm, kiểm chính sách và kết quả từ chối truy cập chéo. Với mất host, cần môi trường khôi phục khác, dữ liệu có thể phục hồi và phép kiểm đầu cuối của lớp học.")),
    Scene("Tự giải khi đổi vị trí hai máy",
          "Tự luyện D23 · §4.4", "quiz",(
        "Quản trị viên đã chuyển máy ảo A và B sang hai host riêng. Nhật ký rà soát vẫn cho thấy vai trò A có quyền phục hồi bản thử B. Biện pháp nào xử lý trực tiếp sai lệch này?",
        "Chọn B. Sửa quyền hiệu lực trên bản chụp và kiểm lại cặp được phép lẫn cặp bị từ chối bằng tài sản thử. Tách host có thể thay đổi miền lỗi, còn tăng bộ nhớ chỉ thay đổi công suất. Cả hai hành động đều để nguyên quyền đối với bản chụp."),
        ("Thêm RAM cho hai host.","Sửa quyền bản chụp và kiểm lại bằng hai vai trò.","Chuyển thêm một lần sang host thứ ba."),1,
        question="A và B đã ở hai host riêng. Vai trò A vẫn được phục hồi bản chụp thử B trái quy định. Sửa ở đâu?",
        pause_seconds=9)]


oral = [
    Scene("Hai công việc quanh mốc công bố 07:00",
          "Cloud_Lect01, tr. 24, 28–30  |  Đề cương D23 · §1.5", "load-pair",(
        "Sáng mai trường công bố danh sách dự thi lúc bảy giờ. Có hai công việc: trong đêm, xử lý một lô phiếu; đến giờ mở cổng, phục vụ nhiều sinh viên tra cứu. Nếu giám khảo hỏi cần mở rộng hệ thống thế nào, trước hết hãy xác định người dùng chờ điều gì.",
        "Việc thứ nhất có đầu vào là một lô cố định và một thời hạn. Toàn lô cần được xử lý và kiểm tra xong chậm nhất lúc bảy giờ. Có thể tính lùi từ thời hạn nếu biết tốc độ, thời gian khởi động và bước kiểm tra cuối.",
        "Việc thứ hai phục vụ các yêu cầu tương tác. Một lô đã hoàn tất không chứng minh cổng chịu được đợt tra cứu lúc bảy giờ. Cần đo độ trễ và tỷ lệ lỗi dưới tải tương ứng với người tra cứu. Trong phần vấn đáp sau, bạn sẽ tính cho lô và nêu phép đo riêng cho cổng.")),
    Scene("Bạn có một phút để trình bày phương án",
          "Đề vấn đáp tự biên soạn · D23 §1.5, §2.2  |  Số liệu giả định", "oral",(
        "Đề như sau. Có bốn trăm tám mươi phiếu. Hai tiến trình có thể chia đều việc, mỗi tiến trình xử lý sáu phiếu mỗi phút. Cả hai khởi động đồng thời trong năm phút. Sau khi xử lý xong hết, cần năm phút kiểm tra. Ba giai đoạn nối tiếp, không có phí tổn khác. Hạn chót là bảy giờ. Trong một phút, hãy phân loại hai công việc, tính giờ bắt đầu muộn nhất và nói cách kiểm chứng cho cả lô lẫn cổng tra cứu. Nếu đã nói xong, bạn có thể chuyển sang chương lời giải mẫu.",
        ),pause_seconds=60),
    Scene("Nghe một câu trả lời mẫu trọn ý",
          "Đối chiếu lời giải · Đề cương D23 §1.5, §2.2", "oral-solution",(
        "Em xem in phiếu là công việc theo lô có hạn hoàn tất, còn tra cứu là công việc tương tác. Với lô đang xét, hai tiến trình chạy đồng thời và chia đều nên tổng tốc độ là mười hai phiếu mỗi phút.",
        "Bốn trăm tám mươi chia mười hai bằng bốn mươi phút xử lý. Cộng năm phút khởi động cho cả cụm và năm phút kiểm tra cuối, tổng cộng năm mươi phút. Lấy bảy giờ trừ năm mươi phút được sáu giờ mười. Đó là giờ bắt đầu muộn nhất theo đúng giả thiết.",
        "Nếu có biến động hoặc cần dự phòng, em sẽ khởi động sớm hơn và theo dõi số phiếu đã xử lý. Chậm nhất lúc bảy giờ, em xác nhận đủ bốn trăm tám mươi phiếu hợp lệ. Với cổng tra cứu, em dùng dữ liệu thử để đo thời gian trả kết quả và tỷ lệ lỗi dưới tải dự kiến.")),
    Scene("Tự chấm lời nói bằng bốn bằng chứng",
          "Thang tự chấm minh họa · Mỗi ý đạt 1 điểm", "oral-rubric",(
        "Bây giờ chấm lời vừa nói theo bốn ý, mỗi ý một điểm. Một điểm cho việc phân biệt thời hạn của lô và độ trễ của cổng. Một điểm cho phép tính tốc độ hai tiến trình và bốn mươi phút xử lý. Có đơn vị đi kèm thì người nghe mới theo được.",
        "Điểm thứ ba dành cho việc cộng đủ hai giai đoạn năm phút và nêu được giờ bắt đầu muộn nhất là sáu giờ mười. Nếu bạn nói sáu giờ hai mươi, tức là mới dành bốn mươi phút cho phần xử lý, còn thiếu thời gian khởi động và đối chiếu.",
        "Điểm thứ tư dành cho một phép kiểm ở mỗi loại công việc: kiểm đủ số phiếu với lô và đo độ trễ dưới tải với cổng. Dùng bảng tự chấm dưới video để ghi lại những ý mình đã thực sự nói. Chọn một ý còn thiếu rồi trình bày lại câu ấy bằng lời của bạn.")),
    Scene("Biến thể khi chỉ còn một tiến trình",
          "Tự luyện · Đề cương D23 §1.5, §2.2", "quiz",(
        "Giám khảo thay một dữ kiện. Chỉ còn một tiến trình chạy sáu phiếu mỗi phút ngay từ đầu. Các con số khác giữ nguyên. Giờ khởi động muộn nhất là mấy giờ để vẫn kịp bảy giờ?",
        "Đáp án A, năm giờ ba mươi. Một tiến trình cần tám mươi phút cho bốn trăm tám mươi phiếu. Cộng năm phút khởi động và năm phút kiểm tra thành chín mươi phút. Trừ chín mươi phút khỏi bảy giờ được năm giờ ba mươi. Nếu đã bắt đầu muộn hơn mốc này, cần thay đổi nguồn lực hay thời hạn đã thỏa thuận."),
        ("05:30","05:40","06:10"),0,
        question="480 phiếu, 1 tiến trình × 6 phiếu/phút. Khởi động 5 phút, kiểm cuối 5 phút. Hạn 07:00. Muộn nhất bắt đầu khi nào?",
        pause_seconds=9)]

PRACTICUM_FILMS={
    "cach-ly-hai-lop":("Hai lớp dùng hai VM: ai được phục hồi bản chụp?","CHƯƠNG 4  /  CÁCH LY MÁY ẢO",isolation),
    "van-dap-bay-gio":("Vấn đáp một phút: kịp công bố phiếu lúc 07:00","CHƯƠNG 1  /  VẤN ĐÁP ỨNG DỤNG",oral),
}
