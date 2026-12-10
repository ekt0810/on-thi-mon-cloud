"""Dựng bảng giảng theo từng bước suy luận, lời đọc và mốc chương của mỗi phim."""
import argparse
import os
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw
from chuyen_de import FILMS

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Video D23" / "nguon"))
import bang_giang as g
import dung
import thu_am
from hai_bai_phan_tich import ANALYSIS_FILMS
from hai_bai_van_hanh import OPERATIONS_FILMS
import bang_phan_tich
from bang_cap_may import DIAGRAMS as PLATFORM_DIAGRAMS
from bang_van_dap import DIAGRAMS as PRACTICUM_DIAGRAMS, speaking
from bang_hop_dong import DIAGRAMS as CASEBOOK_DIAGRAMS
from bang_phieu_kiem import DIAGRAMS as EVIDENCE_DIAGRAMS

COLORS = {"A": g.BLUE, "B": g.AQUA, "C": "#814D83", "D": "#965121"}
PRON = {"hypercall":"hai pơ con", "K42":"ca bốn hai", "byte":"bai", "Enter":"en tơ", "AMI":"ây em ai", "EC2":"i xi hai", "vCPU":"vi xi pi diu",
        "CPU":"xi pi diu", "RAM":"ram", "bucket":"bắc kịt", "host":"hốt","Amdahl":"Am đan","chữ Z":"chữ dét",
        "RPO":"a pê ô","RTO":"a tê ô","Q mười bảy":"quy mười bảy"}


def note(d, text):
    g.rr(d,(105,714,1810,800),g.NAVY,r=13)
    g.write(d,136,757,text,35,g.WHITE,"bold")


def block(d, x, y, width, label, fill, ink=g.WHITE, height=58):
    g.rr(d,(x,y,x+width,y+height),fill,r=8)
    g.write(d,x+width/2,y+height/2,label,30,ink,"bold","mm")


def slots(d, y, name, groups):
    g.write(d,112,y+39,name,37,g.BLACK,"bold")
    for i,a in enumerate(groups):
        x=488+i*159
        block(d,x,y,145,a or "·",COLORS.get(a,g.LIGHT),g.WHITE if a else g.FADE,80)


def capacity(d,k):
    g.write(d,112,353,"H1   /   Tài nguyên dành cho các máy ảo",31,g.FADE)
    slots(d,419,"4 lõi CPU","AABC" if k else [""]*4)
    slots(d,546,"8 GiB RAM","AAABBBCC" if k else [""]*8)
    note(d,["Bạn sẽ đặt ba nhóm vào những ô nào?","A cần 2 vCPU + 3 GiB     ·     B cần 1 + 3     ·     C cần 1 + 2",
            "CPU  2 + 1 + 1 = 4 vCPU             RAM  3 + 3 + 2 = 8 GiB"][k])


def schedule(d,k):
    g.write(d,112,351,"Mỗi ô là một lõi đang thực thi trong lát thời gian đang xét.",34,g.FADE)
    slots(d,410,"Lát 1","AABC")
    if k>=1:
        slots(d,543,"Lát 2","ADBC")
        g.write(d,1222,582,"Một vCPU của A chờ đến lượt.",32,g.BLACK)
    note(d,["Có năm vCPU sẵn sàng chạy. D đợi ở lát đầu.",
            "D được chạy khi một vCPU của A nhường lượt.",
            "RAM cần 9 GiB  >  8 GiB dành sẵn. Chia thời gian CPU chưa đủ."][k])


