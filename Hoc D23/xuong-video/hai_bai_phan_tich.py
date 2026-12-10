"""Hai bài phân tích số liệu. Mỗi bước của lời đọc tương ứng một trạng thái hình."""
from scene import Scene


speed = [
    Scene("Chia phần nào của 60 phút cho bốn?", "Đề cương D23, tr. 4 · §2.2  |  Đo đạc giả định", "baseline", (
        "Bạn có một giờ để xuất toàn bộ phiếu dự thi. Chạy trên một lõi vừa hết sáu mươi phút. Tổ vận hành mời bạn dùng bốn lõi. Hãy ghi dự đoán của mình: mười lăm, hai mươi bốn, hay vẫn sáu mươi phút? Dữ kiện cần nhìn đầu tiên là các bước phụ thuộc vào nhau như thế nào.",
        "Bước đầu kiểm tra danh sách mất mười hai phút. Giả sử bước ấy phải chạy tuần tự và phải hoàn tất trước khi xuất phiếu. Bước sau kết xuất nhiều phiếu độc lập mất bốn mươi tám phút trên một lõi. Vạch ngăn trên thanh thời gian đánh dấu lúc các phiếu có thể bắt đầu chạy.",
        "Khi chuyển sang bốn lõi, chỉ phần kết xuất có thể chia đều. Mười hai phút kiểm tra vẫn nằm nguyên ở đầu trục. Ta đang xét cùng danh sách, cùng số phiếu, các lõi có tốc độ bằng nhau và lượt đầu tạm bỏ qua chi phí phối hợp.")),
    Scene("Bốn lõi làm xong một lô trong bao lâu?", "Đề cương D23 · §2.2  |  Cùng một khối lượng công việc", "lanes", (
        "Hãy đọc mỗi hàng như lịch làm việc của một lõi. Trong mười hai phút đầu, lõi thứ nhất kiểm tra danh sách. Các lõi còn lại chưa thể in phiếu vì chưa có đầu vào hợp lệ. Đó là lý do các đoạn đầu của ba hàng bên dưới để trống.",
        "Ở phút thứ mười hai, bốn lõi cùng nhận việc. Chia đều bốn mươi tám phút công cho bốn lõi, mỗi lõi làm thêm mười hai phút. Các đoạn nằm chồng theo chiều dọc vì chúng diễn ra cùng lúc. Muốn biết cả lô hoàn tất khi nào, đọc điểm kết thúc xa nhất trên trục ngang.",
        "Điểm ấy là phút hai mươi bốn. Tăng tốc bằng thời gian trên một lõi chia thời gian trên bốn lõi: sáu mươi chia hai mươi bốn bằng hai phẩy năm lần. Nếu ghi mười lăm phút, bạn vừa chia cả phần kiểm tra tuần tự cho bốn.")),
    Scene("Thêm lõi mang lại ít phút hơn ở lần sau", "Đề cương D23 · §2.2  |  Minh họa định luật Amdahl", "ceiling", (
        "Giữ nguyên lô phiếu và bỏ qua chi phí phối hợp. Với hai lõi, phần in còn hai mươi bốn phút, nên tổng là ba mươi sáu. Với bốn lõi, ta đã tính tổng hai mươi bốn. Khi tăng từ hai lên bốn lõi, tiết kiệm được mười hai phút.",
        "Với tám lõi, phần in còn sáu phút. Cộng mười hai phút tuần tự được mười tám. Lần nhân đôi từ bốn lên tám chỉ tiết kiệm sáu phút. Đếm số lõi tăng gấp đôi chưa cho biết thời gian đầu cuối sẽ giảm bao nhiêu.",
        "Ngay cả khi phần in tiến sát không phút, cả lô vẫn cần mười hai phút kiểm tra. Trong mô hình lý tưởng, giới hạn tăng tốc là sáu mươi chia mười hai, bằng năm lần. Với hữu hạn lõi và phần in dương, ta ở dưới giới hạn ấy. Đó là ý nghĩa của định luật Amdahl cho một bài toán có kích thước cố định.")),
    Scene("Số đo thực tế đảo chiều lựa chọn", "Đề cương D23 · §2.2–2.3  |  Số liệu phối hợp giả định", "overhead", (
        "Bây giờ phần chia việc và thu kết quả có thời gian riêng. Phép đo trong ví dụ cho thấy dùng bốn lõi tốn thêm một phút phối hợp nối tiếp. Tổng thời gian đoán theo mô hình là mười hai phút kiểm tra, mười hai phút in và một phút phối hợp: hai mươi lăm phút.",
        "Ở tám lõi, giả sử chi phí phối hợp đo được tăng lên tám phút. Cộng mười hai phút kiểm tra, sáu phút in và tám phút phối hợp. Tổng là hai mươi sáu phút. Dù phần in nhanh hơn sáu phút, phần phối hợp lại tăng bảy phút.",
        "Nếu mục tiêu là hoàn tất đúng một lô sớm nhất trong hai cấu hình đã cho, chọn bốn lõi. Đây là kết luận theo số đo của lô này. Nếu mục tiêu đổi thành số lô hoàn thành mỗi giờ, phải đo thông lượng với nhiều lô, vì một lô riêng lẻ và nhiều lô chạy xen kẽ là hai phép thử khác nhau.")),
    Scene("Tự giải với một lô phiếu khác", "Tự luyện theo đề cương D23 · §2.2", "quiz", (
        "Lô khác có tám phút tuần tự và ba mươi hai phút công có thể chia đều. Dùng bốn lõi tốn thêm hai phút phối hợp nối tiếp. Tổng thời gian của một lô là bao nhiêu? Hãy tính trước khi xem lời giải.",
        "Đáp án B, mười tám phút. Giữ nguyên tám phút tuần tự, lấy ba mươi hai chia bốn được tám phút in, rồi cộng hai phút phối hợp. Nếu ra mười phút, bạn đã chia cả bốn mươi phút cho bốn và bỏ chi phí phối hợp. Nếu ra mười sáu, bạn đã tách đúng hai phần nhưng còn thiếu hai phút cuối."),
        ("10 phút","18 phút","16 phút"),1,
        question="8 phút tuần tự + 32 phút công chia đều cho 4 lõi + 2 phút phối hợp. Cả lô cần bao lâu?",
        pause_seconds=9)]


