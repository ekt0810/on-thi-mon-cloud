"""Sơ đồ trách nhiệm vận hành và khối lượng chờ đồng bộ theo thời gian."""
import bang_giang as g
from bang_cap_may import text, strip

GREEN=g.AQUA
BLUE=g.BLUE
ORANGE="#994B1B"


def pill(d,x,y,w,h,label,fill,ink=g.WHITE,size=32):
    g.rr(d,(x,y,x+w,y+h),fill,r=9)
    text(d,x+w/2,y+h/2,label,size,ink,True,"mm")


def offers(d,k):
    if k==0:
        text(d,123,365,"Sinh viên nhìn thấy cùng một cổng mượn sách",43,g.BLACK,True)
        for i,action in enumerate(["Tìm đầu sách","Gửi yêu cầu mượn","Xem kết quả"]):
            x=122+i*568
            pill(d,x,473,464,117,action,GREEN)
            if i<2:g.arrow(d,(x+476,531),(x+550,531),BLUE,width=5)
        strip(d,"Giao diện người dùng chưa cho biết trường mua dịch vụ ở lớp nào.")
        return
    rows=[("Gói 1","Dùng cổng mượn sách có sẵn","SaaS"),
          ("Gói 2","Đưa mã thư viện lên nền quản lý sẵn","PaaS"),
          ("Gói 3","Nhận máy ảo, tự cài môi trường chạy","IaaS")]
    for i,(name,action,kind) in enumerate(rows):
        y=344+i*124
        g.rr(d,(118,y,1794,y+103),g.WHITE,g.LINE,r=12)
        text(d,153,y+51,name,36,GREEN,True)
        if k:text(d,417,y+51,action,37,g.BLACK)
        if k==2:pill(d,1450,y+17,295,69,kind,BLUE)
    strip(d,["Hỏi cán bộ thư viện và nhóm kỹ thuật trường được giao thứ gì.",
             "Dùng ứng dụng   ·   đưa mã lên nền   ·   vận hành máy ảo.",
             "Cùng một chức năng cho sinh viên có thể dùng ba mô hình dịch vụ."][k])


def roles(d,k):
    columns=["IaaS","PaaS","SaaS"];rows=["Mã ứng dụng","Môi trường chạy","Hệ điều hành khách","Hạ tầng vật lý / ảo hóa"]
    for j,col in enumerate(columns):text(d,753+j*423,345,col,36,BLUE,True,"mm")
    for i,name in enumerate(rows):
        y=395+i*78;text(d,127,y+30,name,31,g.BLACK,True)
        for j in range(3):
            x=560+423*j
            if j>k and i<3:
                g.rr(d,(x,y,x+377,y+61),g.LIGHT,r=8)
                continue
            school=i<3 if j==0 else i==0 if j==1 else False
            pill(d,x,y,377,61,"Trường" if school else "Nhà cung cấp",GREEN if school else BLUE,size=29)
    strip(d,["IaaS  ·  trường vận hành hệ khách, môi trường chạy và mã ứng dụng.",
             "PaaS  ·  nhà cung cấp vá môi trường chuẩn; trường thử lại mã của mình.",
             "SaaS  ·  trường vẫn cấu hình danh tính và quyền sử dụng theo hợp đồng."][k])


def grid(d,k):
    names=["Riêng","Công cộng","Cộng đồng","Lai"]
    for i,name in enumerate(names):text(d,592+330*i,354,name,31,g.BLACK,True,"mm")
    for j,service in enumerate(["SaaS","PaaS","IaaS"]):
        y=397+100*j;text(d,143,y+35,service,36,g.BLACK,True)
        for i in range(4):
            x=442+330*i;focus=[(1,0),(1,1),(2,0)][k]
            visited=[(1,0),(1,1),(2,0)][:k+1]
            msg={(1,0):"Gốc",(1,1):"Đổi phạm vi",(2,0):"Đổi dịch vụ"}.get((j,i),"")
            if (j,i) in visited:
                pill(d,x,y,300,69,msg,GREEN if (j,i)==focus else g.SKY,
                     g.WHITE if (j,i)==focus else g.BLACK,29)
            else:g.rr(d,(x,y,x+300,y+69),g.WHITE,g.LINE,r=8)
    text(d,126,695,"Hàng = dịch vụ  ·  Cột = kiểu triển khai  ·  Ô có chữ = phương án đã xét.",27,g.FADE)
    strip(d,["Gốc  ·  trường đưa mã lên nền  +  hạ tầng dành riêng cho trường.",
             "Từ gốc: giữ PaaS, đổi hạ tầng sang phục vụ công chúng.",
             "Từ gốc: giữ hạ tầng riêng, đổi sang nhận và tự quản máy ảo."][k])


