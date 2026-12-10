"""Hình diễn giải theo tỷ lệ thực. Trục của từng cảnh giữ nguyên khi đổi bước."""
from functools import lru_cache
from PIL import Image, ImageDraw
import bang_giang as g

PAPER="#F5F4EC"; INK="#172E39"; MUTED="#546A70"; EDGE="#BCCAC9"
TEAL="#006F66"; BLUE="#2556A6"; ORANGE="#AC521F"; PALE="#DBE9DF"
WHITE="#FFFFFF"; RED="#933E36"; DARK="#12323A"


def label(d,x,y,text,size=32,color=INK,bold=False,anchor="lm"):
    g.write(d,x,y,text,size,color,"bold" if bold else "normal",anchor)


def bar(d,x,y,w,h,color):
    if w>1:d.rounded_rectangle((x,y,x+w,y+h),radius=min(7,h//4),fill=color)


def takeaway(d,text):
    bar(d,110,739,1700,69,DARK)
    label(d,141,772,text,32,WHITE,True)


def legend(d,items):
    x=125
    for text,color in items:
        bar(d,x,323,21,21,color);label(d,x+34,333,text,30,MUTED)
        x+=d.textlength(text,font=g.font(30))+98


def baseline(d,k,f):
    if k:legend(d,[("Kiểm danh sách",TEAL),("Kết xuất phiếu",BLUE)])
    else:label(d,130,336,"Toàn bộ công việc trên một lõi",32,MUTED)
    x=185;y=453;scale=25
    bar(d,x,y,1500,105,"#DFE6E2")
    if not k:
        bar(d,x,y,1500*f,105,DARK)
        if f>.92:label(d,935,505,"Một lõi chạy trọn lô",43,WHITE,True,"mm")
    else:
        bar(d,x,y,12*scale,105,TEAL);bar(d,x+12*scale,y,48*scale,105,BLUE)
        label(d,x+150,y+51,"12 phút",40,WHITE,True,"mm");label(d,x+900,y+51,"48 phút",40,WHITE,True,"mm")
    for t in ([0,60] if not k else [0,12,60]):
        xx=x+t*scale;d.line((xx,560,xx,579),fill=MUTED,width=3)
        label(d,xx,611,str(t),32,INK,True,"mm")
    label(d,1690,670,"Thời gian từ lúc bắt đầu (phút)",31,MUTED,False,"rm")
    takeaway(d,["Một lô làm hết 60 phút trên một lõi. Hãy dự đoán cho 4 lõi.",
                "Kiểm xong danh sách mới có thể bắt đầu kết xuất phiếu.",
                "Cùng một lô công việc  ·  lõi giống nhau  ·  chia đều phần độc lập."][k])


def lanes(d,k,f):
    legend(d,[("Kiểm danh sách",TEAL),("Kết xuất một phần tư lô",BLUE),("Chờ đầu vào","#CBD4D0")])
    x0=395;unit=46
    for i in range(4):
        y=388+68*i;label(d,145,y+21,"Lõi "+str(i+1),31,INK,True)
        bar(d,x0,y,24*unit,43,"#E1E6E1")
        bar(d,x0,y,12*unit*(f if k==0 else 1),43,TEAL if i==0 else "#CBD4D0")
        if k:bar(d,x0+12*unit,y,12*unit*(f if k==1 else 1),43,BLUE)
    for t in (0,12,24):
        x=x0+t*unit;d.line((x,650,x,666),fill=MUTED,width=3);label(d,x,690,str(t)+" phút",29,INK,True,"mm")
    takeaway(d,["Ba lõi đang chờ danh sách hợp lệ.",
                "48 phút công ÷ 4 lõi = 12 phút trôi qua khi kết xuất.",
                "Cả lô xong ở phút 24. Hệ số tăng tốc là 60 / 24 = 2,5."][k])


def stacked(d,k,f,overhead=False):
    legend(d,[("Tuần tự",TEAL),("Chia đều",BLUE)]+([("Phối hợp",ORANGE)] if overhead else []))
    x=417
    rows=([("4 lõi",12,12,1),("8 lõi",12,6,8)] if overhead else
          [("2 lõi",12,24,0),("4 lõi",12,12,0),("8 lõi",12,6,0)])
    scale=43 if overhead else 31
    for i,(name,a,b,c) in enumerate(rows):
        show=(i<=k if overhead else (i<2 or k>=1))
        if not show:continue
        y=408+i*102;label(d,143,y+34,name,39,INK,True)
        cursor=x
        for duration,color in [(a,TEAL),(b,BLUE),(c,ORANGE)]:
            if duration:
                bar(d,cursor,y,scale*duration-2,64,color)
                if scale*duration>74:label(d,cursor+scale*duration/2,y+31,str(duration),32,WHITE,True,"mm")
                cursor+=scale*duration
        label(d,cursor+26,y+31,f"{a+b+c} phút",35,INK,True)
        if overhead and i==0:
            centre=cursor-scale/2
            d.line((centre,y+66,centre,y+79),fill=ORANGE,width=3)
            label(d,centre+12,y+81,"1 phút phối hợp",25,ORANGE,True)
    if not overhead and k==2:
        xlim=x+12*scale;d.line((xlim,387,xlim,697),width=4,fill=ORANGE)
        label(d,xlim+15,700,"Giới hạn 12 phút",28,ORANGE,True)
    takeaway(d,(["4 lõi  ·  12 + 12 + 1 = 25 phút.","8 lõi  ·  12 + 6 + 8 = 26 phút.",
                  "Phần kết xuất giảm 6 phút, nhưng phối hợp tăng 7 phút."] if overhead else
                ["2 → 4 lõi tiết kiệm 12 phút.","4 → 8 lõi tiết kiệm thêm 6 phút.",
                 "Với cùng khối lượng, mức tăng tốc tiến tới 60 / 12 = 5 lần."])[k])


def desk(d,x,y,w,h,heading,text,sub,color):
    g.rr(d,(x,y,x+w,y+h),WHITE,EDGE,r=17)
    label(d,x+30,y+42,heading,27,color,True)
    label(d,x+30,y+114,text,47,INK,True)
    label(d,x+30,y+179,sub,31,MUTED)


def receipt(d,k,f):
    desk(d,118,375,721,259,"TRƯỜNG A  /  NHẬN HỒ SƠ","00:15  ·  ngày 02/12","Giờ địa phương  ·  UTC+07:00",TEAL)
    if k:
        g.arrow(d,(875,505),(1017,505),MUTED)
        desk(d,1050,375,744,259,"TRƯỜNG B  /  XÉT HẠN","17:30  ·  ngày 01/12","Hạn công bố theo UTC",BLUE)
    takeaway(d,["Mai nộp sau nửa đêm ở trường A.","Đưa giờ nộp và hạn chót về cùng trục trước khi so sánh.",
                "Kết quả cần kiểm là quyết định đúng hạn hay quá hạn."][k])


def clocks(d,k,f):
    label(d,130,348,"00:15 ngày 02/12  (UTC+07:00)",35,INK,True)
    g.arrow(d,(713,347),(879,347),TEAL)
    label(d,920,348,"17:15 ngày 01/12  (UTC)",35,TEAL,True)
    x=192;y=539
    unit=207 if k==2 else 1450
    ticks=([(float(n),["17h","18h","19h","20h","21h","22h","23h","0h"][n]) for n in range(8)] if k==2
           else [(0,"17:00"),(.25,"17:15"),(.5,"17:30"),(.75,"17:45"),(1,"18:00")])
    label(d,1740,408,"Trục UTC  ·  "+("7 giờ 30 phút" if k==2 else "1 giờ"),26,MUTED,False,"rm")
    d.line((x,y,x+(7.5 if k==2 else 1)*unit,y),fill=EDGE,width=8)
    for hours,tick in ticks:
        xx=x+hours*unit;d.line((xx,y-9,xx,y+13),fill=MUTED,width=3)
        label(d,xx,y+44,tick,27,MUTED,False,"mm")
    def dot(hours,text,color,row,side):
        xx=x+hours*unit;cy=455 if row==0 else 674
        d.line((xx,y,xx,cy),fill=color,width=4);d.ellipse((xx-10,y-10,xx+10,y+10),fill=color)
        label(d,xx+(14 if side=="lm" else -14),cy,text,28,color,True,side)
    dot(.25,"Nộp 17:15",TEAL,0,"lm")
    if k:dot(.5,"Hạn 17:30",BLUE,1,"lm")
    if k==2:dot(7.25,"Nhập sai 00:15 ngày 02/12",RED,0,"rm")
    if k==1:
        a=x+.25*unit;b=x+.5*unit
        d.line((a,501,b,501),fill=TEAL,width=3)
        label(d,(a+b)/2,481,"15 phút",29,TEAL,True,"mm")
    takeaway(d,["Giờ UTC = giờ địa phương − độ lệch. Trừ 7 giờ làm đổi cả ngày.",
                "17:15Z sớm hơn 17:30Z đúng 15 phút.",
                "Bỏ độ lệch, máy sẽ xếp hồ sơ muộn 6 giờ 45 phút."][k])


def ids(d,k,f):
    for i,(campus,name) in enumerate([("A","Mai"),("B","Bình")]):
        y=376+i*135
        label(d,135,y+49,"Trường "+campus,38,INK,True)
        bar(d,423,y,278,93,TEAL if i==0 else BLUE)
        label(d,562,y+46,"041",48,WHITE,True,"mm")
        if k:
            g.arrow(d,(744,y+45),(902,y+45),MUTED)
            g.rr(d,(936,y,1416,y+93),WHITE,EDGE,r=13)
            label(d,1176,y+46,"("+campus+', "041")',39,INK,True,"mm")
            label(d,1490,y+45,name,43,INK,True)
    takeaway(d,["Cùng một chuỗi mã nội bộ có thể thuộc về hai người.",
                "Định danh phải mang đủ ngữ cảnh và giữ nguyên số 0 đầu chuỗi.",
                "Sau bước nhận diện, kiểm tra người xem được phân công hồ sơ nào."][k])


def boundary(d,k,f):
    for j,(t,tag,ok) in enumerate([("17:29:59","Trước 1 giây",True),("17:30:00","Đúng hạn",True),
                                    ("17:30:01","Sau 1 giây",False)]):
        x=118+569*j
        g.rr(d,(x,373,x+536,668),WHITE,EDGE,r=17)
        label(d,x+29,426,tag,33,MUTED,True)
        label(d,x+29,502,t,49,INK,True)
        if k:label(d,x+29,598,"Nhận hồ sơ" if ok else "Xếp muộn",38,TEAL if ok else RED,True)
    takeaway(d,["Theo quy ước của đề, đúng giờ đóng cổng vẫn hợp lệ.",
                "Tất cả mốc theo UTC. Quy tắc nhận: thời điểm đến ≤ hạn.",
                "Trao đổi đúng giữa hai hệ đang chạy và chuyển ứng dụng là hai việc riêng."][k])


def requests(d,k,f):
    for i,(name,steps) in enumerate([("Phòng 1",["Gửi phiếu","Kỹ thuật viên","Cấu hình máy"]),
                                     ("Phòng 2",["Chọn cấu hình","Bộ cấp tự động","Máy từ nhóm chung"])]):
        if i>k:continue
        y=392+173*i;label(d,127,y+42,name,34,INK,True)
        for j,title in enumerate(steps):
            x=411+j*471
            if j:g.arrow(d,(x-74,y+44),(x-15,y+44),MUTED)
            bar(d,x,y,371,89,TEAL if i else "#526974")
            label(d,x+185,y+43,title,32,WHITE,True,"mm")
    takeaway(d,["Cả hai phòng truy cập được qua mạng.","Cấp tự động và trả về nhóm chung khi hết nhu cầu.",
                "Kiểm thêm mức co giãn và số liệu sử dụng."][k])


def five(d,k,f):
    rows=[("Tự phục vụ","Giảng viên tự yêu cầu và trả máy trong hạn mức."),
          ("Truy cập mạng rộng","Truy cập từ các loại thiết bị khách được hỗ trợ."),
          ("Dùng chung tài nguyên","Nhiều lớp nhận tài nguyên từ cùng một nhóm."),
          ("Co giãn nhanh","Cấp thêm khi tải tăng, thu lại khi tải giảm."),
          ("Đo mức sử dụng","3 máy × 2 giờ = 6 máy-giờ trong báo cáo lớp.")]
    for i,(name,evidence) in enumerate(rows):
        active=i<=(1,3,4)[k];y=328+77*i
        bar(d,120,y,1672,68,WHITE if active else "#E7EBE4")
        label(d,150,y+33,str(i+1).zfill(2),27,TEAL if active else MUTED,True)
        if active:
            label(d,239,y+33,name,32,TEAL,True)
            label(d,753,y+33,evidence,32,INK)
    takeaway(d,["Ai phải làm gì để người dùng nhận được máy?",
                "Tài nguyên lấy từ đâu? Số lượng thay đổi khi nào?",
                "Đo lường có thể phục vụ phân bổ chi phí nội bộ."][k])


def deployments(d,k,f):
    options=[("Cộng đồng","Nhiều tổ chức, chung yêu cầu, hạ tầng dành cho thành viên."),
             ("Riêng","Chỉ một tổ chức sử dụng hạ tầng."),("Công cộng","Chào hạ tầng cho công chúng."),
             ("Lai","Các hạ tầng riêng biệt liên kết để chuyển dữ liệu hay ứng dụng.")]
    for i,(name,desc) in enumerate(options):
        if i>(0,2,3)[k]:continue
        y=338+i*96;col=[TEAL,BLUE,"#6E587B",ORANGE][i]
        bar(d,125,y,319,76,col);label(d,284,y+37,name,34,WHITE,True,"mm")
        label(d,492,y+37,desc,34,INK)
    takeaway(d,["Ba trường cùng quy chế khảo thí, chỉ thành viên được sử dụng.",
                "Xét phạm vi người dùng hạ tầng, kể cả khi ứng dụng bắt đăng nhập.",
                "Trong mô hình lai, nêu rõ các hạ tầng và cách chúng liên kết."][k])


def incident(d,k,f):
    x0,x1,x2=189,570,1713;y=490
    d.line((x0,y,x2,y),fill=EDGE,width=8)
    d.ellipse((x1-12,y-12,x1+12,y+12),fill=RED)
    label(d,x1,386,"Sự cố 10:00",52,RED,True,"mm")
    d.line((x1,420,x1,y-13),fill=RED,width=3)
    g.arrow(d,(x1-14,y),(x0,y),TEAL,7);g.arrow(d,(x1+14,y),(x2,y),BLUE,7)
    label(d,(x0+x1)/2,554,"Dữ liệu được phép mất",35,TEAL,True,"mm")
    label(d,(x1+x2)/2,554,"Thời gian gián đoạn cho phép",35,BLUE,True,"mm")
    label(d,(x0+x1)/2,628,("RPO  ≤  " if k else "")+"10 phút",45,INK,True,"mm")
    label(d,(x1+x2)/2,628,("RTO  ≤  " if k else "")+"30 phút",45,INK,True,"mm")
    takeaway(d,["Một giới hạn nhìn ngược về dữ liệu. Một giới hạn nhìn tới dịch vụ.",
                "RPO đo độ xa của điểm dữ liệu; RTO đo khoảng ngừng phục vụ.",
                "Đây là mục tiêu. Muốn chấm đạt hay trượt, phải có số đo."][k])


def owners(d,k,f):
    levels=[("Ứng dụng tra cứu","Trường"),("Hệ điều hành khách","Trường"),
            ("Lớp giám sát máy ảo","Nhà cung cấp"),("Máy vật lý","Nhà cung cấp")]
    for i,(name,owner) in enumerate(levels):
        y=329+95*i;guest=i<2
        bar(d,135,y,923,76,TEAL if guest else BLUE)
        label(d,177,y+38,name,34,WHITE,True)
        if k==2 or (k==1 and guest):label(d,1131,y+38,owner,36,TEAL if guest else BLUE,True)
    takeaway(d,["Đọc từ ứng dụng xuống phần cứng. Đường ranh nằm dưới hệ khách.",
                "Trường quản lý từng máy khách trong hợp đồng minh họa.",
                "Nhà cung cấp bảo trì lớp giám sát và phần cứng theo hợp đồng."][k])


def canary(d,k,f):
    for j in range(3):
        x=126+j*550;active=j<3-k
        col=TEAL if active else MUTED
        g.rr(d,(x,393,x+486,648),WHITE,EDGE,r=15)
        g.server(d,x+34,429,col,.95)
        label(d,x+180,469,"Máy "+str(j+1),38,INK,True)
        label(d,x+33,577,"30 lượt/giây" if active else "Ngoài nhóm nhận tải",34,col,True)
    takeaway(d,["3 × 30 = 90 lượt/giây  ·  tải cần 50.",
                "2 × 30 = 60 lượt/giây  ·  còn dư 10 theo giả thiết.",
                "1 × 30 = 30 lượt/giây  ·  thiếu 20 nếu rút thêm máy."][k])


def acceptance(d,k,f):
    for j,(head,text) in enumerate([("Lớp hệ thống","Khởi động, phiên bản, dịch vụ cần thiết, quyền."),
                                   ("Lớp ứng dụng","Đúng tài khoản mở đúng phiếu; ngoài phạm vi bị từ chối."),
                                   ("Quyết định","Phép thử đạt → tăng tải. Phép thử lỗi → giữ máy ngoài nhóm.")]):
        y=349+125*j
        bar(d,126,y,1667,99,WHITE if j<=k else "#E6EBE5")
        if j<=k:
            label(d,164,y+49,head,34,TEAL,True)
            label(d,618,y+49,text,33,INK)
    takeaway(d,["Máy chạy là điều kiện cần để tiến tới kiểm tra nghiệp vụ.",
                "Dùng hồ sơ giả đã biết kết quả và đo tác động khi nhận tải.",
                "Giữ bằng chứng theo máy và thời điểm thay đổi."][k])


def snapshot(d,k,f):
    desk(d,127,373,762,269,"TRONG BẢN CHỤP ĐĨA","Ổ đĩa máy khách","Hệ điều hành, cấu hình và tệp cục bộ.",TEAL)
    if k:
        desk(d,1028,373,755,269,"NGOÀI BẢN CHỤP NÀY","Cơ sở dữ liệu điểm","Dịch vụ ngoài máy có vòng đời riêng.",BLUE)
        d.line((950,375,950,647),fill=EDGE,width=4)
    takeaway(d,["Hạn chế quyền đọc và khôi phục bản chụp có dữ liệu nhạy cảm.",
                "Khôi phục đĩa máy khách chưa khôi phục dữ liệu ở dịch vụ ngoài.",
                "Thử tính tương thích của phiên bản ứng dụng với dữ liệu hiện tại."][k])


def eventline(d,k,recovery_time):
    x0,x1=215,1718;y=523
    def pos(t):return x0+(x1-x0)*t/(35 if recovery_time else 20)
    d.line((x0,y,x1,y),fill=EDGE,width=7)
    def event(t,clock,title,col,above=True,align="mm"):
        x=pos(t);yy=397 if above else 631
        d.line((x,y,x,yy+66 if above else yy-28),fill=col,width=4)
        d.ellipse((x-10,y-10,x+10,y+10),fill=col)
        label(d,x,yy,clock,40,col,True,align);label(d,x,yy+43,title,28,INK,False,align)
    if recovery_time:
        event(0,"10:00","Ngừng phục vụ",RED,True,"lm")
        event(18,"10:18","Máy ứng dụng chạy",MUTED,False)
        if k:event(27,"10:27","Mở và lưu bài thành công",BLUE,True)
        event(30,"10:30","Hạn phục hồi",TEAL,False)
        msg=["Mốc 10:18 chỉ cho biết máy đã khởi động.",
             "Dịch vụ dùng được sau 27 phút  ≤  mục tiêu 30 phút.",
             "RTO đạt  ·  27/30 phút. RPO trượt  ·  15/10 phút."]
    else:
        event(5,"09:45","Dữ liệu có thể phục hồi",BLUE,True)
        event(18,"09:58","Sao lưu hoàn tất",MUTED,False)
        event(20,"10:00","Sự cố",RED,True,"rm")
        if k==2:event(10,"09:50","Mốc tối thiểu để đạt",TEAL,False)
        msg=["Mốc cuối của dữ liệu và mốc hoàn tất bản sao là hai sự kiện.",
             "10:00 − 09:45 = 15 phút  >  mục tiêu 10 phút.",
             "Cần khôi phục được dữ liệu tới ít nhất 09:50 trong tình huống này."]
    takeaway(d,msg[k])


PANELS={"baseline":baseline,"lanes":lanes,"ceiling":stacked,"overhead":lambda d,k,f:stacked(d,k,f,True),
        "receipt":receipt,"clocks":clocks,"ids":ids,"boundary":boundary,"requests":requests,"five":five,
        "deployments":deployments,"incident":incident,"recoverypoint":lambda d,k,f:eventline(d,k,False),
        "recoverytime":lambda d,k,f:eventline(d,k,True),"owners":owners,"canary":canary,
        "acceptance":acceptance,"snapshot":snapshot}


def exercise(d,s,k,count):
    g.rr(d,(110,316,1810,804),DARK,r=18)
    g.lines(d,148,369,s.question,1440,41,WHITE,"bold",gap=50)
    d.line((146,463,1762,463),fill="#658388",width=2)
    for i,choice in enumerate(s.labels):
        y=522+101*i;correct=k and i==s.answer
        col=g.AMBER if correct else WHITE
        label(d,161,y,"ABC"[i],37,col,True)
        label(d,247,y,choice,37,col,correct)
    if count is not None:
        d.ellipse((1655,338,1747,430),outline=g.AMBER,width=4)
        label(d,1701,384,str(count),39,g.AMBER,True,"mm")


def make_board(chapter,scenes,quiz):
    def draw(i,k,count=None,progress=1):
        scene=scenes[i];im=Image.new("RGB",(1920,1080),PAPER);d=ImageDraw.Draw(im)
        label(d,110,69,"D23    /    "+chapter,27,TEAL,True)
        for j in range(len(scenes)):
            bar(d,1500+60*j,61,47,10,TEAL if j<=i else EDGE)
        size=61
        while d.textlength(scene.title,font=g.font(size,"bold"))>1680:size-=2
        label(d,109,195,scene.title,size,INK,True)
        d.line((110,283,1810,283),fill=EDGE,width=2)
        if scene.kind=="quiz" and scene.question:exercise(d,scene,k,count)
        elif scene.kind=="quiz":quiz(d,scene,k,count)
        else:PANELS[scene.kind](d,k,progress)
        d.line((110,831,1810,831),fill=EDGE,width=2)
        label(d,110,1036,scene.page,24,MUTED)
        return im
    return lru_cache(maxsize=32)(draw)
