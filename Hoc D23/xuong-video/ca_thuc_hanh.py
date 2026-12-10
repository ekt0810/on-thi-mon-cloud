"""Bốn bài thực hành theo đề cương: diễn giải dấu vết, tính toán và chữa đề."""
from scene import Scene


hosts = [
    Scene("Đặt hai bản sao lên hai máy đã đủ chưa?", "Cloud_Lect02 · tr. 15, 18–22, 24  |  Sơ đồ giả định", "racks", (
        "Trong ca trực hôm nay, bạn có hai tiến trình phục vụ tra cứu lịch thi. Quản trị viên nói mỗi tiến trình đã nằm trên một máy vật lý riêng. Mục tiêu của trường là sinh viên vẫn tra được lịch nếu một tủ máy mất điện. Thông tin hiện có đã đủ để kết luận chưa?",
        "Trong phương án đang vẽ, máy H một và máy H hai cùng cắm vào nguồn của tủ A. Khi nguồn ấy ngừng cấp điện, cả hai tiến trình đều dừng. Việc tách máy xử lý được lỗi riêng của một máy, nhưng hai máy vẫn có chung thành phần gây lỗi.",
        "Dời bản sao thứ hai sang tủ B với nguồn độc lập trong giả thiết đề bài. Khi A mất điện, B còn một tiến trình. Ta mới bảo vệ được lớp tính toán trước sự cố đã nêu. Tiếp tục tra tuyến mạng, kho lịch thi, cơ chế chuyển hướng và công suất còn lại trước khi cam kết dịch vụ vẫn dùng được.")),
    Scene("Đọc đúng hai loại yêu cầu trong nhật ký", "Cloud_Lect02 · tr. 49, 53–57  |  Đề cương §2.1, §2.4", "steps", (
        "Quản trị viên yêu cầu tạo thêm một máy. Hệ thống quản lý kiểm tra quyền và hạn mức, chọn nơi đặt máy rồi ghi nhận trạng thái. Đây là luồng điều khiển, vì mục tiêu là thay đổi cấu hình cung cấp dịch vụ.",
        "Sinh viên mở cổng để xem lịch. Yêu cầu đến ứng dụng, ứng dụng đọc dữ liệu rồi phản hồi. Đây là luồng dữ liệu của công việc. Hai luồng có thể đi chung một phần mạng vật lý. Phân loại theo việc yêu cầu đang làm.",
        "Nếu bộ điều khiển tạm ngừng, hệ thống cụ thể có thể vẫn cho sinh viên đọc từ máy đang chạy dù quản trị viên chưa thể tạo máy mới. Hãy kiểm tra hai thao tác độc lập. Việc tạo máy thành công cũng chưa chứng minh sinh viên lấy được lịch."),
        (("Tạo máy","Quản trị → bộ điều khiển → cấp tài nguyên."),("Tra lịch","Sinh viên → dịch vụ → kho lịch thi."),("Hai phép kiểm","Tạo tài nguyên thử; tra một lịch đã biết kết quả."))),
    Scene("Tại sao gửi lại có thể tạo hai lần ghi?", "Đề cương tr. 4 · §2.3  |  Tình huống hệ thống phân tán", "steps", (
        "Chuyển sang thao tác đăng ký ca thi. Hệ thống đã ghi yêu cầu mang mã R bốn mươi hai, nhưng phản hồi chưa tới máy khách. Nhìn từ máy khách, hết thời gian chờ chỉ cho biết chưa nhận được kết quả.",
        "Nếu coi lần gửi lại là một lệnh mới, ứng dụng có thể ghi hai bản. Một thiết kế là gắn mã thao tác ổn định cho các lần thử của cùng một đăng ký. Dịch vụ lưu kết quả cùng với việc ghi nhận mã, trong một thao tác nhất quán.",
        "Khi thấy lại cùng mã và cùng nội dung, dịch vụ có thể trả kết quả đã ghi. Nếu cùng mã mà dữ liệu khác, cần báo xung đột. Khi trả bài, hãy mô tả điều gì xảy ra nếu lỗi đến ngay giữa hai lần ghi; đó là lý do phải bảo đảm tính nhất quán."),
        (("Lần gửi 1","Mã R42 → máy chủ ghi thành công; phản hồi đến muộn."),("Lần thử lại","Cùng R42, cùng đăng ký → tra kết quả đã ghi."),("Khác nội dung","Cùng mã nhưng khác đăng ký → báo xung đột."))),
    Scene("Tự giải: còn một bản sao ở tủ B", "Tự luyện · Đề cương §2.1, §2.3–2.5", "quiz", (
        "Tủ A đã tắt. Bản sao ứng dụng tại B còn chạy, nhưng cả hai bản sao chỉ biết một kho lịch nằm tại A. Điều gì có thể kết luận từ dữ kiện này?",
        "Chọn B. Tiến trình còn hoạt động chỉ chứng minh phần tính toán ấy còn sống. Đọc lịch vẫn cần một nguồn dữ liệu sử dụng được. Muốn chứng minh khả năng chịu lỗi, phải vẽ đủ đường từ yêu cầu người dùng đến dữ liệu và kiểm tra đầu cuối khi thành phần đã nêu ngừng hoạt động."),
        ("Tra lịch chắc chắn thành công.","Có tiến trình sống nhưng yêu cầu đọc vẫn có thể thất bại.","Chỉ cần tăng bộ nhớ máy B."),1,
        question="Tủ A mất điện. Ứng dụng ở B còn chạy nhưng kho lịch duy nhất ở A. Ta có thể kết luận điều gì?")]