def memory(d,k):
    for j,(vm,frame) in enumerate([("A",12),("B",31)]):
        y=383+156*j; color=COLORS[vm]
        block(d,128,y,450,"VM "+vm+"   /   trang số 2",color,height=86)
        if k:
            g.arrow(d,(602,y+43),(827,y+43),color)
            block(d,855,y,440,"Ánh xạ riêng của "+vm,g.MINT,g.BLACK,86)
            g.arrow(d,(1320,y+43),(1440,y+43),color)
            block(d,1464,y,309,"Khung "+str(frame),color,height=86)
    note(d,["Hai hệ khách cùng dùng số trang 2. Đích vật lý sẽ ở đâu?",
            "Ví dụ minh họa   ·   A → khung 12      B → khung 31",
            "Số trang được hiểu trong ngữ cảnh của từng máy ảo."][k])


def types(d,k):
    for j,stack in enumerate([["VM + hệ điều hành khách","Hypervisor","Phần cứng"],
                              ["VM + hệ điều hành khách","Hypervisor","Hệ điều hành chủ","Phần cứng"]]):
        x=130+j*863
        g.write(d,x,354,"LOẠI "+str(j+1),32,g.AQUA,"bold")
        if j>k:continue
        for i,label in enumerate(reversed(stack)):
            col={"Phần cứng":g.NAVY,"Hypervisor":g.BLUE,"Hệ điều hành chủ":"#814D83"}.get(label,g.AQUA)
            block(d,x,615-i*70,763,label,col,height=61)
    note(d,["Loại 1   ·   Ngay dưới hypervisor là phần cứng.",
            "Loại 2   ·   Ngay dưới hypervisor là hệ điều hành chủ.",
            "Toàn phần / cận ảo hóa xét giao diện giữa hệ khách và lớp ảo hóa."][k])


def failure(d,k):
    for j in range(2):
        x=129+j*918
        g.rr(d,(x,372,x+730,663),g.WHITE,g.LINE,r=16)
        g.write(d,x+34,423,["H1  /  Máy chủ đang xét","H2  /  Máy phục hồi"][j],39,g.BLACK,"bold")
        g.write(d,x+34,489,["Ứng dụng B dừng" if not k else "Máy chủ mất điện",
                           "Có trạng thái phục hồi" if k==2 else "Chưa chạy tải này"][j],32,g.FADE)
        if j==0 or k==2:
            for n,vm in enumerate("ABC"):
                up=(j==0 and not k and vm!="B") or j==1
                block(d,x+35+n*227,540,200,vm+("  chạy" if up else "  dừng"),COLORS[vm] if up else g.LIGHT,g.WHITE if up else g.FADE,72)
    note(d,["Cách ly giúp A và C tiếp tục khi riêng ứng dụng của B lỗi.",
            "Một nguồn điện chung tạo ra một điểm lỗi chung.",
            "H1 đã tắt: khôi phục trên H2 cần dữ liệu và cấu hình đã chuẩn bị."][k])


def route(d,s,k):
    ami=s.labels[0][0]=="AMI"
    for i,(name,desc) in enumerate(s.labels):
        x=112+i*584; active=i<=k
        g.rr(d,(x,393,x+478,657),g.WHITE if active else g.LIGHT,g.AQUA if active else g.LINE)
        g.write(d,x+25,436,["01","02","03"][i],29,g.AQUA if active else g.FADE,"mono")
        g.write(d,x+25,506,name,42,g.BLACK,"bold")
        g.lines(d,x+25,580,desc,426,31,g.FADE)
        if i and not (ami and i==2):
            g.arrow(d,(x-91,520),(x-15,520),g.AQUA if active else g.LINE)
    note(d,(["Tách bản mẫu, máy chạy và dữ liệu phát sinh.","Một AMI có thể dùng để khởi chạy nhiều máy EC2.",
             "Bản mẫu thứ Hai không chứa ảnh mới nộp hôm thứ Tư."] if ami else
            ["Lan nộp bài N17. Ứng dụng kiểm tra quyền của Lan.",
             "Chỉ xác nhận hoàn tất khi cả ảnh và hồ sơ đã được ghi.",
             "Mở N17  →  tra hồ sơ  →  kiểm tra quyền  →  lấy đối tượng."])[k])


