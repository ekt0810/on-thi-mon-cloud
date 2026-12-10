"""Hai bài đọc bằng chứng từ phiếu cấu hình và bản ghi điểm."""
from scene import Scene


placement = [
    Scene("Lớp nào nằm ngay dưới bộ giám sát?", "Cloud_Lect03 · tr. 13–16  |  Đề cương D23 §2.5", "two-stacks", (
        "Phòng thực hành có hai máy. Ở máy A, khi bật nguồn, phần cứng chạy trực tiếp bộ giám sát máy ảo. Trên bộ giám sát là hệ điều hành khách của sinh viên. Hãy đọc sơ đồ từ chân lên. Trong cách phân loại trên slide, đây là loại một.",
        "Ở máy B, trường khởi động hệ điều hành chủ trước. Sinh viên mở một chương trình tạo máy ảo trong hệ điều hành chủ ấy. Từ dưới lên có thêm một tầng giữa phần cứng và bộ giám sát. Đây là loại hai.",
        "Cả hai màn hình khách đều có thể hiện cùng một bàn làm việc. Muốn phân biệt hai cấu hình, hãy nhìn xuống dưới bộ giám sát. Hệ điều hành khách nằm phía trên ở cả hai. Hệ điều hành chủ trong sơ đồ B nằm ngay phía dưới.")),
    Scene("Một hệ khách cũ cần giữ nguyên", "Cloud_Lect03 · tr. 20–21, 24–26  |  Hai giao diện minh họa", "guest-view", (
        "Trường có một hệ điều hành cũ chưa sửa đổi. Ở phương án đầu, máy ảo cung cấp giao diện phần cứng đủ để hệ khách đó chạy như trên loại máy mà nó hỗ trợ. Đề bài mô tả ảo hóa toàn phần. Đây là câu trả lời về thứ hệ khách nhìn thấy.",
        "Ở phương án hai của bài giảng, nhân hệ điều hành khách được điều chỉnh để phối hợp với bộ giám sát. Khi cần một thao tác đặc quyền, khách có thể gọi bộ giám sát qua giao diện đã thỏa thuận. Tên tiếng Anh của lời gọi này là hypercall.",
        "Đó là mô hình cận ảo hóa trong slide. Nếu bắt buộc giữ nguyên nhân khách cũ, ta chọn phương án đầu trong hai phương án đã nêu. Việc biết khách được sửa để phối hợp vẫn chưa cho biết bên dưới bộ giám sát có hệ điều hành chủ hay không.")),
    Scene("Đọc phiếu của một máy cụ thể", "Cloud_Lect03 · tr. 15–16, 20, 22  |  Cấu hình giả định", "vm-evidence", (
        "Phiếu nghiệm thu ghi ba dòng. Dòng đầu cho biết chương trình giám sát chạy trên hệ điều hành chủ. Chỉ riêng dòng này đã đặt máy vào loại hai theo sơ đồ của môn.",
        "Dòng thứ hai xác nhận máy cung cấp giao diện phần cứng cho hệ khách và chạy được nhân khách cũ nguyên bản. Trong tình huống này ta nhận diện ảo hóa toàn phần. Đừng lấy tên chương trình làm bằng chứng cho đặc điểm đó.",
        "Dòng cuối xác nhận bộ giám sát đang dùng phần mở rộng ảo hóa của bộ xử lý. Đây là hỗ trợ phần cứng cho việc thực thi. Một bộ giám sát loại hai vẫn có thể dùng hỗ trợ ấy. Chỉ thấy bộ xử lý có tính năng còn cần kiểm tra cấu hình hoặc báo cáo để biết tính năng có thật sự được dùng.")),
    Scene("Nếu chỉ biết CPU đang hỗ trợ thì sao?", "Tự luyện theo Cloud_Lect03 · tr. 14–16, 20–26", "quiz", (
        "Phiếu của một máy khác chỉ xác nhận bộ giám sát đang dùng hỗ trợ ảo hóa của bộ xử lý. Không có sơ đồ xếp lớp hoặc thông tin về giao diện của hệ khách. Từ dòng duy nhất đó, em kết luận được gì?",
        "Chọn B. Dòng này xác nhận cơ chế hỗ trợ đang dùng. Muốn điền loại một hay loại hai, hãy xin sơ đồ lớp ngay dưới bộ giám sát. Muốn điền toàn phần hay cận ảo hóa theo bài giảng, hãy hỏi hệ khách thấy giao diện nào và có cần sửa nhân để phối hợp hay không."),
        ("Chắc chắn là loại 1 và toàn phần.", "Biết cơ chế hỗ trợ; cần thêm hai dữ kiện.", "Chắc chắn là loại 2 và cận ảo hóa."), 1,
        question="Phiếu chỉ ghi bộ giám sát đang dùng hỗ trợ ảo hóa của CPU. Có thể kết luận đến đâu?", pause_seconds=9),
]