network = [
    Scene("Một tệp 12 MB đi qua đường truyền 24 Mb/s", "Đề cương tr. 5 · §3.1  |  Cloud_Lect01 · tr. 18  |  Số liệu giả định", "maths", (
        "Sinh viên tải lên một tệp mười hai mê ga bai. Tốc độ truyền nội dung hiệu dụng là hai mươi bốn mê ga bít mỗi giây. Bạn thử ước lượng phần thời gian chỉ dành cho nội dung trước khi nhìn kết quả.",
        "Đơn vị kích thước và tốc độ đang khác nhau. Một bai có tám bít. Theo hệ thập phân, mười hai mê ga bai tương ứng chín mươi sáu mê ga bít. Giữ đơn vị ngay bên cạnh con số để tự kiểm tra phép đổi.",
        "Lấy chín mươi sáu mê ga bít chia hai mươi bốn mê ga bít mỗi giây. Đơn vị bít triệt tiêu, còn bốn giây. Kết quả chỉ mô tả phần truyền nội dung trong giả thiết đã cho. Đến đây chưa đủ dữ kiện để nói ứng dụng báo thành công sau bốn giây."),
        (("Kích thước và tốc độ","12 MB      ·      24 Mb/s"),("Đổi sang cùng đơn vị","12 × 8 = 96 Mb"),("Thời gian truyền","96 Mb ÷ 24 Mb/s = 4 s"))),
    Scene("Đọc bốn mốc thời gian của một yêu cầu", "Đề cương tr. 5 · §3.1–3.2  |  Vệt đo giả định", "trace", (
        "Giả sử các mốc được đo trên một trục thời gian đã đồng bộ, các giai đoạn diễn ra nối tiếp. Bấm nộp ở giây số không. Bắt đầu truyền ở giây thứ hai. Như vậy hai giây đầu chưa chuyển nội dung tệp.",
        "Truyền xong ở giây thứ sáu, khớp bốn giây vừa tính. Ghi và xác nhận xong ở giây thứ chín. Phần sau truyền mất ba giây. Tổng là hai cộng bốn cộng ba, bằng chín giây.",
        "Nếu chỉ tăng tốc phần truyền gấp đôi và giữ mọi phần khác, truyền mất hai giây. Toàn yêu cầu giảm còn bảy giây. Một cách tự kiểm tra: tiết kiệm hai giây ở một chặng thì tổng cũng chỉ bớt hai giây."),
        (("Chờ","2 s"),("Truyền","4 s"),("Ghi, xác nhận","3 s"))),
    Scene("Cả lớp dùng chung một đường kết nối", "Cloud_Lect02 · tr. 20, 28  |  Đề cương §3.1", "maths", (
        "Bây giờ hai người cùng tải lên hai tệp bằng nhau. Giả sử đường truyền chỉ có tổng cộng hai mươi bốn mê ga bít mỗi giây, chia đều trong toàn bộ thời gian truyền và cả hai cùng bắt đầu.",
        "Mỗi người được mười hai mê ga bít mỗi giây. Với tệp chín mươi sáu mê ga bít, mỗi tệp truyền trong tám giây. Nếu lấy nguyên tốc độ của đường chung cho từng người, bạn đã tính một năng lực gấp đôi năng lực thực có.",
        "Trong mạng thật, hai người có thể bắt đầu lệch nhau, tốc độ có thể thay đổi và nhiều chặng có thể chồng lấp. Muốn suy ra thời gian chờ đầu cuối, đo đủ các mốc thay vì cộng các khoảng không độc lập."),
        (("Năng lực dùng chung","24 Mb/s cho 2 người đang truyền"),("Phần mỗi người","24 ÷ 2 = 12 Mb/s"),("Mỗi tệp 12 MB","96 ÷ 12 = 8 s phần truyền"))),
    Scene("Tự giải: nhân đôi tốc độ một lần nữa", "Tự luyện · Đề cương §3.1", "quiz", (
        "Quay về một người dùng. Lần này đường truyền có tốc độ hiệu dụng bốn mươi tám mê ga bít mỗi giây, thời gian chờ đầu là hai giây và xử lý sau truyền là năm giây. Tệp vẫn có mười hai mê ga bai. Bao lâu mới nhận xác nhận, nếu các giai đoạn nối tiếp?",
        "Chọn C. Phần truyền cần chín mươi sáu chia bốn mươi tám, bằng hai giây. Cộng hai giây chờ đầu và năm giây sau truyền được chín giây. Nếu bạn chọn hai, bạn vừa tính đúng một chặng nhưng trả lời thiếu phạm vi của câu hỏi."),
        ("2 giây","7 giây","9 giây"),2,
        question="Tệp 12 MB, tốc độ 48 Mb/s, chờ trước 2 giây và xử lý sau 5 giây. Các đoạn nối tiếp. Tổng là bao lâu?")]


