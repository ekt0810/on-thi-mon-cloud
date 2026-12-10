"""Lời giảng, ví dụ và dẫn trang. Chỉ số của từng lời dẫn cũng là trạng thái sơ đồ."""
from scene import Scene
from tinh_huong import EXTRA
from ca_thuc_hanh import CASE_FILMS
from hai_bai_phan_tich import ANALYSIS_FILMS
from hai_bai_van_hanh import OPERATIONS_FILMS
from tu_yeu_cau_den_dich_vu import PLATFORM_FILMS
from co_lap_va_van_dap import PRACTICUM_FILMS
from hop_dong_va_chuyen_kho import CASEBOOK_FILMS
from hai_phieu_kiem import EVIDENCE_FILMS


vm = [
    Scene("Một máy chủ, ba nhóm thực hành","Cloud_Lect03 · tr. 5–7","capacity",(
        "Bạn phụ trách phòng máy của trường. Sau khi chừa phần cho hệ thống quản lý, bạn còn bốn lõi xử lý và tám ghi bi bai bộ nhớ cho các máy ảo. Ba nhóm xin ba môi trường riêng. Hãy thử chia phần cứng trước khi nhìn vào lời giải.",
        "Nhóm A xử lý ảnh, cần hai lõi ảo và ba đơn vị bộ nhớ. Nhóm B chạy cổng học tập, cần một lõi ảo và ba đơn vị. Nhóm C dựng máy thử, cần một lõi ảo và hai đơn vị. Mỗi ô trên bảng đại diện cho một đơn vị.",
        "Cộng theo từng loại tài nguyên. Hai cộng một cộng một bằng bốn lõi ảo. Ba cộng ba cộng hai bằng tám đơn vị bộ nhớ. Với giả thiết bộ nhớ được dành riêng và mỗi lõi chỉ chạy một luồng tại một thời điểm, cấu hình này vừa khít. Con số trên máy ảo mô tả thứ hệ điều hành khách nhìn thấy.")),
    Scene("Một nhóm xin thêm máy: bí ở đâu?","Cloud_Lect03 · tr. 27, 29–31","schedule",(
        "Nhóm D xin thêm một lõi ảo. Nếu cho phép chia thời gian, năm lõi ảo có thể được khai báo trên bốn lõi vật lý. Hãy nhìn hai lát thời gian liên tiếp: ở mỗi lát chỉ có bốn vị trí thực thi.",
        "Khi một lõi của A nhường lượt, D được chạy. Phép chia thời gian tạo cơ hội chạy cho D. Nó không làm năm luồng cùng thực thi trên bốn lõi trong cùng một lát. Nếu cả năm luôn bận, một phần công việc phải chờ.",
        "D cũng cần thêm một đơn vị bộ nhớ. Cả tám đơn vị đã được dành cho A, B và C. Đổi lịch xử lý không cấp được bộ nhớ mới. Trong giả thiết không cấp vượt bộ nhớ, phải thu hồi phần đã được xác nhận có thể giải phóng, thêm bộ nhớ, hoặc đặt D ở máy khác. Đây là lý do phải kiểm tra cả hai ràng buộc.")),
    Scene("Hai máy ảo cùng đọc trang nhớ số 2","Cloud_Lect03 · tr. 7, 13, 27","memory",(
        "Một câu hỏi hay gặp: nếu hai máy ảo đều đọc trang nhớ số hai, chúng có nhìn thấy dữ liệu của nhau không? Hãy coi đây là ví dụ ánh xạ từ trang vật lý mà hệ khách nhìn thấy đến khung nhớ thật của máy chủ.",
        "Với máy ảo A, ta minh họa trang số hai được ánh xạ đến khung mười hai. Với máy ảo B, trang cũng mang số hai nhưng ánh xạ đến khung ba mươi mốt. Số khung trong hình là giả định để bạn nhìn rõ hai đích khác nhau.",
        "Hãy lần mũi tên từ trái sang phải. Cùng số trang ở phía khách, nhưng mỗi máy ảo có ngữ cảnh ánh xạ riêng. Lớp ảo hóa cùng cơ chế phần cứng kiểm soát các ánh xạ. Nhờ vậy chương trình trong A có thể dùng bộ nhớ của mình mà không cần biết B đang ở đâu.")),
    Scene("Đọc sơ đồ để phân biệt loại 1 và loại 2","Cloud_Lect03 · tr. 13–16, 20–26","types",(
        "Đừng học loại một và loại hai bằng tên sản phẩm. Hãy đọc sơ đồ từ phần cứng đi lên. Ở loại một, lớp giám sát máy ảo chạy trực tiếp trên phần cứng, rồi phía trên mới đến các máy ảo và hệ điều hành khách.",
        "Ở loại hai, một hệ điều hành chủ đã chạy trên máy thật. Phần mềm ảo hóa hoạt động trên hệ điều hành chủ đó. Dấu hiệu phân biệt là tầng ngay dưới lớp giám sát. Số lượng máy ảo và tên của hệ điều hành khách chưa trả lời được câu hỏi này.",
        "Có một cách phân loại khác trong slide. Ảo hóa toàn phần cung cấp giao diện đủ cho hệ điều hành khách chạy mà không cần sửa theo nền ảo. Với cận ảo hóa, khách có thể phối hợp với lớp giám sát bằng lời gọi đặc biệt. Một câu hỏi xét vị trí của lớp giám sát; câu kia xét giao diện mà khách sử dụng.")),
    Scene("Cách ly ứng dụng có cứu được máy mất điện?","Cloud_Lect03 · tr. 4, 28–31","failure",(
        "Trở lại ba nhóm thực hành. Nếu ứng dụng của B bị lỗi rồi dừng, A và C thường vẫn tiếp tục chạy. Đó là lợi ích của việc cách ly. Nhưng cả ba vẫn dùng chung nguồn điện và phần cứng máy chủ.",
        "Giả sử chính máy chủ H một mất điện. Lúc này cả ba máy ảo trên nó không còn chạy. Việc mỗi nhóm dùng một hệ điều hành riêng không tạo ra ba nguồn điện độc lập.",
        "Nếu sắp bảo trì và máy cũ còn hoạt động, một hệ thống phù hợp có thể chuyển máy ảo sang host khác trước khi tắt. Khi host đã mất điện, không thể trông chờ di chuyển trực tiếp từ bộ nhớ đang chạy của nó. Cần bản sao hoặc trạng thái có thể phục hồi ở nơi khác, rồi khởi động hoặc chuyển dịch vụ. Vị trí dữ liệu và đường chuyển lưu lượng cũng phải được chuẩn bị.")),
    Scene("Tự giải: 5 vCPU trên 4 lõi","Câu tự luyện · Đề cương §2.5","quiz",(
        "Đến lượt bạn. Trên hệ thống vừa xét, có năm lõi ảo luôn có việc, bốn lõi vật lý và bộ nhớ đã dành hết. Nhận định nào đúng? Dừng video nếu bạn cần thêm thời gian để giải thích.",
        "Chọn B. Chia lát thời gian cho phép có nhiều lõi ảo hơn lõi thật. Muốn biết máy mới có chạy tốt, phải kiểm tra thời gian chờ và cả yêu cầu bộ nhớ. Khi làm bài tự luận, hãy nêu lần lượt tài nguyên thật, quy tắc phân chia và điều kiện làm kết luận thay đổi."),
        ("Cả năm luồng luôn chạy đồng thời trên bốn lõi.","Một số luồng phải chờ; RAM vẫn là ràng buộc riêng.","Mỗi vCPU làm tăng thêm một lõi vật lý."),1,
        question="5 vCPU luôn bận, chỉ có 4 lõi vật lý và RAM đã cấp hết. Nhận định nào đúng?"),
]