def rate(d,k):
    rows=[("Đầu vào","72 GB","80 Mb/s hiệu dụng"),
          ("Quy đổi","10 MB/s","0,6 GB/phút = 36 GB/giờ"),
          ("Bản ban đầu","72 ÷ 36 = 2 giờ","Nguồn vẫn đang nhận thay đổi")]
    for i,(label,number,detail) in enumerate(rows):
        y=349+i*120
        g.rr(d,(115,y,1799,y+97),g.MINT if i==k else g.WHITE if i<k else g.LIGHT,r=12)
        if i<=k:
            text(d,151,y+49,label,32,g.FADE,True);text(d,574,y+49,number,42,GREEN,True)
            text(d,1110,y+49,detail,31,g.BLACK)
    strip(d,["Đơn vị thập phân: 1 GB = 1.000 MB, 1 byte = 8 bit.",
             "80 Mb/s ÷ 8 = 10 MB/s. Nhân thời gian để quy ra mỗi phút, mỗi giờ.",
             "Hai giờ là thời gian chuyển 72 GB ban đầu."][k])


def backlog(d,k):
    text(d,124,348,"Trong lúc chép bản ban đầu, thay đổi mới tích lại 6 GB/giờ.",35,g.BLACK,True)
    for i,(tag,base,delta) in enumerate([("Bắt đầu",0,0),("Sau 1 giờ",36,6),("Sau 2 giờ",72,12)]):
        x=119+565*i;g.rr(d,(x,407,x+532,660),g.WHITE,g.LINE,r=12)
        text(d,x+24,457,tag,36,BLUE,True)
        if i==0 or k:
            text(d,x+24,538,f"Đã chép ban đầu: {base} GB",31,g.BLACK)
            text(d,x+24,600,f"Thay đổi chờ: {delta} GB",33,ORANGE,True)
    strip(d,["Ghi nhận đầy đủ các thay đổi để đồng bộ sau.",
             "Ban đầu đã đủ 72 GB. Phần thay đổi còn chờ 12 GB.",
             "Dừng ghi ngay: 12 / 0,6 + 5 = 25 phút, vượt hạn 15 phút."][k])


def catchup(d,k):
    if k==3:
        text(d,129,361,"Từ lúc khóa ghi đến khi nhận ghi tại kho mới",41,g.BLACK,True)
        x=181;y=486;scale=99
        pill(d,x,y,10*scale-3,102,"10 phút truyền 6 GB còn lại",BLUE,size=40)
        pill(d,x+10*scale,y,5*scale-3,102,"5 phút kiểm và chuyển",GREEN,size=35)
        for time in [0,10,15]:
            text(d,x+time*scale,y+139,str(time)+" phút",32,g.BLACK,True,"mm")
        strip(d,"Hết dữ liệu chờ ở phút 10. Cửa sổ ngừng ghi kết thúc ở phút 15.")
        return
    text(d,130,351,"Lượng thay đổi còn chờ ở từng mốc",32,g.FADE,True)
    x0=566;scale=79
    states=[("Bắt đầu đồng bộ tiếp",12),("Sau 12 phút vẫn cho ghi",6),("Sau 10 phút ngừng ghi",0)]
    for i,(name,val) in enumerate(states):
        if i>k:continue
        y=405+100*i;text(d,129,y+29,name,30,g.BLACK,True)
        g.rr(d,(x0,y,x0+12*scale,y+56),g.LIGHT,r=6)
        if val:g.rr(d,(x0,y,x0+scale*val,y+56),BLUE if i==0 else GREEN,r=6)
        text(d,x0+12*scale+25,y+29,f"{val} GB",37,g.BLACK,True)
    strip(d,["Khi còn ghi: mức giảm ròng = 36 − 6 = 30 GB/giờ.",
             "12 phút × 0,5 GB/phút = 6 GB giảm. Tại lúc chốt còn 6 GB.",
             "Sau khi khóa ghi: 6 / 0,6 = 10 phút để đưa phần tồn về 0."][k])


DIAGRAMS={"contract-offers":offers,"contract-roles":roles,"model-grid":grid,
          "copy-rate":rate,"copy-backlog":backlog,"copy-catchup":catchup}
