"""Bảng quyền, sơ đồ ranh giới và đồng hồ luyện phần trình bày cá nhân."""
import bang_giang as g
from bang_cap_may import text,strip

RED="#953D31"
GRAY="#576B70"


def vm_box(d,x,y,w,h,caption,fill):
    g.rr(d,(x,y,x+w,y+h),fill,r=10)
    text(d,x+w/2,y+h/2,caption,34,g.WHITE,True,"mm")


def layers(d,k):
    g.rr(d,(114,348,1008,677),g.WHITE,g.LINE)
    text(d,150,398,"Máy chủ H",39,g.BLACK,True)
    for i,vm in enumerate(["A","B"]):
        x=149+i*412;vm_box(d,x,460,381,92,"Máy ảo "+vm,g.BLUE if not i else g.AQUA)
    if k:
        text(d,150,612,"Trang 3 → khung 18",31,g.BLUE,True)
        text(d,561,612,"Trang 3 → khung 42",31,g.AQUA,True)
        text(d,150,652,"Số khung minh họa cho hai ngữ cảnh ánh xạ.",25,g.FADE)
    else:text(d,150,619,"Hai hệ khách đang chạy",33,g.FADE)
    if k==2:
        g.rr(d,(1088,348,1805,677),g.MINT,g.LINE)
        text(d,1122,398,"Hệ quản lý bản chụp",38,g.BLACK,True)
        for i,vm in enumerate(["A","B"]):
            text(d,1122,492+i*90,"Bản chụp "+vm+"  ·  quyền trên đối tượng",30,g.BLACK)
    strip(d,["Xác định tài sản đang xét trước khi kết luận về cách ly.",
             "Trang 3 của A và trang 3 của B thuộc hai ngữ cảnh khác nhau.",
             "Bộ nhớ đang chạy và bản chụp đĩa có cơ chế kiểm soát khác nhau."][k])


def rights(d,k):
    columns=[134,635,1205]
    for x,label in zip(columns,["Vai trò","Phục hồi bản chụp A","Phục hồi bản chụp B"]):
        text(d,x,355,label,34,g.FADE,True)
    for i,name in enumerate(["Nhóm A","Nhóm B","Trực vận hành"]):
        y=405+i*99;g.rr(d,(116,y,1797,y+83),g.WHITE,g.LINE,r=8)
        text(d,columns[0],y+41,name,35,g.BLACK,True)
        for j in range(2):
            okay=i==j
            error=k==2 and i==0 and j==1
            msg="Cho phép" if okay else "Từ chối"
            if error:msg="Cho phép  ·  sai quy tắc"
            if (k==1 and i!=j and i<2) or error:
                g.rr(d,(columns[j+1]-14,y+11,columns[j+1]+479,y+72),"#FCEADD" if error else g.SKY,r=8)
            text(d,columns[j+1],y+42,msg,32,RED if error else g.AQUA if okay else GRAY,True)
    strip(d,["Chính sách mong đợi theo vai trò và đối tượng.",
             "Kiểm tra cả hai hướng A → B và B → A đều bị từ chối.",
             "Kết quả quan sát: nhóm A được quyền phục hồi bản B do chia sẻ cũ."][k])


def failure(d,k):
    g.rr(d,(127,369,980,662),g.WHITE,g.LINE)
    text(d,164,418,"Host H   /   "+("đã mất nguồn" if k else "đang cấp nguồn"),37,RED if k else g.BLACK,True)
    for n,v in enumerate(["A","B"]):
        vm_box(d,164+n*399,484,363,109,"VM "+v+("  ·  dừng" if k else "  ·  chạy"),GRAY if k else g.AQUA)
    g.rr(d,(1030,369,1799,662),g.MINT,g.LINE)
    text(d,1062,418,"Câu hỏi cần kiểm",36,g.BLACK,True)
    g.lines(d,1062,510,["Vai trò nào được phục hồi bản chụp nào?","Nếu host H ngừng, lớp có học được không?",
            "Dịch vụ ở nơi phục hồi có mở đúng bài cho đúng lớp?"][k],680,35,g.BLACK,gap=46)
    strip(d,["Đúng quyền trên bản chụp là bằng chứng cho chính sách truy cập.",
             "Một host chung tạo điểm lỗi chung cho hai máy đang chạy.",
             "Diễn tập ở một nơi có thể phục hồi và kiểm tra hành trình của học viên."][k])