interop = [
    Scene("Một hồ sơ nộp sớm lại bị đánh dấu muộn", "Đề cương D23, tr. 4 · §1.3  |  Tình huống tự biên soạn", "receipt", (
        "Hai trường dùng hai hệ thống đám mây để xét học bổng chung. Trường A ghi lúc nhận hồ sơ, trường B nhập bản ghi để xét hạn. Mai nộp lúc không giờ mười lăm ngày hai tháng mười hai, theo giờ đi trước giờ quốc tế bảy tiếng. Màn hình bên A báo đã nhận.",
        "Hạn chót thống nhất là mười bảy giờ ba mươi theo giờ quốc tế, ngày một tháng mười hai. Máy bên B báo đã đọc được bản ghi, nhưng màn hình lại xếp Mai vào nhóm quá hạn. Hai đồng hồ đang dùng hai cách biểu diễn thời gian. Bạn hãy thử tự quy đổi trước.",
        "Muốn hai hệ thống phối hợp, phải kiểm tra cả kết quả nghiệp vụ. Ở đây tiêu chí kiểm thử là cùng kết luận đúng hạn hay quá hạn cho cùng hồ sơ. Một thông báo đã nhận chỉ xác nhận một bước trong hành trình.")),
    Scene("Trừ bảy giờ và nhớ lùi ngày", "Đề cương D23 · §1.3  |  Đối chiếu RFC 3339 §4.2", "clocks", (
        "Ta đưa giờ nhận hồ sơ về cùng trục với hạn chót. Từ không giờ mười lăm ngày hai, trừ bảy giờ. Lùi qua nửa đêm thì lịch phải lùi một ngày. Kết quả là mười bảy giờ mười lăm ngày một tháng mười hai theo giờ quốc tế.",
        "So hai mốc trên cùng trục: hồ sơ đến lúc mười bảy giờ mười lăm, còn hạn là mười bảy giờ ba mươi. Mai sớm mười lăm phút. Ở đây chữ Z sau giờ biểu thị độ lệch bằng không so với giờ quốc tế.",
        "Nếu bên B bỏ phần cộng bảy và diễn giải không giờ mười lăm là giờ quốc tế, nó sẽ đặt hồ sơ sang ngày hai. Thời điểm sai muộn hơn hạn sáu giờ bốn mươi lăm phút. Cách sửa là thống nhất ý nghĩa của trường thời gian và thực hiện chuyển đổi có giữ đúng ngày.")),
    Scene("Mã 041 thuộc về sinh viên nào?", "Đề cương D23 · §1.3  |  Ví dụ về định danh và quyền", "ids", (
        "Còn một lỗi dù hai bên đã thống nhất giờ. Giả sử cả hai trường đều cấp mã nội bộ không bốn một cho hai người khác nhau. Mã có số không ở đầu và quy ước của ví dụ yêu cầu giữ nguyên chuỗi ba ký tự.",
        "Khi ghép dữ liệu, dùng cả mã trường cấp và mã sinh viên, hoặc thống nhất một định danh chung. Cặp trường A và không bốn một xác định Mai. Cặp trường B và không bốn một xác định Bình. Nếu ép chuỗi thành số bốn mươi mốt rồi bỏ tên trường, hai đối tượng sẽ không còn phân biệt được.",
        "Sau khi nhận diện đúng người, ứng dụng còn phải đối chiếu quyền của người đang xem với hồ sơ được phân công. Một giao diện nhận đúng bản ghi chưa chứng minh được một thành viên hội đồng chỉ thấy các hồ sơ mình được phép đọc.")),
    Scene("Ba hồ sơ thử và một quyết định ở ranh giới", "Đề cương D23 · §1.3  |  Quy tắc xét hạn do ví dụ quy định", "boundary", (
        "Hai trường thỏa thuận hồ sơ đến đúng thời điểm đóng cổng vẫn được nhận. Tất cả mốc trên bảng bây giờ dùng cùng giờ quốc tế. Hãy viết kết quả mong đợi trước khi gửi các bản ghi thử.",
        "Trước hạn một giây phải được nhận. Đúng hạn cũng phải được nhận theo quy ước vừa nêu. Sau hạn một giây phải bị xếp muộn. Nếu hai bên đều đọc được ba bản ghi nhưng khác nhau ở hàng giữa, có thể một bên dùng phép so sánh nhỏ hơn còn bên kia dùng nhỏ hơn hoặc bằng.",
        "Các phép kiểm này đánh giá khả năng hai hệ đang cùng vận hành trao đổi và hiểu dữ liệu. Một câu hỏi khác là có chuyển toàn bộ ứng dụng sang nhà cung cấp mới được không. Khi ấy cần thử chuyển dữ liệu, triển khai mã, thay dịch vụ phụ thuộc và chạy lại công việc. Hai câu hỏi cần hai loại bằng chứng.")),
    Scene("Tự giải với một thời điểm còn mơ hồ", "Tự luyện theo đề cương D23 · §1.3", "quiz", (
        "Bên gửi chỉ ghi không giờ mười lăm ngày hai tháng mười hai. Hợp đồng dữ liệu chưa chỉ rõ múi giờ và bản ghi không có độ lệch. Bạn sẽ xử lý thế nào trước khi ra quyết định quá hạn?",
        "Chọn C. Yêu cầu thống nhất múi giờ hoặc độ lệch và cách xử lý bản ghi thiếu thông tin, rồi thử ở ba mốc quanh hạn. Tự lấy múi giờ của máy nhận sẽ cho kết quả khác khi triển khai sang nơi khác. Việc xử lý thành công về mặt cú pháp cũng chưa cung cấp ý nghĩa thời gian còn thiếu."),
        ("Lấy múi giờ của máy đang nhập.","Chấp nhận mọi hồ sơ đọc được.","Xác định quy ước múi giờ và thử quanh mốc hạn."),2,
        question="Hồ sơ ghi 00:15 ngày 02/12, thiếu độ lệch và quy ước múi giờ. Cần làm gì trước khi xét hạn?",
        pause_seconds=9)]


ANALYSIS_FILMS = {
    "tang-toc":("Vì sao tám lõi có thể chậm hơn bốn?","CHƯƠNG 2  /  KIẾN TRÚC SONG SONG",speed),
    "lien-dieu-hanh":("Hai trường, một hạn nộp và hai chiếc đồng hồ","CHƯƠNG 1  /  LIÊN ĐIỀU HÀNH",interop),
}
