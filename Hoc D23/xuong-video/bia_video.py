"""Tạo bìa từ sơ đồ trong bản MP4 cuối; giữ cỡ chữ đọc được trên trình phát."""
import argparse
import json
import os
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[2]
ART={
    "ba-cau-hoi-ao-hoa":("Đọc cấu hình máy ảo","Vị trí bộ giám sát, giao diện khách và hỗ trợ CPU",0,2),
    "doi-chieu-phieu-k42":("Đổi một byte trên phiếu K42","So bản điểm với mốc được phê duyệt",1,2),
    "hai-truc-hop-dong":("Trường mua dịch vụ nào?","Đọc ranh giới vận hành và phạm vi hạ tầng",1,2),
    "chuyen-kho-72gb":("Chuyển kho ảnh 72 GB","Tính riêng thời gian sao chép và cửa sổ ngừng ghi",2,2),
    "cach-ly-hai-lop":("Ai được phục hồi bản chụp?","Cách ly hai lớp dùng chung máy chủ",1,2),
    "van-dap-bay-gio":("Kịp công bố trước bảy giờ","Luyện nói 60 giây và tự chấm 4 ý",2,1),
    "cap-may-q17":("Hạn mức đủ, máy đặt ở đâu?","Đặt cùng lúc vCPU và RAM trên từng host",2,1),
    "hang-doi-cham-bai":("Chín bài đang ở đâu?","Theo từng mã qua ba trạng thái của lô",2,2),
    "nhan-dien-cloud":("Nhận diện đám mây","Năm đặc trưng qua một ca cấp máy",1,2),
    "lien-dieu-hanh":("Hai trường, một hạn nộp","Đổi múi giờ qua ranh giới ngày",1,1),
    "tang-toc":("Chọn bốn hay tám lõi?","Đo thời gian của cùng một lô phiếu",3,2),
    "moc-khoi-phuc":("Đọc đúng mốc khôi phục","Đánh giá RPO và RTO độc lập",1,2),
    "bao-tri-may-ao":("Rút một máy để cập nhật","Công suất còn lại và phép thử mở phiếu điểm",1,1),
}


def make(key):
    title,subtitle,scene,step=ART[key]
    work=Path(os.environ["LOCALAPPDATA"])/"codex-course-audio"/("chuyen-de-"+key)
    cues=json.loads((work/"moc.json").read_text(encoding="utf8"))
    cue=next(c for c in cues if c["scene"]==scene and c["step"]==step and c.get("subtitle"))
    cap=cv2.VideoCapture(str(ROOT/"Video D23"/("Chuyen-de-"+key+".mp4")))
    cap.set(cv2.CAP_PROP_POS_MSEC,(cue["start"]/25+1.2)*1000)
    ok,frame=cap.read();cap.release()
    if not ok:raise ValueError(key)
    diagram=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).crop((100,303,1818,725))
    diagram.thumbnail((1170,341))
    cover=Image.new("RGB",(1280,720),"#F5F4EC");d=ImageDraw.Draw(cover)
    d.rectangle((0,0,1280,307),fill="#16363D")
    def font(file,size):return ImageFont.truetype(str(Path("C:/Windows/Fonts")/file),size)
    d.text((56,42),"ĐIỆN TOÁN ĐÁM MÂY  /  D23",font=font("segoeuib.ttf",25),fill="#A5D9C7")
    d.text((53,98),title,font=font("segoeuib.ttf",65),fill="white")
    d.text((57,219),subtitle,font=font("segoeui.ttf",32),fill="#D8E9DF")
    cover.paste(diagram,((1280-diagram.width)//2,328+(336-diagram.height)//2))
    cover.save(ROOT/"Hoc D23"/"anh-video"/(key+".jpg"),quality=89,optimize=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("film",choices=ART)
    make(p.parse_args().film)
