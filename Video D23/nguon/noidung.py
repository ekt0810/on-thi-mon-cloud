"""Nội dung và các mốc thay đổi trên bảng. Mỗi câu gắn với một đoạn tiếng nói."""
from dataclasses import dataclass


@dataclass
class Scene:
    chapter: int
    kind: str
    title: str
    note: str
    rows: list
    speech: list
    source: str
    correct: int = -1


scenes = [
    Scene(0, "traffic", "21 giờ, cả lớp cùng nộp bài", "Tình huống minh họa", [], [
        "Tám giờ tối, cổng nộp bài của trường vẫn chạy tốt. Gần chín giờ, nhiều sinh viên cùng gửi ảnh lên. Màn hình cứ quay, dù ổ đĩa vẫn còn trống.",
        "Giả sử một máy xử lý được mười bài mỗi phút, còn hai mươi bài mới đến mỗi phút. Sau một phút, có thêm mười bài chờ.",
        "Thêm dung lượng đĩa có giúp xử lý nhanh hơn không? Hãy theo một bài nộp từ lúc gửi đến lúc giảng viên mở được ảnh, rồi tự trả lời."
    ], "Đề cương, tr. 3–5  ·  Cloud_Lect01"),
    Scene(1, "flow", "Vì sao cần tài nguyên theo yêu cầu?", "Từ nhu cầu đến cách cấp phát", [
        ("Yêu cầu tăng", "Nhiều bài đến cùng lúc"), ("Cấp thêm máy", "Lấy từ vùng tài nguyên dùng chung"), ("Thu hồi", "Giảm tài nguyên khi hết tải")], [
        "Trường có thể mua đủ máy cho giờ cao điểm. Nhưng những máy đó sẽ nhàn rỗi trong phần lớn thời gian.",
        "Với đám mây, nhóm vận hành yêu cầu thêm tài nguyên qua mạng. Nhà cung cấp cấp phát từ một vùng tài nguyên dùng chung. Khả năng điều chỉnh theo nhu cầu gọi là tính co giãn.",
        "Hết hạn nộp, trường thu hồi máy dư. Việc đo mức sử dụng giúp theo dõi chi phí. Còn tốc độ xử lý có tăng hay không phụ thuộc chỗ đang gây nghẽn."
    ], "Cloud_Lect01  ·  Cloud_Lect02"),
    Scene(1, "matrix", "Ai chịu trách nhiệm cho lớp nào?", "Phạm vi quản lý trong ba mô hình dịch vụ", [], [
        "Nếu thuê máy ảo, trường tự cập nhật hệ điều hành và triển khai ứng dụng nộp bài. Nhà cung cấp quản lý phần cứng và lớp ảo hóa. Đây là hạ tầng dưới dạng dịch vụ, hay IaaS.",
        "Nếu trường chỉ đưa mã nguồn lên một nền tảng đã lo hệ điều hành và môi trường chạy, đó là PaaS. Nhóm phát triển vẫn chịu trách nhiệm về mã và dữ liệu của mình.",
        "Nếu dùng một phần mềm nộp bài hoàn chỉnh, đó là SaaS. Trường vẫn phải cấu hình tài khoản và quyền xem bài. Khi gặp câu hỏi tình huống, hãy chỉ ra ai quản lý từng lớp."
    ], "Cloud_Lect02, tr. 34–57"),
    Scene(1, "choices", "Dùng ở đâu, phục vụ cho ai?", "Bốn mô hình triển khai", [
        ("Công cộng", "Nhà cung cấp phục vụ nhiều khách hàng"), ("Riêng", "Hạ tầng dành riêng cho một tổ chức"), ("Lai", "Liên kết các môi trường đám mây"), ("Cộng đồng", "Dùng chung cho một cộng đồng có nhu cầu chung")], [
        "Mô hình dịch vụ trả lời ai quản lý lớp nào. Mô hình triển khai trả lời hạ tầng phục vụ ai và được tổ chức ra sao. Đám mây công cộng có thể phục vụ nhiều trường.",
        "Đám mây riêng dành riêng cho một tổ chức. Trường có thể tự vận hành hoặc thuê đơn vị khác vận hành.",
        "Nếu trường liên kết đám mây riêng với đám mây công cộng để trao đổi dữ liệu hoặc chuyển tải, đó là mô hình lai.",
        "Nếu một số trường dùng chung hạ tầng cho các yêu cầu chung của khối nghiên cứu, đó có thể là đám mây cộng đồng."
    ], "Cloud_Lect02, tr. 59–62"),
    Scene(1, "quiz", "Trường chỉ triển khai mã ứng dụng", "Nhà cung cấp vá hệ điều hành và quản lý môi trường chạy.", [
        ("IaaS", ""), ("PaaS", ""), ("SaaS", "")], [
        "Kiểm tra nhanh. Trường tự viết mã nộp bài, còn nhà cung cấp vá hệ điều hành và quản lý môi trường chạy. Bạn chọn mô hình nào?",
        "Đáp án là PaaS. Dấu hiệu quyết định là trường triển khai ứng dụng của mình, còn nền tảng bên dưới do nhà cung cấp quản lý."
    ], "Câu tự luyện  ·  Cloud_Lect02", 1),
    Scene(2, "compute", "Chia một việc hay chia nhiều yêu cầu?", "Song song và phân tán", [
        ("Một ảnh", "Tách phần việc"), ("Nhiều lõi", "Xử lý đồng thời"), ("Nhiều máy", "Trao đổi qua mạng")], [
        "Giả sử phải tạo ảnh xem trước. Một phép xử lý ảnh có thể chia thành các phần độc lập, chạy đồng thời trên nhiều lõi. Đó là một cách tính toán song song.",
        "Bây giờ có nhiều bài nộp độc lập. Ta phân công các bài cho nhiều máy nối qua mạng. Đó là một hệ thống phân tán, và các máy cũng có thể xử lý song song.",
        "Nếu một máy hỏng, ta cần biết bài nào còn dang dở để giao lại. Phân tán mở rộng năng lực nhưng phát sinh chi phí truyền tin, phối hợp và xử lý lỗi."
    ], "Đề cương, mục 2.2–2.3  ·  Cloud_Lect02"),
    Scene(2, "stack", "Một máy vật lý chứa được gì?", "Lớp giám sát máy ảo phân chia tài nguyên", [], [
        "Trên cùng một máy chủ vật lý, lớp giám sát máy ảo, còn gọi là hypervisor, phân chia bộ xử lý, bộ nhớ và thiết bị cho các máy ảo.",
        "Mỗi máy ảo có hệ điều hành khách và ứng dụng riêng. Hỏng một ứng dụng trong máy ảo thứ nhất thường không làm ứng dụng ở máy ảo thứ hai dừng theo.",
        "Loại một chạy trực tiếp trên phần cứng. Loại hai chạy trên một hệ điều hành chủ. Khi vẽ sơ đồ, hãy tìm xem có hệ điều hành chủ nằm dưới lớp giám sát hay không.",
        "Cả hai máy ảo vẫn phụ thuộc vào cùng phần cứng. Nếu máy vật lý mất điện thì cả hai cùng ngừng, trừ khi hệ thống đã có cơ chế chuyển sang máy khác."
    ], "Cloud_Lect03, tr. 13–21, 28–31"),
    Scene(2, "traffic", "Thêm máy có hết nghẽn không?", "Giữ nguyên nhu cầu để so sánh", [], [
        "Trở lại cổng nộp bài. Hai mươi bài đến mỗi phút, một máy xử lý được mười. Nếu các bài độc lập, bộ cân bằng tải có thể chia yêu cầu sang hai máy.",
        "Trong mô hình đơn giản này, hai máy có tổng công suất hai mươi bài mỗi phút. Hàng chờ ngừng tăng. Muốn xử lý cả phần tồn đọng, công suất phải cao hơn lượng bài mới đến.",
        "Nếu cả hai máy cùng chờ một ổ lưu trữ chậm, thêm máy xử lý chưa chắc có ích. Hãy đo thời gian chờ ở từng bước trước khi quyết định mở rộng."
    ], "Đề cương, mục 2.2–2.5  ·  Ví dụ số giả định"),
    Scene(2, "quiz", "Hai máy ảo đã đủ chịu lỗi?", "Hai bản ứng dụng cùng nằm trên một máy chủ vật lý.", [
        ("Có, vì có hai hệ điều hành", ""), ("Có, nếu tăng bộ nhớ", ""), ("Chưa, vẫn dùng chung máy chủ", "")], [
        "Hai bản ứng dụng chạy trong hai máy ảo trên cùng máy chủ. Nếu toàn bộ máy chủ mất điện, cấu hình này tự nó có duy trì dịch vụ được không?",
        "Chọn đáp án thứ ba. Máy chủ vật lý là điểm lỗi chung. Muốn chịu được lỗi đó, cần đặt bản dự phòng trên máy chủ khác và có cách chuyển lưu lượng khi xảy ra sự cố."
    ], "Câu tự luyện  ·  Cloud_Lect03", 2),
    Scene(3, "flow", "Theo đường đi của một bài nộp", "Truy nhập và lưu trữ là hai bước khác nhau", [
        ("Trình duyệt", "Gửi bài qua mạng"), ("Ứng dụng", "Kiểm tra người gửi"), ("Kho dữ liệu", "Xác nhận ghi thành công")], [
        "Khi sinh viên bấm nộp, trình duyệt gửi yêu cầu qua mạng. Nó có thể đến ứng dụng rất nhanh nhưng vẫn phải chờ dữ liệu được ghi.",
        "Ứng dụng kiểm tra người gửi có quyền nộp cho môn này hay không, rồi chuyển nội dung đến nơi lưu trữ.",
        "Chỉ nên báo nộp thành công sau khi việc lưu bài và ghi nhận kết quả đã hoàn tất. Nếu chẩn đoán lỗi, hãy phân biệt không đến được ứng dụng với đến được nhưng ghi thất bại."
    ], "Đề cương, mục 3.1–3.3  ·  Tình huống minh họa"),
    Scene(3, "choices", "Lưu khối, lưu tệp hay lưu đối tượng?", "Chọn theo cách ứng dụng cần đọc và ghi", [
        ("Lưu khối", "Ổ đĩa ảo cho máy · EBS"), ("Lưu tệp", "Cây thư mục và đường dẫn dùng chung"), ("Lưu đối tượng", "Khóa đối tượng trong bucket · S3")], [
        "Nếu hệ điều hành cần một ổ đĩa để đọc ghi từng khối, ta dùng lưu trữ khối. Trong bài AWS, EBS là ví dụ ổ đĩa ảo gắn cho máy tính.",
        "Nếu nhiều ứng dụng cần mở tệp theo cùng cây thư mục, hệ thống tệp dùng chung phù hợp hơn. Lúc này cần xét quyền trên thư mục và cách phối hợp khi cùng ghi.",
        "Nếu mỗi ảnh được ghi và lấy lại nguyên đối tượng qua một khóa, ta có thể dùng S3. Ứng dụng giữ khóa ảnh cùng bản ghi nộp bài. Đường dẫn nhìn như thư mục chưa đủ để kết luận đó là hệ thống tệp."
    ], "Đề cương, mục 3.2–3.3  ·  Cloud_Lect05, tr. 13–19"),
    Scene(3, "quiz", "Hai máy cần cùng một cây thư mục", "Ứng dụng cũ mở tệp bằng đường dẫn và cần ngữ nghĩa hệ thống tệp.", [
        ("Lưu tệp dùng chung", ""), ("Một ổ khối riêng cho từng máy", ""), ("Chỉ lưu khóa ảnh trong bảng", "")], [
        "Một ứng dụng cũ trên hai máy cần mở cùng tệp theo đường dẫn và dùng các thao tác của hệ thống tệp. Bạn chọn phương án nào?",
        "Chọn lưu tệp dùng chung. Hai ổ đĩa độc lập sẽ có hai bản dữ liệu riêng. Lưu khóa ảnh trong bảng cũng chưa cung cấp thao tác mở và ghi tệp mà ứng dụng yêu cầu."
    ], "Câu tự luyện  ·  Đề cương, chương 3", 0),
    Scene(4, "flow", "Ai được đọc ảnh đã nộp?", "Tách danh tính, quyền truy cập và mã hóa", [
        ("Xác thực", "Người gửi là ai?"), ("Phân quyền", "Được đọc bài nào?"), ("Mã hóa", "Bảo vệ dữ liệu khi truyền và khi lưu")], [
        "Một sinh viên đăng nhập hợp lệ rồi yêu cầu xem bài của người khác. Đăng nhập chỉ xác nhận danh tính của người gửi.",
        "Ứng dụng còn phải kiểm tra quyền trên chính bài được yêu cầu. Sinh viên được xem bài của mình, giảng viên được xem bài của lớp được phân công.",
        "Mã hóa đường truyền và dữ liệu lưu trữ bảo vệ nội dung ở các điểm khác nhau. Nếu ứng dụng đã cấp nhầm quyền và trả ảnh cho người nhận, mã hóa không sửa được quyết định đó."
    ], "Đề cương, mục 4.1–4.4  ·  Cloud_Lect04, tr. 35–50"),
    Scene(4, "choices", "Bảo mật cần bảo vệ điều gì?", "Ba mục tiêu, ba tình huống trong cùng một cổng nộp bài", [
        ("Bí mật", "Chỉ người có quyền được đọc"), ("Toàn vẹn", "Phát hiện hoặc ngăn sửa trái phép"), ("Sẵn sàng", "Dịch vụ còn truy cập được khi cần")], [
        "Bí mật bị ảnh hưởng khi bài nộp lộ cho người khác. Quyền tối thiểu và kiểm tra quyền theo từng bài giúp giảm rủi ro này.",
        "Toàn vẹn bị ảnh hưởng nếu nội dung bị đổi trái phép. Hạn chế quyền ghi và đối chiếu với giá trị kiểm tra đã được bảo vệ giúp phát hiện thay đổi.",
        "Sẵn sàng bị ảnh hưởng khi dịch vụ ngừng đúng hạn nộp. Bản dự phòng ở nơi độc lập và diễn tập khôi phục giúp trường biết có thể phục hồi đến đâu.",
        "Ở tầng hạ tầng, cần cập nhật hệ điều hành và lớp giám sát, đồng thời cách ly các máy ảo. Nhiều khách hàng dùng chung máy khiến ranh giới cách ly trở nên quan trọng."
    ], "Đề cương, chương 4  ·  Cloud_Lect04"),
    Scene(4, "quiz", "Đăng nhập đúng, vẫn đọc nhầm bài", "Đường truyền đã mã hóa. Sinh viên A vẫn mở được bài của B.", [
        ("Tăng số máy chủ", ""), ("Kiểm tra quyền trên từng bài", ""), ("Tăng dung lượng ổ đĩa", "")], [
        "Câu cuối. Sinh viên đã đăng nhập, kết nối đã mã hóa, nhưng vẫn mở được bài của bạn khác. Hãy chọn biện pháp xử lý trực tiếp nhất.",
        "Chọn kiểm tra quyền trên từng bài. Danh tính người gửi đã rõ, lỗi nằm ở quyết định cho phép đọc tài nguyên nào. Tăng máy hay tăng đĩa đều không sửa được lỗi phân quyền."
    ], "Câu tự luyện  ·  Cloud_Lect04", 1),
    Scene(5, "summary", "Tự trình bày lại trong một phút", "Từ yêu cầu của đề đến lý do chọn giải pháp", [
        ("01", "Mô hình nào, ai quản lý?"), ("02", "Nghẽn hay hỏng ở đâu?"), ("03", "Dữ liệu được đọc ghi thế nào?"), ("04", "Ai được phép làm gì?")], [
        "Quay lại câu hỏi ban đầu. Nếu hàng chờ tăng vì thiếu năng lực xử lý, thêm dung lượng đĩa sẽ không giải quyết được. Hãy đặt tài nguyên vào đúng bước đang thiếu.",
        "Khi làm bài tình huống, hãy nói rõ nhu cầu, chọn giải pháp, giải thích vì sao, rồi nêu một điều kiện khiến lựa chọn đó phải thay đổi.",
        "Bây giờ hãy dừng video. Tự vẽ đường đi của một bài nộp, đánh dấu máy xử lý, kho lưu trữ và chỗ kiểm tra quyền. Nếu giải thích được từng lựa chọn, bạn đã nối được bốn chương."
    ], "Đề cương D23, tr. 3–5  ·  Cloud_Lect01–05"),
]
