"""Bảng giảng 1920 × 1080 với các trạng thái được đồng bộ theo lời nói."""
import math
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from noidung import scenes

W, H = 1920, 1080
PAPER="#F6F5EF"; BLACK="#142B36"; BLUE="#214FC9"; AQUA="#007A72"
FADE="#647780"; LINE="#C0CBCD"; WHITE="#FFFFFF"; MINT="#E0F1E9"
SKY="#E5EBFA"; AMBER="#FFBE65"; LIGHT="#EBEEE9"; NAVY="#112C36"
FONT=Path("C:/Windows/Fonts")
CHAPTER=["TÌNH HUỐNG MỞ ĐẦU","TỔNG QUAN","KIẾN TRÚC VÀ ẢO HÓA",
         "TRUY NHẬP VÀ LƯU TRỮ","BẢO MẬT","TỔNG KẾT"]


@lru_cache(None)
def font(size,style="normal"):
    return ImageFont.truetype(str(FONT/{"normal":"segoeui.ttf","bold":"segoeuib.ttf",
                                        "light":"segoeuil.ttf","mono":"consola.ttf"}[style]),size)


def write(d,x,y,s,size=34,col=BLACK,style="normal",anchor="lm"):
    d.text((x,y),s,font=font(size,style),fill=col,anchor=anchor)


def wrap(d,s,limit,size=35,style="normal"):
    result=[]; line=""
    for word in s.split():
        test=(line+" "+word).strip()
        if line and d.textlength(test,font=font(size,style))>limit:
            result.append(line); line=word
        else:
            line=test
    return result+[line] if line else result


def lines(d,x,y,s,limit,size=34,col=BLACK,style="normal",gap=45):
    for n,t in enumerate(wrap(d,s,limit,size,style)):
        write(d,x,y+n*gap,t,size,col,style)


def rr(d,box,fill,outline=None,r=18,width=2):
    d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)


def arrow(d,a,b,col=BLUE,width=6):
    d.line([a,b],fill=col,width=width)
    angle=math.atan2(b[1]-a[1],b[0]-a[0])
    d.polygon([b]+[(b[0]-20*math.cos(angle+t),b[1]-20*math.sin(angle+t)) for t in (-.46,.46)],fill=col)


def server(d,x,y,col,scale=1):
    for i in range(3):
        dy=i*30*scale
        rr(d,(x,y+dy,x+124*scale,y+dy+22*scale),col,r=4)
        d.ellipse((x+10*scale,y+dy+8*scale,x+17*scale,y+dy+15*scale),fill=WHITE)
        d.line((x+27*scale,y+dy+12*scale,x+72*scale,y+dy+12*scale),fill=WHITE,width=2)


def pict(d,x,y,key,col):
    if key in ("Cấp thêm máy","Ứng dụng","Lưu khối","Riêng"):
        server(d,x,y,col)
    elif key in ("Kho dữ liệu","Lưu đối tượng"):
        for i in range(3):
            xx=x+i*29; yy=y+44-i*20
            rr(d,(xx,yy,xx+64,yy+44),PAPER,col,r=7,width=4)
            d.line((xx+13,yy+17,xx+47,yy+17),fill=col,width=3)
    elif key in ("Lưu tệp","Phân quyền","Lai"):
        for j in range(2):
            xx=x+55+j*52
            d.line([(x+20,y+18),(x+20,y+49),(xx,y+49),(xx,y+64)],fill=col,width=5)
            rr(d,(xx-12,y+62,xx+15,y+84),col,r=4)
        rr(d,(x,y,x+41,y+28),col,r=4)
    elif key in ("Trình duyệt","Xác thực","Bí mật"):
        rr(d,(x,y,x+120,y+78),None,col,r=7,width=5)
        d.line((x+3,y+20,x+118,y+20),fill=col,width=4)
        d.line([(x+29,y+49),(x+47,y+62),(x+84,y+33)],fill=col,width=5)
    else:
        for j in range(4):
            h=20+j*14
            if key=="Thu hồi": h=82-j*15
            rr(d,(x+j*28,y+82-h,x+18+j*28,y+82),col,r=3)


def flow(d,s,k):
    for n,(label,detail) in enumerate(s.rows):
        x=116+n*583; active=n<=k
        if n:
            arrow(d,(x-114,524),(x-18,524),BLUE if active else LINE)
        rr(d,(x,365,x+447,712),WHITE if active else LIGHT,BLUE if n==k else LINE)
        if active:
            pict(d,x+37,405,label,BLUE if n==k else AQUA)
            write(d,x+36,551,label,43,BLACK,"bold")
            lines(d,x+36,620,detail,382,31,FADE,gap=38)
        else:
            write(d,x+35,445,f"0{n+1}",38,FADE,"mono")
            d.line((x+36,542,x+265,542),fill=LINE,width=4)


