"""Sơ đồ xếp lớp máy ảo và phép đối chiếu trên byte của phiếu K42."""
from hashlib import sha256

import bang_giang as g
from bang_cap_may import text, strip
from bang_hop_dong import pill


def stacks(d,k):
    for i,(x,heading,layers) in enumerate((
        (130,"Máy A   ·   Loại 1",["Phần cứng","Bộ giám sát","Hệ điều hành khách"]),
        (985,"Máy B   ·   Loại 2",["Phần cứng","Hệ điều hành chủ","Bộ giám sát","Hệ điều hành khách"])
    )):
        if i>k:continue
        text(d,x,356,heading,42,g.BLACK,True)
        for tier,label in enumerate(layers):
            color={"Phần cứng":g.NAVY,"Bộ giám sát":g.BLUE,"Hệ điều hành chủ":"#92491B","Hệ điều hành khách":g.AQUA}[label]
            under_monitor=k==2 and tier==layers.index("Bộ giám sát")-1
            pill(d,x,646-tier*75,755,62,label+"   ←  ngay dưới bộ giám sát" if under_monitor else label,color,size=29 if under_monitor else 32)
    strip(d,["A  ·  Bộ giám sát chạy ngay trên phần cứng → loại 1.",
             "B  ·  Bộ giám sát dựa vào hệ điều hành chủ → loại 2.",
             "Đọc từ dưới lên. Hệ khách nằm phía trên bộ giám sát ở cả hai máy."][k])


def guest_view(d,k):
    groups=[("Toàn phần","Nhân khách giữ nguyên","Giao diện phần cứng ảo"),
            ("Cận ảo hóa theo slide","Nhân khách đã điều chỉnh","Giao diện phối hợp · hypercall")]
    for i,(title,guest,interface) in enumerate(groups):
        if i>k:continue
        x=130+850*i
        text(d,x,353,title,40,g.BLACK,True)
        pill(d,x,408,765,75,guest,g.AQUA,size=36)
        g.arrow(d,(x+383,490),(x+383,527),g.BLUE,width=5)
        text(d,x+383,554,interface,35,g.BLUE,True,"mm")
        g.arrow(d,(x+383,581),(x+383,616),g.BLUE,width=5)
        pill(d,x,623,765,70,"Bộ giám sát",g.NAVY,size=33)
    strip(d,["Dấu hiệu cần tìm: khách chạy được với giao diện phần cứng ảo.",
             "Hypercall  ·  lời gọi từ hệ khách đến bộ giám sát.",
             "Yêu cầu giữ nguyên nhân khách cũ → chọn phương án toàn phần ở bên trái."][k])


def evidence(d,k):
    rows=[("Vị trí","Chạy trên hệ điều hành chủ","Loại 2"),
          ("Giao diện","Phần cứng ảo cho khách nguyên bản","Toàn phần"),
          ("Thực thi","Đang dùng phần mở rộng CPU","Hỗ trợ phần cứng")]
    for j,h in enumerate(["Câu hỏi","Dòng trên phiếu","Kết luận"]):
        text(d,[142,526,1325][j],355,h,32,g.FADE,True)
    for i,row in enumerate(rows[:k+1]):
        y=394+i*102
        g.rr(d,(117,y,1803,y+82),g.MINT if i==k else g.WHITE,g.LINE,r=10)
        for j,word in enumerate(row):
            text(d,[142,526,1325][j],y+41,word,34,g.AQUA if j==2 else g.BLACK,j!=1)
    strip(d,["Một lớp chủ bên dưới đã đủ để xếp loại 2 trong sơ đồ này.",
             "Phiếu cho cả giao diện phần cứng ảo và tình trạng nhân khách.",
             "Ba kết luận có thể đồng thời đúng trên cùng một máy."][k])


SAMPLES=(b"K42|08",b"K42|09",b"K42|08\n")


def short_digest(sample):
    digest=sha256(sample).hexdigest()
    return digest[:10]+"…"+digest[-8:]


