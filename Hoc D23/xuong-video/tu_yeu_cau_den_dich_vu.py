"""Hai tình huống theo chương 2: cấp máy và xử lý công việc qua hàng đợi."""
from scene import Scene


provision = [
    Scene("Một mã yêu cầu chứng minh được điều gì?", "Đề cương D23, tr. 4 · §2.1  |  Cloud_Lect02, tr. 53", "steps", (
        "Trước giờ thực hành, An xin một máy ảo qua cổng của khoa. Màn hình trả về mã yêu cầu Q mười bảy và trạng thái đã tiếp nhận. Bạn của An liền mở địa chỉ dịch vụ nhưng chưa truy cập được. Hai kết quả này có mâu thuẫn với nhau không?",
        "Tách hai đường đi. An yêu cầu bộ quản lý tạo máy với cấu hình đã chọn. Đó là luồng điều khiển. Mã Q mười bảy giúp An tra trạng thái của thao tác tạo máy trong hệ thống giả định.",
        "Sau khi cấp máy, sinh viên còn phải kết nối tới ứng dụng và lấy được nội dung thực hành. Đó là công việc trên luồng dữ liệu. Mã tiếp nhận giúp theo dõi bước đầu, còn một yêu cầu đọc thành công trên ứng dụng mới kiểm tra được đường đi của người học."),
        (("Yêu cầu Q17","An → cổng quản lý → tác vụ tạo máy."),("Luồng điều khiển","Tra trạng thái Q17 để biết tác vụ đang ở bước nào."),("Luồng dữ liệu","Sinh viên → ứng dụng → nội dung bài thực hành."))),
    Scene("Hạn mức của khoa còn chỗ không?", "Cloud_Lect02, tr. 7, 53  |  Ví dụ hạn mức tự biên soạn", "quota-budget", (
        "Trong ví dụ này, hạn mức của khoa là tám lõi ảo và mười sáu đơn vị bộ nhớ, mỗi đơn vị là một ghi bi bai. Khoa đang dùng năm lõi và mười một đơn vị bộ nhớ. An xin thêm hai lõi và bốn đơn vị. Hãy so theo từng hàng, vì hai loại tài nguyên không thay thế cho nhau.",
        "Đối với lõi ảo, năm cộng hai bằng bảy, nhỏ hơn hoặc bằng tám. Đối với bộ nhớ, mười một cộng bốn bằng mười lăm, nhỏ hơn hoặc bằng mười sáu. Nếu yêu cầu được cấp, khoa còn một lõi và một đơn vị bộ nhớ trong hạn mức.",
        "Kết quả chỉ trả lời câu hỏi khoa có được phép dùng đến mức đó không. Hạn mức là quy tắc kế toán trong tình huống giả định. Muốn biết máy sẽ đặt ở đâu, phải xem lượng tài nguyên có thể cấp trên từng máy chủ.")),
    Scene("Cả cụm còn nhiều RAM, sao chưa đặt được máy?", "Cloud_Lect02, tr. 15, 53, 55  |  Giả định máy ảo nằm trọn trên một host", "host-fit", (
        "Theo dõi hai máy chủ. Máy H một còn bốn lõi và hai đơn vị bộ nhớ. Máy H hai còn một lõi và tám đơn vị bộ nhớ. Mỗi máy ảo phải nằm trọn trên một máy chủ và lớp quản lý không cấp vượt. Hãy thử đặt yêu cầu hai lõi, bốn đơn vị bộ nhớ vào từng hàng.",
        "H một đủ lõi nhưng thiếu hai đơn vị bộ nhớ. H hai đủ bộ nhớ nhưng thiếu một lõi. Cộng toàn cụm thành năm lõi và mười đơn vị bộ nhớ rồi kết luận đủ sẽ sai, vì không có một hàng nào cùng đạt cả hai điều kiện.",
        "Giả sử một tác vụ trên H hai kết thúc, trả lại một lõi. H hai bây giờ còn hai lõi và tám đơn vị bộ nhớ. Đặt được máy của An lên H hai.",
        "Sau khi trừ yêu cầu, H hai còn không lõi rảnh và bốn đơn vị bộ nhớ. Phép tính trên hạn mức khoa và phép tính trên host trả lời hai câu hỏi riêng.")),
    Scene("Chọn đúng thời điểm để báo lớp vào học", "Đề cương D23 · §2.1, §2.4  |  Nhật ký Q17 giả định", "request-trace", (
        "Nhật ký của Q mười bảy có bốn mốc. Tám giờ đúng, cổng tiếp nhận yêu cầu. Tám giờ hai phút, bộ quản lý xác nhận đã chọn được H hai sau khi tài nguyên thay đổi. Đó là hai mốc khác nhau.",
        "Tám giờ ba phút, máy ảo đã khởi động. Tám giờ năm phút, tài khoản sinh viên thử mới mở được trang thực hành và đọc đúng bộ dữ liệu mẫu. Theo điều kiện của lớp, đây mới là mốc sẵn sàng.",
        "Từ lúc nộp yêu cầu tới lúc học được là năm phút. Hai phút đầu thuộc giai đoạn chờ tới khi có vị trí đặt, còn hai phút sau khi khởi động dành cho việc đưa ứng dụng đến trạng thái sẵn sàng. Nếu sinh viên báo chậm, hãy hỏi đang đo đoạn nào của hành trình.")),
    Scene("Tự đặt một máy vào cụm vừa đổi cấu hình", "Tự luyện theo đề cương D23 · §2.1, §2.5", "quiz", (
        "Hạn mức cho phép yêu cầu này. Một máy ảo cần ba lõi và bốn đơn vị bộ nhớ. H một còn ba lõi và ba đơn vị bộ nhớ. H hai còn hai lõi và tám đơn vị bộ nhớ. Máy ảo phải nằm trên một host, không cấp vượt. Chọn thay đổi đủ để đặt được máy.",
        "Chọn B. Trả thêm một lõi cho H hai sẽ đưa nó lên ba lõi và tám đơn vị bộ nhớ, đủ cả hai điều kiện. Chỉ nâng hạn mức của khoa không thay tài nguyên host. Thêm một lõi cho H một cũng chưa xử lý được phần bộ nhớ còn thiếu."),
        ("Chỉ tăng hạn mức khoa.","Trả thêm 1 vCPU cho H2.","Chỉ thêm 1 vCPU cho H1."),1,
        question="Cần 3 vCPU, 4 GiB. H1 rảnh (3, 3), H2 rảnh (2, 8). Hạn mức đủ. Thay đổi nào cho phép đặt máy?",
        pause_seconds=9)]