def loads(d,k):
    for i,(name,task,criterion) in enumerate([("Trong đêm","Xử lý 480 phiếu","Kiểm xong chậm nhất lúc 07:00."),
                                               ("Giờ công bố","Tra cứu trực tuyến","Đáp ứng đủ nhanh dưới tải công bố.")]):
        x=120+850*i
        g.rr(d,(x,365,x+805,671),g.WHITE,g.LINE)
        text(d,x+34,419,name,31,g.AQUA,True)
        text(d,x+34,506,task,44,g.BLACK,True)
        if k>=i+1:text(d,x+34,602,criterion,32,g.FADE)
    strip(d,["Cùng phục vụ một kỳ thi, nhưng người dùng chờ hai kết quả khác nhau.",
             "Theo lô: kiểm số lượng, tính đúng và thời hạn hoàn thành.",
             "Tương tác: đo thời gian trả kết quả và tỷ lệ lỗi khi có tải."][k])


def speaking(d,count=None):
    g.rr(d,(113,329,1799,701),g.NAVY,r=16)
    text(d,151,385,"Trình bày thành lời",39,g.WHITE,True)
    text(d,151,461,"480 phiếu     ·     2 tiến trình     ·     6 phiếu/phút mỗi tiến trình",36,g.WHITE,True)
    text(d,151,518,"Khởi động đồng thời 5 phút  →  xử lý lô  →  kiểm tra cuối 5 phút",34,g.WHITE)
    text(d,151,577,"Hai tiến trình chia đều; các giai đoạn nối tiếp, bỏ qua chi phí khác.",31,"#DCE9E7")
    text(d,151,647,"Hạn công bố 07:00  ·  Muộn nhất bắt đầu lúc nào?",35,g.AMBER,True)
    if count is not None:
        cx,cy=1683,420
        d.ellipse((cx-66,cy-66,cx+66,cy+66),outline="#63888A",width=5)
        d.arc((cx-66,cy-66,cx+66,cy+66),start=-90,end=-90+360*count/60,fill=g.AMBER,width=6)
        text(d,cx,cy,str(count),47,g.AMBER,True,"mm")
    strip(d,"Nêu dạng tải, phép tính, giờ bắt đầu và cách kiểm chứng cho lô lẫn cổng tra cứu.")


def solution(d,k):
    text(d,123,356,"2 tiến trình × 6 phiếu/phút = 12 phiếu/phút",42,g.BLACK,True)
    text(d,123,431,"480 phiếu ÷ 12 phiếu/phút = 40 phút xử lý",37,g.AQUA,True)
    if k:
        x=176;y=544;scale=30
        for name,n,c,task in [("5 phút",5,GRAY,"Khởi động"),("40 phút",40,g.BLUE,"Xử lý lô"),("5 phút",5,g.AQUA,"Kiểm cuối")]:
            text(d,x+n*scale/2,y-32,task,29,c,True,"mm")
            vm_box(d,x,y,n*scale-3,77,name,c);x+=n*scale
        for minute,t in [(0,"06:10"),(5,"06:15"),(45,"06:55"),(50,"07:00")]:
            text(d,176+minute*scale,657,t,28,g.BLACK,True,"mm")
    strip(d,["Tốc độ của cả lô cần có đơn vị phiếu/phút.",
             "5 + 40 + 5 = 50 phút. Bắt đầu muộn nhất lúc 06:10.",
             "Kiểm đủ 480 phiếu hợp lệ; đo độ trễ và tỷ lệ lỗi khi cổng chịu tải."][k])


def rubric(d,k):
    criteria=[("1","Dạng tải","Lô có hạn hoàn tất; tra cứu cần phản hồi khi có tải."),
              ("2","Tốc độ và thời gian","12 phiếu/phút → 40 phút xử lý."),
              ("3","Mốc khởi động","Tính cả hai bước 5 phút → muộn nhất 06:10."),
              ("4","Bằng chứng","Kiểm đủ lô; đo độ trễ và tỷ lệ lỗi của cổng.")]
    for i,(n,name,meaning) in enumerate(criteria):
        y=329+i*92
        if i>[1,2,3][k]:continue
        g.rr(d,(120,y,1795,y+78),g.WHITE,g.LINE,r=7)
        text(d,149,y+38,n,28,g.AQUA,True);text(d,221,y+38,name,33,g.BLACK,True)
        text(d,697,y+38,meaning,32,g.FADE)
    strip(d,"Mỗi ý đã tự giải thích được tính 1 điểm trong thang tự chấm của bài này.")


DIAGRAMS={"tenant-layers":layers,"tenant-rights":rights,"tenant-failure":failure,"load-pair":loads,
          "oral-solution":solution,"oral-rubric":rubric}