shared = [
    Scene("Hai người sửa cùng một tệp lịch coi thi", "Đề cương tr. 5 · §3.3  |  Ví dụ tự biên soạn", "edits", (
        "Tệp lịch coi thi có hai ô: phòng A và phòng B, hiện đều trống. Mai và Nam cùng mở phiên bản bảy của tệp. Mỗi người chỉ sửa một ô nhưng chương trình lưu lại toàn bộ bản họ đang giữ. Hãy đoán giá trị cuối của hai ô.",
        "Mai điền tên mình vào phòng A rồi lưu. Kho chung nhận bản tám, trong đó phòng A có Mai và phòng B còn trống. Bản mà Nam đã mở trước đó vẫn thể hiện hai phòng trống.",
        "Nam điền tên mình vào phòng B trên bản cũ rồi lưu toàn bộ mà không kiểm tra phiên bản. Kết quả là phòng B có Nam nhưng phòng A lại trống. Hai người sửa hai ô khác nhau mà dữ liệu vẫn mất, vì đơn vị ghi thực tế là cả tệp.")),
    Scene("Đổi một điều kiện ở thời điểm ghi", "Đề cương tr. 5 · §3.3  |  Minh họa kiểm tra phiên bản", "guard", (
        "Làm lại từ lúc cả hai đọc bản bảy. Mai gửi nội dung và điều kiện chỉ ghi nếu phiên bản hiện tại vẫn là bảy. Kho thực hiện việc kiểm tra điều kiện cùng với cập nhật như một thao tác nguyên tử: lần ghi của Mai thành công, thành bản tám.",
        "Nam cũng gửi điều kiện bảy nhưng kho đang ở tám. Yêu cầu bị từ chối do xung đột. Nếu chỉ hỏi kho đang ở bản nào rồi ghi riêng sau đó, người khác có thể chen vào giữa. Vì vậy điều kiện phải gắn với chính thao tác ghi.",
        "Nam tải lại bản tám, giữ thay đổi của Mai, thêm tên Nam vào ô còn trống rồi ghi với điều kiện tám. Hai ô đều có tên trong bản chín. Nếu hai người cùng chọn một phòng, quy tắc nghiệp vụ phải quyết định ai có quyền giữ chỗ; không tự ghép hai thay đổi xung đột.")),
    Scene("Khi nào ứng dụng cần giao diện tệp chung?", "Đề cương tr. 5 · §3.2–3.3  |  Cloud_Lect05 · tr. 13–15, 19", "steps", (
        "Một ứng dụng cũ mở tệp bằng đường dẫn chung và dùng khóa khi chỉnh sửa. Trước hết phải hỏi hệ thống cung cấp được những thao tác gì: đọc, ghi, đổi tên và ngữ nghĩa khóa mà các tiến trình cùng tuân thủ.",
        "Kho đối tượng truy xuất bằng khóa và có thể hỗ trợ lưu phiên bản. Việc tên khóa có dấu gạch chéo hoặc có nhiều phiên bản không tự cung cấp đầy đủ các thao tác tệp mà phần mềm cũ cần.",
        "Một ổ khối gắn cho máy cung cấp các khối đọc ghi. Chia sẻ thiết bị khối cho nhiều máy chỉ phù hợp khi có lớp quản lý phối hợp tương ứng. Để kiểm chứng, chạy đúng tình huống hai người sửa đồng thời trên dữ liệu thử và đối chiếu cả hai giá trị cuối."),
        (("Ứng dụng","Cần đường dẫn chung và cơ chế khóa thích hợp."),("Kho đối tượng","Tên khóa và phiên bản mô tả đối tượng."),("Ổ khối","Ứng dụng cần thêm lớp quản lý hệ thống tệp và phối hợp."))),
    Scene("Tự giải: dữ liệu đã có ba bản lưu", "Tự luyện · Đề cương §3.2–3.3", "quiz", (
        "Kho giữ ba phiên bản gần nhất của tệp lịch. Mục tiêu là ngăn chương trình ghi đè âm thầm thay đổi của đồng nghiệp ngay tại lúc lưu. Biện pháp nào giải quyết đúng mục tiêu?",
        "Chọn A. Ghi kèm phiên bản kỳ vọng và kiểm tra nguyên tử cho phép từ chối bản đã cũ trước khi ghi đè. Lưu nhiều phiên bản giúp điều tra hay khôi phục sau sự việc. Băng thông lớn có thể rút ngắn lúc truyền nhưng không đặt ra quy tắc phối hợp."),
        ("Kiểm tra phiên bản kỳ vọng ngay trong thao tác ghi.","Chỉ tăng số phiên bản giữ lại.","Chỉ tăng tốc độ mạng."),0,
        question="Kho đã giữ ba phiên bản. Làm sao ngăn một bản sửa cũ âm thầm ghi đè thay đổi của người khác?")]