workers = [
    Scene("Cổng đã nhận chín bài, vì sao chưa có điểm?", "Đề cương D23, tr. 5 · §2.4  |  Cloud_Lect02, tr. 49–53", "job-stack", (
        "Cổng chấm bài tự động đã nhận chín bài nộp và cấp chín mã tra cứu. Sinh viên mở trang kết quả nhưng chưa thấy điểm. Để tìm nguyên nhân, trước tiên hãy theo một bài qua bốn thành phần của thiết kế giả định.",
        "Ứng dụng cổng ghi nhận bài và đưa một thông điệp vào hàng đợi. Hàng đợi thuộc phần mềm trung gian, giúp bên nhận bài và bên chấm có thể làm việc khác nhịp. Trong thông điệp có mã của bài cần chấm.",
        "Tiến trình chấm lấy thông điệp rồi chạy mã chấm trong môi trường thực thi thích hợp. Khi điểm được ghi bền vững, ứng dụng mới đánh dấu hoàn tất theo quy tắc của ví dụ. Mã tra cứu trả về trước đó đại diện cho bài đã nhận.")),
    Scene("Môi trường thực thi và phần mềm trung gian", "Cloud_Lect02, tr. 49–54  |  Vai trò theo thiết kế minh họa", "steps", (
        "Môi trường thực thi cung cấp điều kiện để mã chấm chạy, chẳng hạn bộ thực thi tương thích và các thư viện cần thiết. Giả sử hàng đợi chuyển được thông điệp và tiến trình lấy bài thành công, nhưng mã chấm dừng ngay do thiếu thư viện. Nên đối chiếu môi trường thực thi với phiên bản mã.",
        "Phần mềm trung gian có thể cung cấp các dịch vụ chung cho nhiều ứng dụng. Ở đây ta xét việc chuyển thông điệp, còn bài giảng lớp cũng nêu các chức năng như quản lý tài nguyên và theo dõi hệ thống. Nếu môi trường chạy tốt với bài thử nhưng các nhiệm vụ không đến, hãy kiểm tra đường giao nhận và cấu hình kết nối.",
        "Dữ liệu điểm lại là một phần khác. Tiến trình báo đã tính xong mà không ghi được điểm vẫn chưa thỏa định nghĩa hoàn tất. Để phân biệt, tìm ba bằng chứng riêng: đã lấy nhiệm vụ, mã đã chạy thành công, và kết quả đã được ghi."),
        (("Môi trường thực thi","Bài đã đến nhưng mã dừng vì thiếu thư viện."),("Phần mềm trung gian","Bài thử chạy được nhưng thông điệp chưa đến."),("Nơi lưu kết quả","Tìm bản ghi điểm đã lưu theo đúng mã bài."))),
    Scene("Tại phút thứ hai, đếm từng mã ở đâu?", "Đề cương D23 · §2.3–2.4  |  Mô hình lô cố định, không thử lại", "job-queue", (
        "Cả chín bài đến lúc bắt đầu. Ba tiến trình giống nhau, mỗi tiến trình chấm một bài trong hai phút. Ta bỏ qua thời gian giao việc và ghi kết quả, không có lỗi hay bài mới. Ngay sau khi ba tiến trình nhận việc, sáu bài chờ, ba bài đang chạy và chưa bài nào xong.",
        "Ngay sau lúc hai phút, ba bài đầu đã xong và ba tiến trình nhận lô kế. Bây giờ có ba bài chờ, ba bài đang chạy và ba bài xong. Nếu bạn nói đã xong sáu bài vì hàng đợi giảm từ chín xuống ba, bạn đã tính cả ba bài còn đang chạy.",
        "Ngay sau phút thứ tư, ba bài cuối đang chạy, sáu bài đã xong và hàng đợi bằng không.",
        "Cần thêm hai phút nữa mới xong cả chín. Mỗi thời điểm đều kiểm lại được bằng cách cộng số bài chờ, đang chạy và đã xong. Tổng luôn bằng chín trong giả thiết lô cố định này.")),
    Scene("Một phép thử đi hết các tầng", "Cloud_Lect02, tr. 50–53  |  Đề cương D23 · §2.4", "steps", (
        "Để kiểm chứng cả hệ thống, tạo một bài thử có kết quả kỳ vọng, chẳng hạn bài T bảy phải được tám điểm. Gửi qua cổng như sinh viên thật, ghi nhận mã tra cứu và thời điểm nhận.",
        "Theo cùng mã bài qua thông điệp và tiến trình xử lý. Nếu có thông điệp nhưng không có dấu vết lấy việc, khoanh vùng chặng giao nhận và tiến trình chờ việc. Nếu đã lấy nhưng mã dừng, xem lỗi ở lần chạy đó. Các dấu vết chỉ giúp thu hẹp nguyên nhân, chưa đủ để tự kết luận một thành phần đã hỏng.",
        "Cuối cùng, tra kết quả bằng tài khoản thử có quyền. Chỉ khi thấy đúng tám điểm của đúng bài và trạng thái hoàn tất, phép thử mới đáp ứng tiêu chí. Một bảng giám sát chỉ hiển thị số bài đang chờ chưa đủ để thay thế phép thử này."),
        (("Đầu vào T7","Bài thử có đáp án đối chiếu là 8 điểm."),("Dấu vết xử lý","Theo mã T7 qua lần giao việc và lần chạy mã."),("Đầu ra nghiệp vụ","Cổng hiển thị đúng T7, 8 điểm và trạng thái hoàn tất."))),
    Scene("Tự giải khi hàng đợi đã về số không", "Tự luyện theo đề cương D23 · §2.3–2.4", "quiz", (
        "Một lô sáu bài, hai tiến trình, mỗi bài chạy trong ba phút. Các điều kiện lý tưởng giữ nguyên. Ngay sau phút thứ sáu, hai tiến trình vừa lấy hai bài cuối, hàng đợi trống. Bao nhiêu bài đã hoàn tất và lúc nào toàn bộ lô xong?",
        "Chọn C. Mỗi lượt hai tiến trình hoàn tất hai bài. Đến phút thứ sáu, đã có hai lượt hoàn tất, tức bốn bài. Hai bài đang chạy cần thêm ba phút, nên cả lô xong ở phút thứ chín. Số bài không còn nằm trong hàng đợi chỉ cho biết các bài đã được lấy."),
        ("6 bài xong, cả lô xong ở phút 6.","2 bài xong, cả lô xong ở phút 12.","4 bài xong, cả lô xong ở phút 9."),2,
        question="6 bài, 2 tiến trình, 3 phút/bài. Ngay sau phút 6, hai bài cuối vừa được lấy. Đã xong mấy bài? Cả lô xong khi nào?",
        pause_seconds=9)]

PLATFORM_FILMS={
    "cap-may-q17":("Từ yêu cầu Q17 đến lúc máy sẵn sàng","CHƯƠNG 2  /  CẤP TÀI NGUYÊN",provision),
    "hang-doi-cham-bai":("Hàng đợi trống nhưng bài đã chấm xong chưa?","CHƯƠNG 2  /  CẤU TRÚC DỊCH VỤ",workers),
}