def storage(d,k):
    names=["Khối  /  EBS","Đối tượng  /  S3","Hệ thống tệp chung"]
    for i,(name,desc) in enumerate(zip(names,["Thiết bị đĩa gắn cho máy","Bucket chứa đối tượng có khóa","Mở tệp từ đường dẫn chung"])):
        x=111+i*575;active=i<=k
        g.rr(d,(x,368,x+543,671),g.WHITE if active else g.LIGHT,g.LINE)
        g.write(d,x+24,416,name,37,g.BLACK,"bold")
        if not active:continue
        if i==0:
            for n in range(8):
                block(d,x+29+n*58,475,50,str(n),g.BLUE if n in (2,3) else g.LIGHT,g.WHITE if n in (2,3) else g.FADE,52)
        elif i==1:
            block(d,x+23,476,490,"d23/N17/anh.jpg",g.AQUA)
        else:
            block(d,x+23,476,490,"/lop/d23/bai-nop",g.BLUE)
        g.lines(d,x+24,586,desc,495,30,g.FADE)
    note(d,["Ứng dụng đọc/ghi vùng nhỏ trên đĩa → giao diện khối.",
            "Ứng dụng lấy nguyên ảnh theo khóa → giao diện đối tượng.",
            "Chọn theo thao tác ứng dụng cần và quy tắc chia sẻ dữ liệu."][k])


def replace(d,k):
    block(d,135,407,440,"EC2 cũ",g.LIGHT,g.FADE,99)
    block(d,135,551,440,"EC2 mới từ AMI",g.BLUE,height=99)
    if k:
        for i,txt in enumerate(["Hồ sơ N17 → khóa","Đối tượng ảnh"]):
            end=(1140,443+i*150)
            g.arrow(d,(600,599),end,g.AQUA)
            block(d,1164,end[1]-42,585,txt,g.AQUA,height=84)
    else:
        g.write(d,713,522,"Dữ liệu nào còn sau khi thay máy?",44,g.BLACK,"bold")
    note(d,["Bản AMI dựng lại môi trường ban đầu.",
            "Máy mới cần đúng cấu hình, quyền truy cập và đường mạng.",
            "Kiểm tra vòng đời ổ EBS. Sau khi thay máy, thử cả đọc và ghi."][k])


def versions(d,k):
    g.write(d,118,359,"Cùng một khóa   ·   d23/N17/anh.jpg",37,g.BLACK,"bold")
    names=["v1   /   Bản nộp đầu","v2   /   Bản sửa","Lớp lưu trữ lạnh"]
    for i,name in enumerate(names):
        x=124+573*i
        if i==2 and k<2:continue
        block(d,x,470,493,name,[g.BLUE,g.AQUA,"#814D83"][i],height=100)
        if i:g.arrow(d,(x-65,521),(x-14,521),g.FADE)
    note(d,["Đã bật versioning: ghi cùng khóa có thể giữ cả v1 và v2.",
            "Giới hạn quyền xóa. Thử phục hồi đúng phiên bản đã chấm.",
            "Khi ít truy cập, cân nhắc thời gian chờ và chi phí lấy lại ảnh."][k])


def quiz(d,s,k,count):
    if s.question:
        bang_phan_tich.exercise(d,s,k,count)
        return
    g.rr(d,(105,336,1810,792),g.NAVY)
    for i,word in enumerate(s.labels):
        y=419+i*132
        col=g.AMBER if k and s.answer==i else g.WHITE
        g.write(d,153,y,"ABC"[i],46,col,"bold")
        g.lines(d,245,y,word,1300,40,col,gap=45)
    if count is not None:
        d.ellipse((1630,365,1740,475),outline=g.AMBER,width=4)
        g.write(d,1685,421,str(count),49,g.AMBER,"mono","mm")