def choices(d,s,k):
    width=780 if len(s.rows)==4 else 488
    for n,(label,detail) in enumerate(s.rows):
        if len(s.rows)==4:
            x=110+(n%2)*855; y=352+(n//2)*200; h=169
        else:
            x=110+n*570; y=376; h=327
        active=n<=k; col=BLUE if n==k else AQUA
        rr(d,(x,y,x+width,y+h),WHITE if active else LIGHT,col if n==k else LINE)
        if active:
            if len(s.rows)==4:
                write(d,x+28,y+44,label,40,col,"bold")
                lines(d,x+28,y+104,detail,width-50,32,BLACK,gap=36)
            else:
                pict(d,x+29,y+31,label,col)
                write(d,x+28,y+159,label,40,col,"bold")
                lines(d,x+28,y+229,detail,width-55,32,BLACK,gap=39)
        else:
            write(d,x+25,y+46,f"0{n+1}",31,FADE,"mono")
    if s.chapter==4 and k==3:
        write(d,113,760,"Tầng hạ tầng     →     Vá hệ điều hành     +     Cách ly máy ảo",34,AQUA,"bold")


def matrix(d,s,k):
    x0=570; cw=366
    for j,label in enumerate(["Ứng dụng","Môi trường chạy","Hệ điều hành","Hạ tầng vật lý"]):
        write(d,120,431+75*j,label,35,BLACK,"bold" if j==0 else "normal")
    for n,name in enumerate(["IaaS","PaaS","SaaS"]):
        x=x0+cw*n; active=n<=k
        write(d,x+155,357,name,45,BLUE if active else FADE,"bold","mm")
        for j in range(4):
            own=j < [3,1,0][n]; y=402+j*75
            rr(d,(x,y,x+320,y+59),(SKY if own else MINT) if active else LIGHT,r=8)
            if active:
                write(d,x+160,y+29,"Trường" if own else "Nhà cung cấp",32,BLUE if own else AQUA,"bold","mm")
    if k>=2:
        write(d,120,757,"Cả ba mô hình đều cần quản lý dữ liệu, tài khoản và quyền sử dụng phù hợp.",31,FADE)


def compute(d,s,k):
    if k==0:
        write(d,116,376,"Một phép xử lý ảnh",39,BLACK,"bold")
        for i in range(4):
            for j in range(4):
                x=170+55*j; y=440+55*i
                d.rectangle((x,y,x+49,y+49),fill=(BLUE,AQUA,"#D38836","#486880")[i])
        for i in range(4):
            yy=426+77*i
            arrow(d,(445,453+55*i),(798,yy+20),BLUE)
            rr(d,(823,yy-10,1430,yy+48),SKY,r=7)
            write(d,850,yy+17,f"Lõi {i+1}    ·    xử lý phần ảnh {i+1}",31,BLUE,"bold")
    else:
        write(d,122,364,"Các bài nộp độc lập",38,BLACK,"bold")
        for i in range(5):
            rr(d,(145+43*i,482,179+43*i,548),SKY,BLUE,r=5)
        for i in range(2):
            yy=409+179*i; col=BLUE if i==0 or k==1 else "#A65324"
            arrow(d,(420,515),(773,yy+39),col)
            server(d,805,yy,col)
            write(d,987,yy+34,"Máy A" if i==0 else "Máy B",42,col,"bold")
            write(d,1255,yy+34,("Đang xử lý" if i==0 or k==1 else "Mất kết nối"),35,col)
        if k==2:
            write(d,124,737,"Cần ghi nhận trạng thái để giao lại bài đang làm dở.",33,AQUA,"bold")


def stack(d,s,k):
    variants=[("Loại 1",126),("Loại 2",958)]
    for n,(title,x) in enumerate(variants):
        if n and k<2: continue
        write(d,x,356,title,38,BLUE,"bold")
        for j in range(2):
            xx=x+j*340; yy=406
            rr(d,(xx,yy,xx+323,yy+115),SKY,BLUE,r=10)
            write(d,xx+161,yy+32,("Máy ảo A","Máy ảo B")[j],33,BLUE,"bold","mm")
            if k>=1:write(d,xx+161,yy+79,"Ứng dụng + HĐH khách",23,BLACK,"normal","mm")
        yy=545
        rr(d,(x,yy,x+663,yy+57),MINT,AQUA,r=9)
        write(d,x+331,yy+28,"Hypervisor",32,AQUA,"bold","mm")
        if n:
            rr(d,(x,614,x+663,665),LIGHT,LINE,r=8)
            write(d,x+331,638,"Hệ điều hành chủ",29,BLACK,"normal","mm")
        yy=681 if n else 615
        rr(d,(x,yy,x+663,yy+56),AMBER if k==3 else NAVY,r=9)
        write(d,x+331,yy+27,"Máy chủ vật lý",32,BLACK if k==3 else WHITE,"bold","mm")
    if k==3:
        write(d,127,777,"Điểm lỗi chung: máy vật lý mất điện → các máy ảo trên nó cùng ngừng.",30,BLACK,"bold")


def traffic(d,s,k):
    second=s.chapter==2
    if not second and k==0:
        write(d,143,380,"Bài nộp đang chờ",42,BLACK,"bold")
        for j in range(10):
            xx=148+65*j
            rr(d,(xx,468,xx+52,546),SKY,BLUE,r=7)
            d.line((xx+9,489,xx+40,489),fill=BLUE,width=3)
        arrow(d,(831,509),(1059,509))
        server(d,1097,470,AQUA)
        write(d,1071,617,"Xử lý ảnh",34,AQUA,"bold")
        arrow(d,(1241,509),(1413,509),AQUA)
        rr(d,(1443,459,1749,559),MINT,AQUA,r=12)
        write(d,1596,509,"Kho ảnh",39,AQUA,"bold","mm")
        write(d,143,729,"Hiện tượng: cổng phản hồi chậm, ổ đĩa vẫn còn trống.",34,FADE)
        return
    left=150
    write(d,left,368,"Lưu lượng giả định",37,BLACK,"bold")
    for n,(label,val,col) in enumerate([("Bài đến",20,BLUE),("Công suất",20 if second and k>=1 else 10,AQUA)]):
        y=445+n*124
        write(d,left,y,label,33,BLACK)
        end=left+310+val*26
        rr(d,(left+310,y-23,end,y+24),col,r=6)
        write(d,end+19,y,f"{val} bài/phút",30,col,"bold")
    d.line((1203,362,1203,732),fill=LINE,width=3)
    write(d,1270,386,"Hàng chờ",37,BLACK,"bold")
    val="0" if second and k>=1 else "+10"
    write(d,1270,517,val,115,AQUA if val=="0" else BLUE,"bold")
    write(d,1274,619,"bài tăng thêm / phút",33,BLACK)
    if k>=2:
        write(d,150,745,"Đo thời gian chờ xử lý và thời gian chờ ghi riêng." if second else "Dung lượng còn trống ≠ năng lực xử lý còn dư.",35,BLUE,"bold")


def quiz(d,s,k,count):
    rr(d,(106,351,1814,765),NAVY,r=24)
    for n,(label,_) in enumerate(s.rows):
        y=427+n*111; yes=k>=1 and n==s.correct
        fill=AMBER if yes else "#27434C"
        rr(d,(160,y-31,225,y+32),fill,r=12)
        write(d,192,y,"ABC"[n],35,BLACK if yes else WHITE,"bold","mm")
        write(d,269,y,label,40,AMBER if yes else WHITE,"bold" if yes else "normal")
        if n<2:d.line((269,y+59,1575,y+59),fill="#3E555D",width=2)
    if count is not None:
        d.ellipse((1653,391,1755,493),outline=AMBER,width=5)
        write(d,1704,442,str(count),48,AMBER,"mono","mm")
    if k>=1:write(d,1615,698,"ĐÁP ÁN",28,AMBER,"bold")


def summary(d,s,k):
    for n,(num,txt) in enumerate(s.rows):
        y=375+n*94
        write(d,125,y,num,43,BLUE,"mono")
        d.line((225,y,300,y),fill=AQUA,width=4)
        write(d,351,y,txt,43,BLACK,"bold")
    if k==2:
        write(d,126,773,"Bài tự kiểm: vẽ lại đường đi của một bài nộp.",32,AQUA,"bold")


@lru_cache(maxsize=12)
def board(idx,k,count=None):
    s=scenes[idx]; im=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,10),fill=BLUE)
    write(d,106,74,"D23   /   ĐIỆN TOÁN ĐÁM MÂY",30,BLACK,"bold")
    write(d,1813,74,("CHƯƠNG %02d   /   "%s.chapter if 1<=s.chapter<=4 else "")+CHAPTER[s.chapter],28,BLUE,"bold","rm")
    d.line((107,120,1813,120),fill=LINE,width=2)
    write(d,105,207,s.title,64,BLACK,"bold")
    write(d,110,291,s.note,34,FADE)
    if s.kind=="quiz":quiz(d,s,k,count)
    else:
        {"flow":flow,"choices":choices,"matrix":matrix,"compute":compute,"stack":stack,
         "traffic":traffic,"summary":summary}[s.kind](d,s,k)
    d.line((107,828,1813,828),fill=LINE,width=2)
    write(d,107,1030,s.source,23,FADE)
    write(d,1813,1030,f"{idx+1:02d} / {len(scenes):02d}",23,FADE,"mono","rm")
    return im


def caption(im,subtitle):
    if not subtitle: return im
    im=im.copy(); d=ImageDraw.Draw(im)
    size=38; spans=wrap(d,subtitle,1640,size)
    while len(spans)>2 and size>28:
        size-=1; spans=wrap(d,subtitle,1640,size)
    top=906-(len(spans)-1)*25
    for n,span in enumerate(spans):
        write(d,960,top+n*52,span,size,BLACK,"normal","mm")
    return im
