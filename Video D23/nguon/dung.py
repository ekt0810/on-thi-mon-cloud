"""Dựng MP4 với bảng chuyển động, lời giảng, phụ đề và chapter markers."""
import json
import math
import subprocess
import tempfile
from pathlib import Path
from functools import lru_cache
from PIL import ImageDraw
import imageio_ffmpeg
from noidung import scenes
from bang_giang import board, caption, W, H, BLUE, AQUA, AMBER, WHITE, write

BASE=Path(__file__).resolve().parent
OUT=BASE.parent
FPS=25
FILES=OUT/"On-thi-Cloud-D23.mp4"


def animate(im,idx,k,frac):
    """Animer la conséquence sur le schéma, dans la zone du point étudié."""
    s=scenes[idx]
    if s.kind=="flow" and k>0:
        im=im.copy(); d=ImageDraw.Draw(im)
        x=116+k*583
        cx=int(x-114+96*frac)
        d.ellipse((cx-9,515,cx+9,533),fill=AMBER,outline=BLUE,width=2)
        if frac>.77:
            d.line((x+20,690,x+20+int(394*(frac-.77)/.23),690),fill=AQUA,width=4)
    elif s.kind=="traffic" and k==0 and idx==0:
        im=im.copy(); d=ImageDraw.Draw(im)
        distance=frac*2
        if distance<1:x=830+int(229*distance)
        else:x=1240+int(173*(distance-1))
        d.rounded_rectangle((x-8,494,x+8,523),4,fill=AMBER,outline=BLUE,width=2)
    return im


def make_chapters(cues):
    tags=["Mở đầu","1. Tổng quan","2. Kiến trúc và ảo hóa","3. Truy nhập và lưu trữ",
          "4. Bảo mật","Tổng kết"]
    first={}
    for c in cues:
        first.setdefault(scenes[c["scene"]].chapter,c["start"])
    ends=list(first.values())[1:]+[cues[-1]["end"]]
    t=[";FFMETADATA1","title=Ôn thi Điện toán đám mây | D23","language=vie"]
    for (ch,start),end in zip(first.items(),ends):
        t.extend(["[CHAPTER]","TIMEBASE=1/25",f"START={start}",f"END={end}",f"title={tags[ch]}"])
    return "\n".join(t)+"\n"


def main(work_dir=BASE, output_path=FILES, painter=board, chapters=None, use_original_motion=True, step_motion=None):
    cues=json.loads((work_dir/"moc.json").read_text(encoding="utf8"))
    ff=imageio_ffmpeg.get_ffmpeg_exe()
    with tempfile.TemporaryDirectory(prefix="d23-render-") as temp:
        tmp=Path(temp); manifest=["ffconcat version 1.0"]; index=0; written=0
        def put(im,nframes):
            nonlocal index,written
            if not nframes:return
            name=f"v{index:05}.png"; index+=1; written+=nframes
            im.save(tmp/name,compress_level=1)
            manifest.extend([f"file {name}",f"duration {nframes/FPS:.3f}"])
        for c in cues:
            i,k=c["scene"],c["step"]
            total=c["end"]-c["start"]
            if c.get("quiz_pause"):
                for tick in range(0,total,FPS):
                    put(painter(i,0,math.ceil((total-tick)/FPS)),min(FPS,total-tick))
                continue
            clean=painter(i,k)
            text=c["subtitle"]
            img=caption(clean,text)
            spoken=c.get("speech_end",c["end"])-c["start"]
            used=0
            if step_motion and c.get("first") and step_motion(i,k):
                span=min(30,spoken)
                for j in range(0,span,2):
                    n=min(2,span-j); pos=(j+n)/span
                    put(caption(painter(i,k,progress=1-(1-pos)**2),text),n);used+=n
            elif c.get("first") and k>0 and spoken>=12:
                old=painter(i,k-1)
                # Lớp mới được viết ra theo chiều đọc. Tiêu đề và phụ đề giữ nguyên.
                for j in range(1,8):
                    f=j/8; blend=old.copy()
                    xx=round(W*(1-(1-f)**1.3))
                    blend.paste(clean.crop((0,330,xx,815)),(0,330))
                    put(caption(blend,text),1); used+=1
            if use_original_motion and c.get("first") and ((scenes[i].kind=="flow" and k) or (i==0 and k==0)):
                available=min(30,spoken-used)
                for progress in range(0,available,2):
                    n=min(2,available-progress)
                    put(caption(animate(clean,i,k,progress/max(1,available-1)),text),n)
                    used+=n
            put(img,max(0,spoken-used))
            put(clean,total-spoken)
        assert written==cues[-1]["end"]
        manifest.append(f"file v{index-1:05}.png")
        (tmp/"timeline.txt").write_text("\n".join(manifest)+"\n",encoding="ascii")
        (tmp/"chapters.ffmeta").write_text((chapters or make_chapters)(cues),encoding="utf8")
        args=[ff,"-y","-v","warning","-f","concat","-safe","0","-i",str(tmp/"timeline.txt"),
              "-i",str(work_dir/"thuyet-minh.wav"),"-i",str(tmp/"chapters.ffmeta"),
              "-map","0:v:0","-map","1:a:0","-map_metadata","2","-map_chapters","2",
              "-t",str(written/FPS),"-vf","fps=25,scale=out_color_matrix=bt709,format=yuv420p",
              "-c:v","libx264","-preset","veryfast","-crf","18","-threads","5",
              "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
              "-c:a","aac","-ar","48000","-b:a","144k","-metadata:s:a:0","language=vie",
              "-movflags","+faststart",str(output_path)]
        print(f"Encoding {written/FPS:.2f}s, {index} graphic states",flush=True)
        # Hoàn tất mã hóa ở một tệp riêng trước khi thay bản mà người học đang mở.
        with tempfile.TemporaryDirectory(dir=output_path.parent,prefix=".d23-") as staging:
            pending=Path(staging)/output_path.name
            args[-1]=str(pending)
            subprocess.run(args,check=True)
            pending.replace(output_path)
    print(output_path,flush=True)


if __name__=="__main__":
    main()
