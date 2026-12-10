window.D23.labs = [
  {name:"Hàng chờ", title:"Có cần thêm một máy xử lý?", desc:"Dự đoán trước rồi thay tốc độ đến hoặc số máy. Giả sử các máy giống nhau, chia tải đều và kho dữ liệu luôn ghi kịp.",
   fields:[["arr","Số bài đến mỗi phút",24,0,1000],["nodes","Số máy xử lý",2,1,100],["rate","Số bài mỗi máy xử lý mỗi phút",8,1,1000],["back","Số bài đang chờ",48,0,10000]],
   calculate({arr,nodes,rate,back}){const cap=nodes*rate,extra=cap-arr;
     return [extra>0?"Dư "+extra+" bài/phút":extra<0?"Thiếu "+(-extra)+" bài/phút":"Vừa đủ cho bài mới",
       "Công suất = "+nodes+" × "+rate+" = "+cap+" bài/phút. "+(extra>0?"Giải phóng "+back+" bài tồn mất "+numberVN(back/extra)+" phút nếu tốc độ giữ đều.":extra<0?"Hàng chờ tăng thêm "+(-extra)+" bài mỗi phút.":"Hàng chờ hiện tại giữ nguyên trong mô hình tải đều.")];},
   challenge:"Giữ 24 bài/phút, 8 bài/máy/phút và 48 bài tồn. Tìm số máy tối thiểu để dọn hết tồn trong tối đa 6 phút.",target:v=>v.arr===24&&v.rate===8&&v.back===48&&v.nodes===4,
   hint:"Cần xử lý thêm 48/6 = 8 bài/phút ngoài 24 bài mới. Hãy chia tổng công suất cần cho 8.",link:"2.2"},
  {name:"Truyền tệp",title:"Khoanh vùng thời gian chờ",desc:"Giả sử tốc độ hiệu dụng ổn định, dùng MB và Mb theo hệ thập phân. Thời gian phụ gồm thiết lập, xử lý và ghi dữ liệu.",
   fields:[["mb","Kích thước (MB)",20,1,5000],["bw","Tốc độ (Mb/s)",40,1,10000],["wait","Thời gian phụ (giây)",2,0,100]],
   calculate({mb,bw,wait}){const sec=mb*8/bw;return [numberVN(sec+wait)+" giây",mb+" × 8 / "+bw+" = "+numberVN(sec)+" giây truyền; cộng "+wait+" giây phụ."]},
   challenge:"Với tệp 20 MB và 2 giây phụ, đặt băng thông nguyên nhỏ nhất để tổng thời gian không vượt 4 giây.",target:v=>v.mb===20&&v.wait===2&&v.bw===80,
   hint:"Chỉ còn 2 giây để truyền 160 Mb. Tốc độ tối thiểu bằng số bit chia số giây.",link:"3.1"},
  {name:"Khôi phục",title:"Bản sao có đạt mục tiêu phục hồi?",desc:"Giả sử các bản sao hoàn tất đúng lịch, bản khôi phục được kiểm tra tốt và sự cố xảy ra ngay trước lần sao lưu tiếp theo.",
   fields:[["gap","Khoảng cách sao lưu (phút)",30,1,240],["restore","Thời gian khôi phục đo được (phút)",18,1,240],["rpo","RPO cho phép (phút)",15,1,240],["rto","RTO cho phép (phút)",20,1,240]],
   calculate({gap,restore,rpo,rto}){const ok1=gap<=rpo,ok2=restore<=rto;return [(ok1&&ok2?"Đạt cả hai mục tiêu":ok1?"Chưa đạt RTO":ok2?"Chưa đạt RPO":"Chưa đạt RPO và RTO"),"Trường hợp xấu, dữ liệu cũ gần "+gap+" phút (giới hạn "+rpo+"). Dịch vụ trở lại sau "+restore+" phút (giới hạn "+rto+")."];},
   challenge:"Giữ RPO 15, RTO 20 và thời gian khôi phục 18 phút. Tìm khoảng cách sao lưu dài nhất vẫn đáp ứng cả hai.",target:v=>v.rpo===15&&v.rto===20&&v.restore===18&&v.gap===15,
   hint:"RTO đã đạt. Khoảng cách tối đa giữa các bản sao phải bằng ngưỡng mất dữ liệu chấp nhận được.",link:"4.3"},
  {name:"Song song",title:"Thêm lõi sẽ tiết kiệm bao nhiêu phút?",desc:"Chỉ phần xử lý ảnh được chia đều cho các lõi. Giả sử không có chi phí đồng bộ và thời gian chuẩn bị phải giữ nguyên.",
   fields:[["serial","Phần nối tiếp (phút)",2,1,240],["parallel","Phần chia được trên 1 lõi (phút)",12,1,240],["cores","Số lõi",2,1,100]],
   calculate({serial,parallel,cores}){const t=serial+parallel/cores;return [numberVN(t)+" phút",serial+" + "+parallel+" / "+cores+" = "+numberVN(t)+" phút. Hệ số tăng tốc = "+numberVN((serial+parallel)/t)+" lần."];},
   challenge:"Giữ 2 phút nối tiếp và 12 phút chia được. Tìm số lõi nhỏ nhất để hoàn thành trong tối đa 5 phút.",target:v=>v.serial===2&&v.parallel===12&&v.cores===4,
   hint:"Phần chia được còn 5 − 2 = 3 phút. Giải 12 / số lõi ≤ 3.",link:"2.2"},
  {name:"Chuyển kho",title:"Khi nào có thể ngừng ghi ở kho cũ?",
   desc:"Bản ban đầu đã chép xong. Trong thời gian đồng bộ tiếp, nguồn vẫn phát sinh thay đổi. Sau khi chốt, nguồn ngừng ghi; truyền hết phần còn chờ rồi mới kiểm tra và đổi nơi phục vụ. Giả sử tốc độ ổn định.",
   fields:[["backlog","Thay đổi đang chờ lúc bắt đầu đồng bộ tiếp (GB)",12,0,1000],
           ["copy","Tốc độ truyền hiệu dụng (GB/giờ)",36,1,1000],
           ["dirty","Thay đổi mới lúc nguồn còn mở (GB/giờ)",6,0,1000],
           ["overlap","Đồng bộ thêm trong khi vẫn cho ghi (phút)",0,0,480],
           ["verify","Đối chiếu và đổi nơi phục vụ sau khi truyền (phút)",5,0,120]],
   calculate({backlog,copy,dirty,overlap,verify}){
     const remaining=Math.max(0,backlog+(dirty-copy)*overlap/60);
     const transfer=remaining*60/copy;
     return [numberVN(transfer+verify)+" phút ngừng ghi",
       "Tại lúc chốt còn "+numberVN(remaining)+" GB. Sau khi chốt cần "+numberVN(transfer)+" phút truyền và "+verify+
       " phút đối chiếu, chuyển nơi phục vụ. "+overlap+" phút đồng bộ khi nguồn còn mở nằm ngoài thời gian ngừng ghi."];
   },
   challenge:"Giữ 12 GB tồn đầu, truyền 36 GB/giờ, phát sinh 6 GB/giờ và kiểm cuối 5 phút. Tìm số phút đồng bộ thêm ít nhất để cửa sổ ngừng ghi không vượt 15 phút.",
   target:v=>v.backlog===12&&v.copy===36&&v.dirty===6&&v.verify===5&&v.overlap===12,
   hint:"15 − 5 = 10 phút cho truyền khi đã chốt, đủ để truyền 6 GB. Trước đó lượng tồn giảm (36 − 6) / 60 = 0,5 GB/phút.",link:"3.1"},
];
function numberVN(n){return n.toLocaleString("vi-VN",{maximumFractionDigits:2});}
window.D23.essays=[
  ["Thiết kế nơi chạy cổng đăng ký môn","Trường có đội lập trình nhỏ, muốn tự viết ứng dụng, giảm việc vá hệ điều hành. Hệ thống cũ phải nhận danh sách sinh viên từ ứng dụng mới. Chọn mô hình và cách kiểm tra hai hệ phối hợp.",
  ["Chọn PaaS và chỉ rõ phần trường quản lý là mã, dữ liệu và cấu hình quyền.","Tách quyết định PaaS khỏi quyết định công cộng/riêng/lai. Nêu một điều kiện triển khai.","Thống nhất định danh, định dạng và ý nghĩa trường dữ liệu, kiểm tra bằng một bản ghi mẫu có kết quả mong đợi."]],
  ["Chọn cách xử lý đỉnh tải","20 bài/phút đi vào hệ thống. Hai máy cùng host làm được tổng cộng 20 bài/phút. Hiện còn 40 bài chờ. Hãy nhận xét khả năng xóa hàng tồn và chịu lỗi, rồi đề xuất thay đổi.",
  ["Công suất bằng tốc độ đến nên 40 bài tồn chưa được xóa trong mô hình đều tải.","Nếu thêm công suất 5 bài/phút và các khâu khác còn dư, xóa tồn mất 40/5 = 8 phút.","Tách bản dự phòng sang host độc lập, chuẩn bị chuyển lưu lượng và dữ liệu. Nêu rủi ro nếu kho lưu trữ là điểm nghẽn."]],
  ["Thiết kế kho bài nộp","Cơ sở dữ liệu cần ổ đĩa; hệ thống mới phục vụ nhiều ảnh bất biến; ứng dụng cũ mở cùng tệp bằng đường dẫn trên hai máy. Chọn ba loại lưu trữ và nêu một rủi ro khi hai người cùng ghi.",
  ["Ổ khối cho ứng dụng cần thiết bị đĩa; ví dụ EBS.","Lưu đối tượng theo khóa cho ảnh; ví dụ S3. Kho tệp dùng chung cho ứng dụng phụ thuộc cây thư mục.","Phân tích mất cập nhật khi cùng ghi. Đề xuất khóa hoặc kiểm tra phiên bản theo khả năng của hệ thống."]],
  ["Phân tích sự cố lộ bài","Sinh viên A đăng nhập qua TLS và xem được bài của B. Đồng thời trường yêu cầu khôi phục trong 30 phút, mất tối đa 5 phút dữ liệu. Viết lời giải theo nguyên nhân, biện pháp, kiểm chứng.",
  ["Nhận ra lỗi phân quyền trên tài nguyên và mục tiêu bí mật bị ảnh hưởng. TLS và xác thực không tự kiểm tra quyền đọc bài.","Giới hạn quyền theo sinh viên/lớp; kiểm chứng A đọc được bài mình, bị từ chối bài B; xem xét nhật ký truy cập.","Nêu đúng RTO 30 phút và RPO 5 phút. Kiểm tra bằng lần phục hồi thử và đối chiếu dữ liệu thực tế."]]
];