def loads(d,k):
    origin=655; scale=1.40; x0,x1=325,1745
    g.write(d,112,342,"Yêu cầu mỗi phút",30,g.FADE,"bold")
    for v in (0,60,120,180):
        y=origin-v*scale
        d.line((x0,y,x1,y),fill=g.AQUA if v==60 else g.LINE,width=4 if v==60 else 2)
        g.write(d,x0-24,y,str(v),27,g.FADE,"mono","rm")
    for i,v in enumerate((40,160,40)):
        x=509+464*i
        if k:
            g.rr(d,(x,origin-scale*v,x+158,origin),g.BLUE if i==1 else g.AQUA,r=6)
            g.write(d,x+79,origin-scale*v-22,str(v),35,g.BLACK,"bold","mm")
        label=f"Giờ {i+1}"
        if k==2:label+="  ·  "+("3" if i==1 else "1")+" máy"
        g.write(d,x+79,681,label,29,g.BLACK,"bold","mm")
    note(d,["Mỗi máy xử lý tối đa 60 yêu cầu/phút trong ví dụ.",
            "Đỉnh tải 160 − 60 = 100 yêu cầu/phút vượt công suất một máy.",
            "Số máy tối thiểu = làm tròn lên (tải / công suất mỗi máy)."][k])


def account(d,k):
    for row,title in enumerate(["Giữ công suất đỉnh","Thuê theo tải"]):
        if row and not k:continue
        y=399+166*row
        g.write(d,115,y+62,title,34,g.BLACK,"bold")
        for j in range(3):
            x=564+327*j
            if not row:g.write(d,x+106,y-24,"Giờ "+str(j+1),27,g.FADE,"normal","mm")
            used=3 if not row or j==1 else 1
            for n in range(3):
                block(d,x+n*78,y+26,70,"1" if n<used else "·",g.AQUA if n<used else g.LIGHT,
                      g.WHITE if n<used else g.FADE,71)
        g.write(d,1510,y+65,["= 9","= 5"][row],54,g.BLUE,"bold")
    note(d,["Mỗi ô màu bằng một máy được thuê trong một giờ.",
            "Tiết kiệm phần tính toán  (9 − 5) / 9 ≈ 44,4%.",
            "Kết quả giả định đơn giá cố định, bỏ qua phí khác và độ trễ khởi động."][k])


def steps(d,s,k):
    for i,(label,desc) in enumerate(s.labels):
        y=344+152*i
        g.rr(d,(110,y,1807,y+129),g.MINT if i==k else g.WHITE if i<k else g.LIGHT,r=12)
        g.write(d,147,y+65,str(i+1).zfill(2),35,g.AQUA if i<=k else g.FADE,"mono")
        if i<=k:
            g.write(d,251,y+64,label,39,g.BLACK,"bold")
            g.lines(d,726,y+56,desc,1017,33,g.FADE,gap=42)


def permissions(d,k):
    actions=["Đọc điểm","Đề xuất sửa","Duyệt điểm"]
    roles=["Sinh viên","Giảng viên","Tài khoản sao lưu"]
    rights=[["Điểm của mình","Không","Không"],["Lớp phụ trách","Lớp phụ trách","Không"],["Theo phạm vi sao lưu","Không","Không"]]
    for j,action in enumerate(actions):
        g.write(d,746+j*395,359,action,33,g.BLACK,"bold","mm")
    for i,role in enumerate(roles):
        y=417+i*94
        g.write(d,120,y+34,role,34,g.BLACK,"bold")
        for j,val in enumerate(rights[i]):
            block(d,555+395*j,y,380,val if i<=k else "·",
                  g.MINT if i<=k and val!="Không" else g.LIGHT,g.BLACK if i<=k else g.FADE,72)
    note(d,["Chính sách giả định của trường   ·   xét cả người, hành động và bản ghi.",
            "Giảng viên phụ trách đề xuất thay đổi. Người có thẩm quyền duyệt riêng.",
            "Tài khoản kỹ thuật nhận đủ quyền để sao lưu theo chính sách."][k])


