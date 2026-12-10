"""Sơ đồ Q17 và hàng đợi bài thi, khớp từng bước thuyết minh."""
import bang_giang as g

GREEN=g.AQUA
BLUE=g.BLUE
ORANGE="#994B1B"


def text(d,x,y,value,size=32,color=g.BLACK,bold=False,anchor="lm"):
    g.write(d,x,y,value,size,color,"bold" if bold else "normal",anchor)


def strip(d,caption):
    g.rr(d,(105,733,1810,804),g.NAVY,r=10)
    text(d,141,768,caption,33,g.WHITE,True)


def capacity(d,k):
    x0=441
    for i,(label,limit,used,ask) in enumerate([("vCPU",8,5,2),("RAM (GiB)",16,11,4)]):
        y=391+i*150
        text(d,134,y+32,label,37,g.BLACK,True)
        for j in range(limit):
            color=BLUE if j<used else GREEN if k and j<used+ask else g.LIGHT
            x=x0+81*j
            g.rr(d,(x,y,x+69,y+63),color,g.LINE if color==g.LIGHT else color,r=5)
        text(d,x0,y+96,f"Đang dùng {used}    ·    Xin thêm {ask}    ·    Hạn mức {limit}",29,g.FADE)
    strip(d,["Mỗi ô là 1 vCPU hoặc 1 GiB trong hạn mức của khoa.",
             "Màu xanh dương là đã dùng. Màu xanh lá là phần xin thêm.",
             "Nếu được cấp: dùng 7/8 vCPU và 15/16 GiB."][k])


def hosts(d,k):
    text(d,127,352,"Máy ảo Q17 cần 2 vCPU và 4 GiB trên cùng một host.",35,g.BLACK,True)
    headings=["Host","vCPU rảnh","RAM rảnh","Trạng thái Q17" if k==3 else "Đặt được Q17?"]
    cols=[152,462,871,1239]
    for x,h in zip(cols,headings):text(d,x,421,h,30,g.FADE,True)
    h1=("H1","4","2 GiB","Không đặt tại đây" if k==3 else "Thiếu 2 GiB")
    h2=[("H2","1","8 GiB","?"),("H2","1","8 GiB","Thiếu 1 vCPU"),
        ("H2","2","8 GiB","Đủ hai điều kiện"),("H2","0","4 GiB","Đã cấp Q17")][k]
    for i,record in enumerate([h1,h2]):
        y=458+i*103;g.rr(d,(118,y,1790,y+86),g.MINT if k>=2 and i==1 else g.WHITE,g.LINE,r=13)
        for j,value in enumerate(record):
            if j==3 and k==0:value="?"
            text(d,cols[j],y+43,value,36,(GREEN if k>=2 and i==1 else ORANGE) if j==3 else g.BLACK,True)
    strip(d,["Thử từng host trước khi cộng tài nguyên cả cụm.",
             "Cụm rảnh 5 vCPU và 10 GiB. Từng host đều thiếu một loại.",
             "Trước khi cấp Q17: H2 vừa được trả 1 vCPU, hiện rảnh 2 vCPU và 8 GiB.",
             "Sau khi cấp Q17: H2 còn (2 − 2) vCPU và (8 − 4) GiB."][k])


def trace(d,k):
    x0=220; unit=277; y=516
    d.line((x0,y,x0+5*unit,y),fill=g.LINE,width=7)
    for i,(minute,action) in enumerate([(0,"Tiếp nhận Q17"),(2,"Chọn H2"),(3,"Máy khởi động"),(5,"Đọc được bài")]):
        if i>1 and k==0:continue
        x=x0+unit*minute;upper=i%2==0;top=402 if upper else 609
        col=GREEN if i==3 else BLUE
        d.line((x,y,x,top+65 if upper else top-25),fill=col,width=4)
        d.ellipse((x-10,y-10,x+10,y+10),fill=col)
        text(d,x,top,f"08:0{minute}",40,col,True,"mm")
        text(d,x,top+46,action,32,g.BLACK,False,"mm")
    strip(d,["0 → 2 phút   ·   tiếp nhận và chờ đến khi tìm được vị trí đặt.",
             "Máy khởi động ở phút 3; sinh viên đọc được bài ở phút 5.",
             "Thời gian từ yêu cầu đến học được là 5 phút."][k])


def stack(d,k):
    names=["Cổng nộp bài","Hàng đợi","Tiến trình chấm","Kho điểm"]
    desc=["Nhận nội dung và cấp mã bài.","Giữ thông điệp chờ bên chấm lấy.",
          "Chạy mã chấm trong môi trường thực thi.","Lưu kết quả gắn với mã bài."]
    for i,(name,detail) in enumerate(zip(names,desc)):
        x=119+i*435
        if i:g.arrow(d,(x-53,498),(x-10,498),g.FADE,width=5)
        visible=i<(1,2,4)[k]
        g.rr(d,(x,375,x+368,671),g.WHITE if visible else g.LIGHT,g.LINE,r=14)
        text(d,x+25,420,str(i+1).zfill(2),29,GREEN,True)
        text(d,x+25,489,name,34,g.BLACK,True)
        if visible:g.lines(d,x+25,568,detail,320,29,g.FADE,gap=38)
    strip(d,["Mã tra cứu chứng minh cổng đã nhận bài.",
             "Hàng đợi cho phép cổng và bên chấm làm việc khác nhịp.",
             "Hoàn tất khi kết quả đã được ghi theo quy tắc của ứng dụng."][k])


def queue(d,k):
    done=3*k
    rows=[("Chờ trong hàng",list(range(done+4,10)),g.FADE),
          ("Đang chạy",list(range(done+1,min(done+4,10))),BLUE),("Đã hoàn tất",list(range(1,done+1)),GREEN)]
    text(d,132,345,f"Ngay sau phút {2*k}   ·   Lô có 9 bài",36,g.BLACK,True)
    for i,(name,ids,color) in enumerate(rows):
        y=396+i*98
        text(d,143,y+36,name,35,g.BLACK,True)
        for j,job in enumerate(ids):
            x=552+j*136
            g.rr(d,(x,y,x+119,y+70),color,r=9)
            text(d,x+60,y+35,f"B{job}",34,g.WHITE,True,"mm")
        if not ids:text(d,615,y+37,"0 bài",33,g.FADE)
    strip(d,["6 bài chờ + 3 đang chạy + 0 xong = 9.",
             "3 bài chờ + 3 đang chạy + 3 xong = 9.",
             "Phút 4  ·  0 chờ + 3 đang chạy + 6 xong = 9.",
             "Phút 6  ·  0 chờ + 0 đang chạy + 9 xong = 9."][k])


DIAGRAMS={"quota-budget":capacity,"host-fit":hosts,"request-trace":trace,"job-stack":stack,"job-queue":queue}