mock = [
    Scene("Đề tổng hợp: mở cổng nhận hồ sơ học bổng", "Đề tự biên soạn · Bám đề cương tr. 4–5", "steps", (
        "Hãy lấy giấy và trình bày như đang thi tự luận. Trường tự viết mã nhận hồ sơ nhưng không muốn quản lý hệ điều hành. Cổng bình thường nhận ba mươi hồ sơ mỗi phút và có lúc tăng lên một trăm ba mươi. Mỗi máy xử lý được năm mươi hồ sơ mỗi phút trong điều kiện thử.",
        "Mỗi hồ sơ có một tệp chứng minh thu nhập mười mê ga bai. Giả sử một người truyền nội dung với tốc độ hiệu dụng bốn mươi mê ga bít mỗi giây. Người nộp chỉ được xem hồ sơ của mình, hội đồng chỉ xem các hồ sơ được phân công.",
        "Bạn có bốn việc: chọn mô hình và nêu căn cứ, tính công suất cho giờ cao điểm, tính phần truyền và chọn cách lưu, sau cùng là nêu cách bảo vệ và kiểm chứng. Tạm dừng tại đây để viết lời giải trong hai phút. Hãy ghi đơn vị bên cạnh mỗi con số."),
        (("Dịch vụ","Trường tự viết mã, muốn nền tảng quản lý hệ điều hành."),("Công suất","Tải 30 → 130 hồ sơ/phút. Mỗi máy xử lý 50 hồ sơ/phút."),("Tệp và quyền","10 MB qua 40 Mb/s. Người nộp và hội đồng có phạm vi khác nhau."))),
    Scene("Ý 1 và 2: chọn mô hình và tính công suất", "Cloud_Lect02 · tr. 7, 28, 36–43  |  Dữ kiện của đề", "maths", (
        "Ý thứ nhất: nền tảng như một dịch vụ phù hợp giả thiết trường triển khai mã của mình và giao phần vận hành môi trường chạy cho nhà cung cấp. Nêu tiếp một trách nhiệm còn ở trường: chẳng hạn quản lý dữ liệu và phân quyền trong ứng dụng.",
        "Ý thứ hai: một trăm ba mươi chia năm mươi bằng hai phẩy sáu. Cần tối thiểu ba đơn vị xử lý tương đương trong giả thiết tải chia đều. Hai máy chỉ được một trăm, thiếu ba mươi mỗi phút.",
        "Nếu đề bổ sung điều kiện vẫn phải đủ công suất khi mất một máy, ba máy ban đầu sẽ chỉ còn hai. Cần ít nhất bốn máy để sau khi mất một vẫn còn ba. Điều kiện này mới được bổ sung, nên hãy tách đáp án cơ bản và đáp án khi yêu cầu thay đổi."),
        (("Mô hình","PaaS · trường quản lý mã ứng dụng và quyền trên dữ liệu"),("Đỉnh tải","130 ÷ 50 = 2,6 → tối thiểu 3 máy"),("Nếu phải chịu mất 1 máy","4 − 1 = 3 máy còn lại → 150 hồ sơ/phút"))),
    Scene("Ý 3: đặt tệp ở đâu và mất bao lâu?", "Cloud_Lect05 · tr. 13, 19  |  Đề cương §3.1–3.3", "maths", (
        "Một tệp chứng minh có thể là một đối tượng trong kho dùng cho hồ sơ, có khóa gắn với mã hồ sơ. Cơ sở dữ liệu ứng dụng giữ quan hệ giữa người nộp, hồ sơ và khóa tệp. Nhờ vậy ứng dụng biết tìm đúng tệp để trả cho người được phép.",
        "Đổi mười mê ga bai thành tám mươi mê ga bít. Chia cho bốn mươi mê ga bít mỗi giây, thời gian truyền nội dung là hai giây. Viết rõ ta đang xét một người dùng với tốc độ hiệu dụng đã biết.",
        "Nếu cần thời gian từ lúc bấm nộp đến lúc nhận xác nhận, còn phải có số liệu về thiết lập, hàng đợi, kiểm tra và ghi. Cũng cần làm rõ khi nào ảnh và hồ sơ liên kết đều đã ghi đủ để báo thành công. Đây là chỗ một đáp án biết tính có thể thành một đáp án biết thiết kế."),
        (("Mối liên hệ","Hồ sơ → khóa → tệp chứng minh"),("Thời gian truyền","10 MB × 8 ÷ 40 Mb/s = 2 s"),("Xác nhận hoàn tất","Kiểm quyền, ghi tệp và ghi hồ sơ liên kết thành công."))),
    Scene("Ý 4: kiểm tra cả kết quả cho phép và từ chối", "Cloud_Lect04 · tr. 10, 36–39, 44  |  Đề cương §4.1–4.3", "steps", (
        "Nêu một tài sản và một rủi ro cụ thể: tệp chứng minh thu nhập có thể bị người ngoài hội đồng xem. Ứng dụng phải kiểm quyền trên từng hồ sơ, bảo vệ đường truyền và giới hạn quyền đọc ở kho lưu trữ.",
        "Với dữ liệu thử, xác nhận người nộp đọc được hồ sơ của mình và thành viên hội đồng đọc được hồ sơ được phân công. Sau đó dùng một tài khoản thử ở ngoài phạm vi để xác nhận hệ thống từ chối. Không ghi nội dung tệp nhạy cảm vào nhật ký kiểm tra.",
        "Cuối bài, giải thích cách biết thông tin vẫn đúng và dùng được. Khôi phục một hồ sơ thử từ bản sao, đối chiếu dữ liệu đã biết, mở đúng tệp và thử chính sách quyền. Tự đối chiếu bốn ý: căn cứ chọn mô hình, phép tính công suất, đơn vị và phạm vi thời gian, cuối cùng là phép kiểm có kết quả mong đợi."),
        (("Tài sản và quyền","Tệp thu nhập; quyền gắn với người nộp hoặc phân công."),("Kiểm thử quyền","Hai trường hợp hợp lệ, một trường hợp ngoài phạm vi."),("Khôi phục thử","Đọc đúng hồ sơ, đúng tệp, đúng quyền."))),
    Scene("Biến thể cuối: đổi một giả thiết", "Tự luyện tổng hợp · Đề cương chương 1–4", "quiz", (
        "Đề thay đổi. Ở giờ cao điểm còn một trăm hồ sơ mỗi phút, mỗi máy vẫn phục vụ năm mươi. Hệ thống phải giữ công suất ấy khi mất bất kỳ một máy xử lý. Bỏ qua nút thắt khác, cần ít nhất mấy máy trước sự cố?",
        "Chọn B, ba máy. Sau khi mất một còn hai máy, tổng công suất bằng một trăm. Hai máy lúc đầu chỉ còn một sau sự cố. Bốn máy thỏa yêu cầu nhưng chưa phải số tối thiểu. Đáp án đúng cần kèm điều kiện các thành phần còn lại đủ năng lực, nếu không tổng công suất lý thuyết không bảo đảm thời gian đáp ứng."),
        ("2 máy","3 máy","4 máy"),1,
        question="Tải 100 hồ sơ/phút, mỗi máy xử lý 50. Sau khi mất 1 máy vẫn phải đủ công suất. Ban đầu cần ít nhất mấy máy?")]

CASE_FILMS = {
    "mien-loi":("Từ tủ máy mất điện đến yêu cầu ghi hai lần","CHƯƠNG 2  /  HỆ PHÂN TÁN",hosts),
    "do-tre":("Tìm năm giây nằm ngoài đường truyền","CHƯƠNG 3  /  MẠNG TRUY NHẬP",network),
    "tep-chung":("Hai người sửa lịch coi thi: vì sao mất tên?","CHƯƠNG 3  /  HỆ THỐNG TỆP",shared),
    "chua-de":("Chữa đề tự luận: cổng nhận hồ sơ học bổng","ÔN TẬP  /  ĐỀ TỔNG HỢP",mock),
}