def racks(d,k):
    for i in range(2):
        x=132+i*854
        g.rr(d,(x,365,x+785,663),g.WHITE,g.LINE,r=14)
        stopped=i==0 and k>0
        g.write(d,x+29,410,["TỦ A","TỦ B"][i],39,g.BLACK,"bold")
        g.write(d,x+735,410,"Nguồn dừng" if stopped else "Có nguồn",32,
                COLORS["D"] if stopped else g.AQUA,"bold","rm")
        hosts=([1,2] if k<2 else [1]) if i==0 else ([2] if k==2 else [])
        for n,h in enumerate(hosts):
            pos=x+32+n*374
            g.server(d,pos,479,g.FADE if stopped else g.BLUE)
            g.write(d,pos+140,511,"H"+str(h),38,g.BLACK,"bold")
        if not hosts:g.write(d,x+34,517,"Chưa đặt bản sao",33,g.FADE)
    note(d,["Hai máy riêng có thể dùng chung một nguồn cấp điện.",
            "Cùng tủ A: một sự cố nguồn làm dừng cả hai bản sao.",
            "Khác tủ: H2 còn chạy. Kiểm tra tiếp kho dữ liệu và tuyến mạng."][k])


def trace(d,k):
    start=222;width=161
    parts=[("Chờ",2,g.FADE),("Truyền",4 if k<2 else 2,g.BLUE),("Ghi, xác nhận",3,g.AQUA)]
    g.write(d,120,357,"Thời gian kể từ lúc bấm nộp (giây)",36,g.BLACK,"bold")
    t=0
    for i,(name,seconds,color) in enumerate(parts):
        if i and not k:break
        x=start+width*t
        block(d,x,449,width*seconds-5,name,color,height=103)
        g.write(d,x,589,str(t)+" s",32,g.FADE,"mono","mm")
        t+=seconds
    g.write(d,start+width*t,589,str(t)+" s",32,g.FADE,"mono","mm")
    note(d,["Bấm nộp ở 0 s  →  bắt đầu truyền ở 2 s.",
            "Đầu cuối: 2 s chờ + 4 s truyền + 3 s ghi và xác nhận = 9 s.",
            "Tăng gấp đôi tốc độ truyền: 2 + 2 + 3 = 7 s."][k])


def edits(d,k,guard=False):
    rows = ([("Mai ghi nếu v7","v8","Mai","—"),("Nam ghi nếu v7","Từ chối","Mai","—"),
             ("Nam đọc v8, ghi nếu v8","v9","Mai","Nam")] if guard else
            [("Cả hai đọc bản gốc","v7","—","—"),("Mai lưu cả tệp","v8","Mai","—"),("Nam lưu từ bản cũ","v9","—","Nam")])
    left=[130,898,1195,1491]; widths=[730,267,265,265]
    for x,name in zip(left,["Sự kiện","Trạng thái","Phòng A","Phòng B"]):
        g.write(d,x,362,name,33,g.FADE,"bold")
    for i,row in enumerate(rows[:k+1]):
        for j,(x,w,value) in enumerate(zip(left,widths,row)):
            fill=g.BLUE if j==0 else COLORS["D"] if value=="Từ chối" else g.MINT
            block(d,x,420+i*88,w,value,fill,g.WHITE if j==0 or value=="Từ chối" else g.BLACK,69)
    msg=(["Mai cập nhật v7 → v8 bằng một thao tác có điều kiện.",
           "Phiên bản kỳ vọng 7 ≠ bản hiện tại 8. Dữ liệu của Mai được giữ.",
           "Hợp nhất trên v8, ghi có điều kiện → v9 chứa cả hai tên."] if guard else
         ["Hai bản sao mà Mai và Nam mở đều xuất phát từ v7.",
          "Kho đã có v8; Nam còn đang giữ bản cũ.",
          "Dòng cuối mất tên Mai vì chương trình thay toàn bộ nội dung tệp."])
    note(d,msg[k])