aws = [
    Scene("Thay máy chủ tối nay, sáng mai còn ảnh không?","Cloud_Lect05 · tr. 5, 13, 19","route",(
        "Lớp đã nộp ảnh cho một bài thực hành. Tối nay trường phải thay máy chạy ứng dụng. Sáng mai sinh viên mở bài cũ bằng cách nào? Trước khi gọi tên dịch vụ, hãy tách ba thứ: bản mẫu để tạo máy, máy đang chạy và dữ liệu phải còn lại.",
        "Một ảnh máy, gọi là AMI, mô tả môi trường để khởi tạo máy. Từ ảnh đó ta khởi chạy một phiên bản máy ảo EC2. Hai máy có thể dùng cùng một bản mẫu để có môi trường tương tự, nhưng chúng là hai phiên bản đang chạy riêng.",
        "Giả sử trường tạo bản mẫu hôm thứ hai. Sinh viên nộp ảnh hôm thứ tư. Khởi động máy khác từ bản mẫu thứ hai sẽ dựng lại môi trường ban đầu. Muốn lấy ảnh mới, phải biết ảnh được ghi ở đâu sau khi máy đã chạy."),
        (("AMI","Bản mẫu thứ Hai"),("EC2","Máy ứng dụng đang chạy"),("Ảnh bài nộp","Phát sinh thứ Tư"))),
    Scene("Ổ đĩa và đối tượng có hai giao diện khác nhau","Cloud_Lect05 · tr. 13, 19","storage",(
        "Trên máy ứng dụng, hệ điều hành cần một thiết bị đĩa để đọc ghi các vùng nhỏ. EBS cung cấp giao diện lưu trữ khối. Hệ điều hành có thể tạo hệ thống tệp trên ổ đó rồi dùng đường dẫn quen thuộc.",
        "Bây giờ xét kho ảnh. Mỗi ảnh có thể được ghi thành một đối tượng trong một bucket S3. Ứng dụng dùng khóa để tìm đúng ảnh. Trong ví dụ, khóa là chuỗi lớp, mã bài và tên ảnh. Dấu gạch chéo trong chuỗi giúp đặt tên, không tự biến kho thành một hệ thống tệp dùng chung.",
        "Hãy chọn theo thao tác cần làm. Khi cần đĩa cho máy, nghĩ đến khối. Khi ứng dụng quản lý từng ảnh bằng khóa, xét đối tượng. Nếu chương trình cũ bắt buộc mở tệp trên một đường dẫn chung và dùng khóa ghi, cần xem xét một hệ thống tệp có ngữ nghĩa phù hợp.")),
    Scene("Theo một bài nộp đến khi ghi thành công","Cloud_Lect05 · tr. 13–15 · Tình huống minh họa","route",(
        "Lan nộp bài có mã N mười bảy. Máy ứng dụng xác thực Lan, kiểm tra cô được nộp cho lớp này, rồi tiếp nhận nội dung ảnh. Bước kiểm tra quyền có ý nghĩa dù kết nối đã được mã hóa.",
        "Ứng dụng ghi ảnh vào kho đối tượng, rồi ghi nhận bài nào dùng khóa nào trong nơi lưu hồ sơ bền vững. Nếu kho ảnh ghi xong nhưng bước ghi hồ sơ thất bại, ứng dụng chưa thể báo toàn bộ lần nộp đã hoàn tất. Cần đối chiếu hoặc thử lại nhất quán.",
        "Khi giảng viên mở bài, ứng dụng tra hồ sơ để lấy khóa ảnh, kiểm tra quyền đọc, rồi lấy đúng đối tượng. Hãy theo hai dấu vết riêng: nội dung ảnh ở kho đối tượng, còn mối liên hệ giữa Lan, bài tập và khóa ảnh nằm trong hồ sơ."),
        (("Ứng dụng","Kiểm tra người nộp"),("Kho đối tượng","Ghi nội dung theo khóa"),("Hồ sơ bài nộp","Lưu quan hệ bài ↔ khóa"))),
    Scene("Đổi máy tính toán, giữ đường đến dữ liệu","Cloud_Lect05 · tr. 5, 15, 19","replace",(
        "Đến giờ thay máy. Ta tạo máy mới từ bản mẫu phù hợp. Nếu toàn bộ dữ liệu chỉ nằm trong vùng lưu tạm gắn với máy cũ, việc thay máy có thể làm mất dữ liệu đó. Bản mẫu cũ cũng không tự chứa những thay đổi phát sinh sau này.",
        "Ở thiết kế đang xét, ảnh vẫn ở kho đối tượng và hồ sơ bài nộp vẫn còn. Máy mới cần cấu hình đúng nơi lưu hồ sơ, quyền đọc đúng khóa ảnh và đường mạng đến dịch vụ. Thiếu một trong các điều kiện ấy, người dùng có thể không mở được ảnh dù dữ liệu vẫn còn.",
        "Một ổ EBS có vòng đời có thể tách khỏi máy, nhưng khi kết thúc máy, ổ cụ thể có thể bị xóa tùy cấu hình. Trước khi thay máy, kiểm tra cấu hình ổ và bản có thể phục hồi. Sau khi chuyển, mở thử bài cũ và nộp một bài mới để kiểm cả đọc lẫn ghi.")),
    Scene("Sửa nhầm, xóa nhầm và lưu trữ lạnh","Cloud_Lect05 · tr. 15, 22–23","versions",(
        "Tuần sau Lan nộp bản sửa. Giả sử bucket đã bật lưu phiên bản. Khi ghi một đối tượng mới với cùng khóa, hệ thống có thể giữ lại phiên bản trước. Ứng dụng cần biết muốn mở bản mới nhất hay đúng bản đã nộp tại thời điểm chấm.",
        "Nếu chỉ giữ được nhiều bản nhưng mọi tài khoản đều có quyền xóa chúng, khả năng khôi phục vẫn gặp rủi ro. Cần giới hạn quyền, đặt chính sách lưu giữ phù hợp rồi thử tìm và phục hồi một phiên bản cụ thể.",
        "Cuối kỳ, ảnh đã chấm hiếm khi được mở. Có thể xét chuyển sang lớp lưu trữ lạnh. Trước khi chọn, hỏi người dùng chấp nhận đợi bao lâu khi cần lấy lại, và chi phí truy xuất có phù hợp không. Ảnh còn đang được chấm cần cách phục vụ phù hợp với thời gian chờ của giảng viên.")),
    Scene("Tự giải: ảnh còn, cổng báo không tìm thấy","Câu tự luyện · Đề cương §3.2–3.3","quiz",(
        "Máy mới đã khởi động từ đúng bản mẫu. Kiểm tra độc lập cho thấy đối tượng ảnh còn trong kho. Nhưng giảng viên vẫn không mở được bài cũ. Trong ba lựa chọn sau, bạn sẽ làm gì trước?",
        "Chọn C. Lần lượt kiểm tra hồ sơ bài trỏ tới khóa nào, máy mới có quyền lấy đối tượng đó hay không và kết nối từ ứng dụng có hoạt động không. Bản mẫu giải quyết việc dựng môi trường. Khả năng đọc một bài cũ còn phụ thuộc vào trạng thái dữ liệu và các liên kết đó."),
        ("Tăng số lõi của máy mới ngay.","Tạo lại bản mẫu cũ nhiều lần.","Đối chiếu hồ sơ, khóa đối tượng, quyền và kết nối."),2,
        question="Máy mới khởi động từ đúng AMI. Ảnh còn trong kho, giảng viên vẫn không mở được bài. Kiểm tra gì trước?"),
]

FILMS={
    "ao-hoa":("Ảo hóa từ lõi CPU đến miền lỗi","CHƯƠNG 2  /  ẢO HÓA",vm),
    "vong-doi-aws":("Theo một bài nộp qua EC2, EBS và S3","CHƯƠNG 3  /  LƯU TRỮ",aws),
    **EXTRA,
    **CASE_FILMS,
    **ANALYSIS_FILMS,
    **OPERATIONS_FILMS,
    **PLATFORM_FILMS,
    **PRACTICUM_FILMS,
    **CASEBOOK_FILMS,
    **EVIDENCE_FILMS,
}