integrity = [
    Scene("Lấy mốc từ phiếu K42 đã duyệt", "Cloud_Lect04 · tr. 10, 36  |  §4.2  |  Ví dụ SHA-256 tự biên soạn", "trusted-source", (
        "Giảng viên duyệt điểm tám cho bài K42. Hệ thống xuất đúng sáu ký tự trên bảng, không dấu cách, không xuống dòng. Bản gốc này là dữ liệu đầu vào. Một người có thẩm quyền lưu mốc đối chiếu của bản đã duyệt vào nơi được bảo vệ.",
        "Để minh họa nguyên tắc toàn vẹn trong bài giảng, ta dùng hàm băm trên sáu byte của bản ghi. Kết quả là một dãy sáu mươi tư chữ số hệ mười sáu. Khi có bản cần kiểm, ta tính lại cùng cách và đối chiếu toàn bộ dãy với mốc đã giữ.",
        "Câu hỏi về bí mật lại khác. Nếu phải giới hạn người có thể đọc phiếu, ta xét mã hóa, quản lý khóa và quyền đọc. Một mốc băm tự nó không che được nội dung phiếu. Nếu người có quyền đã nhập nhầm điểm trước lúc duyệt, hai giá trị băm vẫn có thể khớp.")),
    Scene("Thử đổi điểm rồi thử thêm một lần xuống dòng", "Thí nghiệm UTF-8 và SHA-256  |  Nguyên tắc toàn vẹn · Cloud_Lect04, tr. 36", "hash-cases", (
        "Đọc hàng đầu. Bản lấy về giống đúng sáu byte đã duyệt. Trong phép thử, cả sáu mươi tư ký tự của hai kết quả băm trùng nhau. Trên hình, mỗi giá trị được rút ngắn để dễ đọc. Bàn thực hành sẽ hiển thị đầy đủ.",
        "Giữ nguyên năm ký tự đầu và đổi số tám thành số chín. Độ dài vẫn là sáu byte. Giá trị băm khác mốc. Độ dài bằng nhau chưa chứng minh nội dung giữ nguyên.",
        "Bây giờ trả lại số tám và nhấn Enter đúng một lần ở cuối. Trong bài thử, lần xuống dòng được mã hóa bằng một byte có giá trị mười ở hệ thập phân. Độ dài thành bảy byte. Điểm đọc bằng mắt vẫn là tám nhưng bản mã hóa thành các byte đã khác, nên kết quả băm cũng khác mốc.")),
    Scene("Cả bản ghi và mốc cùng đổi", "Cloud_Lect04 · tr. 36, 39  |  Tình huống kiểm tra tại trường", "trust-check", (
        "Bây giờ lấy điểm chín và tạo một mốc mới ngay từ tệp điểm chín ấy. Hai bên khớp. Phép so sánh chỉ cho ta biết tệp phù hợp với mốc vừa chọn. Nó chưa chứng minh giảng viên đã phê duyệt chín.",
        "Quay về mốc do phòng khảo thí giữ từ lúc duyệt điểm tám, trong một nơi có quyền ghi riêng. So bản điểm chín với mốc này cho kết quả khác. Muốn xác định chín có phải một đợt sửa hợp lệ hay không, hãy tìm bản phê duyệt tương ứng và lịch sử sửa.",
        "Trong bài thi, tách ba câu hỏi. Nội dung lấy về có phù hợp bản đã duyệt không? Ai được phép sửa hoặc đọc? Điểm được duyệt có đúng với bài làm không? Mỗi câu đòi một loại bằng chứng. Trong lớp học ngoại tuyến, em có thể tự đổi phiếu và tái tạo cả ba kết quả băm.")),
    Scene("Tệp giải mã được và khớp mốc đính kèm", "Câu tự luyện  |  Đề cương D23 §4.2", "quiz", (
        "Một gói chứa tệp điểm và mốc băm đính kèm. Người nhận giải mã được gói và tính ra đúng mốc ấy. Chưa có thông tin xác thực nguồn gửi hoặc mốc do phòng khảo thí giữ. Muốn xác nhận bản đã duyệt, em cần thêm gì?",
        "Chọn C. Cần một căn cứ gắn đúng phiên bản với phòng khảo thí, chẳng hạn mốc đã được xác thực và bảo vệ từ lúc phê duyệt. Giải mã được và khớp mốc đi cùng tệp vẫn để ngỏ câu hỏi ai đã xác nhận nội dung."),
        ("Chỉ cần giải mã lại lần nữa.", "Chỉ cần so độ dài văn bản.", "Mốc đã xác thực cho đúng bản được duyệt."), 2,
        question="Giải mã được gói điểm và băm khớp mốc đi cùng tệp. Cần thêm bằng chứng nào để xác nhận bản đã duyệt?", pause_seconds=9),
]


EVIDENCE_FILMS = {
    "ba-cau-hoi-ao-hoa": ("Ba câu hỏi để đọc đúng cấu hình máy ảo", "CHƯƠNG 2  /  ẢO HÓA", placement),
    "doi-chieu-phieu-k42": ("Đổi một byte trên phiếu điểm K42", "CHƯƠNG 4  /  BẢO VỆ DỮ LIỆU", integrity),
}