def maths(d,s,k):
    for i,(name,equation) in enumerate(s.labels):
        y=347+i*149
        g.rr(d,(110,y,1806,y+122),g.NAVY if i==k else g.WHITE if i<k else g.LIGHT,r=14)
        if i>k:continue
        g.write(d,152,y+60,name,32,g.AMBER if i==k else g.FADE,"bold")
        fontsize=41
        while d.textlength(equation,font=g.font(fontsize,"bold"))>1100:fontsize-=1
        g.write(d,650,y+60,equation,fontsize,g.WHITE if i==k else g.BLACK,"bold")


def painter(film):
    _,chapter,scenes=FILMS[film]
    diagrams={"capacity":capacity,"schedule":schedule,"memory":memory,"types":types,
              "failure":failure,"storage":storage,"replace":replace,"versions":versions,
              "loads":loads,"account":account,"permissions":permissions,"racks":racks,
              "trace":trace,"edits":edits,"guard":lambda d,k:edits(d,k,guard=True),
              **PLATFORM_DIAGRAMS,**PRACTICUM_DIAGRAMS,**CASEBOOK_DIAGRAMS,**EVIDENCE_DIAGRAMS}
    @lru_cache(maxsize=28)
    def draw(ix,k,count=None):
        s=scenes[ix]; im=Image.new("RGB",(g.W,g.H),g.PAPER); d=ImageDraw.Draw(im)
        g.write(d,105,73,"D23   /   "+chapter,30,g.AQUA,"bold")
        g.write(d,1810,73,f"{ix+1:02}  /  {len(scenes):02}",28,g.BLUE,"mono","rm")
        d.line((105,121,1810,121),fill=g.LINE,width=2)
        size=60
        while d.textlength(s.title,font=g.font(size,"bold"))>1680:size-=2
        g.write(d,105,205,s.title,size,g.BLACK,"bold")
        d.line((105,285,1810,285),fill=g.LINE,width=2)
        if s.kind=="quiz":quiz(d,s,k,count)
        elif s.kind=="oral":speaking(d,count)
        elif s.kind=="route":route(d,s,k)
        elif s.kind=="steps":steps(d,s,k)
        elif s.kind=="maths":maths(d,s,k)
        else:diagrams[s.kind](d,k)
        d.line((105,830,1810,830),fill=g.LINE,width=2)
        g.write(d,105,1034,s.page,25,g.FADE)
        return im
    return draw


def create(film, voice):
    title,_,scenes=FILMS[film]
    work=Path(os.environ["LOCALAPPDATA"])/"codex-course-audio"/("chuyen-de-"+film)
    work.mkdir(parents=True,exist_ok=True)
    out=ROOT/"Video D23"; stem="Chuyen-de-"+film
    if voice:thu_am.main(scenes,work,out,stem,PRON)
    def metadata(cues):
        entries=[";FFMETADATA1","title="+title,"language=vie"]
        for ix,s in enumerate(scenes):
            spans=[c for c in cues if c["scene"]==ix]
            entries.extend(["[CHAPTER]","TIMEBASE=1/25",f"START={spans[0]['start']}",f"END={spans[-1]['end']}","title="+s.title])
        return "\n".join(entries)+"\n"
    if film in ANALYSIS_FILMS or film in OPERATIONS_FILMS:
        board=bang_phan_tich.make_board(FILMS[film][1],scenes,quiz)
        def motion(i,k):
            return scenes[i].kind in ("baseline","lanes") and (k==0 or (k==1 and scenes[i].kind=="lanes"))
        dung.main(work,out/(stem+".mp4"),board,metadata,False,step_motion=motion)
    else:
        dung.main(work,out/(stem+".mp4"),painter(film),metadata,False)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film",choices=FILMS)
    parser.add_argument("--reuse-audio",action="store_true",help="Dùng lại mốc và giọng đọc đã tạo.")
    args=parser.parse_args()
    create(args.film,not args.reuse_audio)
