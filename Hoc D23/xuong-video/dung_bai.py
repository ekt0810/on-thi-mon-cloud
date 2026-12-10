"""Dựng lại: chạy bằng môi trường Python đã cài Piper, Pillow và imageio-ffmpeg."""
import json
import os
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw
from bai_giai import chapters

BASE=Path(__file__).resolve().parent
PROJECT=BASE.parents[1]
sys.path.insert(0,str(PROJECT/"Video D23"/"nguon"))
import bang_giang as g
import dung
import thu_am


def numeric_plot(d,ch,k):
    """Vẽ hai thanh trên cùng một tỷ lệ, khi dữ kiện tương ứng đã xuất hiện."""
    values={1:((8,80),("Hệ B hiểu ban đầu","Điểm sau quy đổi"),"điểm / 100",100),
            2:((14,5),("1 lõi","4 lõi"),"phút",14),
            3:((4,6),("Truyền","Đầu cuối"),"giây",6),
            4:((20,10),("Khoảng sao lưu","RPO mục tiêu"),"phút",20)}
    (v1,v2),names,unit,high=values[ch]
    reveal_at={1:(1,2),2:(0,1),3:(1,2),4:(1,0)}[ch]
    for i,(v,n) in enumerate(zip([v1,v2],names)):
        y=452+i*160
        g.write(d,1170,y,n,30,g.BLACK,"bold")
        g.rr(d,(1170,y+36,1730,y+65),g.LIGHT,r=5)
        if k>=reveal_at[i]:
            g.rr(d,(1170,y+36,1170+560*v/high,y+65),g.AQUA if i==0 else g.BLUE,r=5)
            g.write(d,1170,y+100,f"{v} {unit}",29,g.FADE)


def create(ch):
    title,scenes=chapters[ch-1]
    work=Path(os.environ["LOCALAPPDATA"])/"codex-course-audio"/f"xuong-bai-{ch}"
    work.mkdir(parents=True,exist_ok=True)
    out=PROJECT/"Video D23";stem=f"Bai-giai-chuong-{ch}"
    thu_am.main(scenes,work,out,stem,{"TLS":"tê e lờ ét","RPO":"a pê ô","RTO":"a tê ô"})

    @lru_cache(maxsize=32)
    def board(ix,step,count=None):
        s=scenes[ix]
        im=Image.new("RGB",(g.W,g.H),g.PAPER);d=ImageDraw.Draw(im)
        g.write(d,105,69,"D23   /   XƯỞNG GIẢI BÀI",30,g.AQUA,"bold")
        g.write(d,1810,69,f"CHƯƠNG 0{ch}   /   {ix+1} TRÊN {len(scenes)}",27,g.BLUE,"bold","rm")
        d.line((105,115,1810,115),fill=g.LINE,width=2)
        g.write(d,105,200,s.title,59,g.BLACK,"bold")
        d.line((105,287,1810,287),fill=g.LINE,width=2)
        if s.kind=="quiz":
            g.rr(d,(105,328,1810,780),g.NAVY,r=19)
            for i,(tag,word) in enumerate(s.rows):
                y=413+i*122; col=g.AMBER if step==1 and i==s.correct else g.WHITE
                g.write(d,157,y,tag,40,col,"bold")
                g.lines(d,237,y,word,1295,37,col,"normal",44)
            if count is not None:
                d.ellipse((1650,365,1750,465),outline=g.AMBER,width=4)
                g.write(d,1700,415,str(count),45,g.AMBER,"mono","mm")
        else:
            numeric=(ch,ix) in {(1,1),(2,0),(3,0),(4,1)}
            x2=1063 if numeric else 1795
            for i,(label,detail) in enumerate(s.rows):
                y=331+151*i
                g.rr(d,(108,y,x2,y+127),g.MINT if i==step else g.WHITE if i<step else g.LIGHT,r=12)
                g.write(d,139,y+35,f"0{i+1}",29,g.AQUA if i<=step else g.FADE,"mono")
                if i<=step:
                    g.write(d,232,y+32,label,34,g.AQUA if i==step else g.BLACK,"bold")
                    g.lines(d,232,y+77,detail,x2-261,29,g.BLACK,gap=35)
            if numeric:numeric_plot(d,ch,step)
        d.line((105,830,1810,830),fill=g.LINE,width=2)
        g.write(d,105,1031,s.source,24,g.FADE)
        return im

    def metadata(cues):
        txt=[";FFMETADATA1","title="+title,"language=vie"]
        for ix,s in enumerate(scenes):
            spans=[c for c in cues if c["scene"]==ix]
            txt.extend(["[CHAPTER]","TIMEBASE=1/25",f"START={spans[0]['start']}",f"END={spans[-1]['end']}","title="+s.title])
        return "\n".join(txt)+"\n"

    dung.main(work,out/(stem+".mp4"),board,metadata,False)
    return json.loads((work/"moc.json").read_text(encoding="utf8"))[-1]["end"]/25


if __name__=="__main__":
    for chapter in ([int(sys.argv[1])] if len(sys.argv)>1 else range(1,5)):
        print("Verified render duration",chapter,create(chapter),flush=True)