def source(d,k):
    text(d,133,355,"Giảng viên duyệt phiếu",41,g.BLACK,True)
    for j,letter in enumerate("K42|08"):
        x=133+104*j
        pill(d,x,422,86,87,letter,g.NAVY,size=49)
        text(d,x+43,546,f"{ord(letter):02X}",30,g.BLUE,True,"mm")
    text(d,137,622,"6 byte UTF-8 · hàng dưới ghi giá trị hex",30,g.FADE)
    if k>=1:
        g.arrow(d,(799,471),(919,471),g.BLUE,width=6)
        text(d,961,424,"Mốc SHA-256 được lưu riêng",38,g.BLACK,True)
        text(d,962,498,short_digest(SAMPLES[0]),40,g.AQUA,True)
        text(d,963,558,"Hiển thị rút gọn · so đủ 64 ký tự hex",29,g.FADE)
    strip(d,["Bản đã duyệt: đúng 6 byte, kết thúc ngay sau số 8.",
             "Gắn mốc với đúng bản đã được duyệt và bảo vệ quyền thay đổi mốc.",
             "Giữ bí mật cần mã hóa và quản lý khóa. Mốc băm dùng để đối chiếu."][k])


def comparisons(d,k):
    columns=[143,604,847,1494]
    for x,label in zip(columns,["Dữ liệu UTF-8","Số byte","SHA-256 rút gọn","So với mốc"]):
        text(d,x,350,label,32,g.FADE,True)
    for i,record in enumerate(SAMPLES[:k+1]):
        y=390+i*99
        g.rr(d,(117,y,1803,y+80),g.MINT if i==k else g.WHITE,g.LINE,r=9)
        for x,label in zip(columns,["K42|08 + LF" if i==2 else record.decode(),str(len(record)),short_digest(record),"Khớp" if i==0 else "Khác"]):
            text(d,x,y+41,label,35,g.BLUE if x==847 else g.BLACK,True)
    strip(d,["Đối chiếu đủ 64 ký tự hex với mốc của K42|08.",
             "Đổi 8 thành 9: độ dài giữ nguyên, mã băm thay đổi.",
             "LF là một byte xuống dòng (0A hex). Dấu cộng trên hình chỉ phép nối."][k])


def trust(d,k):
    if k==2:
        text(d,136,358,"Câu cần trả lời",38,g.BLACK,True)
        text(d,895,358,"Bằng chứng phải đối chiếu",38,g.BLACK,True)
        pairs=[("Bản lấy về còn đúng phiên bản?","Mốc được bảo vệ của đúng bản đã duyệt"),
               ("Ai có quyền đọc hoặc sửa?","Chính sách quyền cho danh tính đó"),
               ("Điểm chấm có đúng bài làm?","Bài làm, thang điểm và hồ sơ chấm")]
        for i,(question,proof) in enumerate(pairs):
            y=409+100*i
            g.rr(d,(118,y,1802,y+80),g.MINT if i==2 else g.WHITE,g.LINE,r=10)
            text(d,143,y+40,question,34,g.BLACK,True)
            text(d,897,y+40,proof,34,g.AQUA,True)
        strip(d,"Thử lại cả ba bản ghi và hai mốc ở bàn thực hành K42 ngay dưới video.")
        return
    cases=[("Mốc tạo lại từ K42|09",SAMPLES[1],"Khớp","Chưa có căn cứ phê duyệt"),
           ("Mốc K42|08 đã lưu riêng",SAMPLES[0],"Khác","Cần đối chiếu hồ sơ sửa điểm")]
    text(d,130,354,"Bản đang kiểm",32,g.FADE,True)
    pill(d,411,321,252,68,"K42|09",g.NAVY,size=34)
    text(d,708,354,short_digest(SAMPLES[1])+"   (rút gọn)",34,g.BLUE,True)
    for i,(origin,record,result,meaning) in enumerate(cases[:k+1]):
        y=420+i*139
        g.rr(d,(118,y,1802,y+121),g.WHITE,g.LINE,r=10)
        text(d,150,y+36,origin,33,g.BLACK,True)
        text(d,151,y+86,short_digest(record),30,g.FADE)
        pill(d,884,y+25,214,70,result,g.AQUA if i==0 else "#92491B")
        text(d,1142,y+60,meaning,32,g.BLACK,True)
    strip(d,["Một mốc tạo lại từ chính tệp chưa xác nhận ai đã duyệt tệp.",
             "Quyền thay mốc độc lập giúp bảo vệ căn cứ so sánh."][k])


DIAGRAMS={"two-stacks":stacks,"guest-view":guest_view,"vm-evidence":evidence,
          "trusted-source":source,"hash-cases":comparisons,"trust-check":trust}
