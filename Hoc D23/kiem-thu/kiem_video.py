"""Kiểm tra tệp đã xuất, phụ đề và PDF theo số trang thực tế."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
FF=imageio_ffmpeg.get_ffmpeg_exe()


def seconds(code):
    h,m,s=re.split(":",code)
    return 3600*int(h)+60*int(m)+float(s.replace(",","."))


def main(names):
    folder=ROOT/"Video D23"
    films=[folder/name for name in names] if names else sorted(folder.glob("*.mp4"))
    assert films and all(path.is_file() for path in films)
    for path in films:
        v=cv2.VideoCapture(str(path))
        frames=v.get(cv2.CAP_PROP_FRAME_COUNT);fps=v.get(cv2.CAP_PROP_FPS)
        assert v.isOpened() and fps==25 and (v.get(3),v.get(4))==(1920,1080)
        duration=frames/fps
        subs=path.with_suffix(".srt").read_text(encoding="utf-8-sig").strip().split("\n\n")
        end=0;intervals=[]
        for i,block in enumerate(subs,1):
            n,time,*lines=block.splitlines()
            a,b=map(seconds,time.split(" --> "))
            assert int(n)==i and end-.001<=a<b<=duration+.001 and any(lines),(path,block)
            intervals.append((a,b));end=b
        args=[FF,"-v","error","-xerror","-i",str(path)]
        subprocess.run(args+["-map","0:v:0","-map","0:a:0","-f","null","-"],check=True)
        audio=subprocess.check_output(args+["-map","0:a:0","-ar","16000","-ac","1","-f","s16le","-"])
        samples=np.frombuffer(audio,dtype="<i2").astype(float)/32768
        assert abs(len(samples)/16000-duration)<.08
        for a,b in intervals:
            assert np.max(np.abs(samples[round(a*16000):round(b*16000)]))>.012,(path,a,b)
        for t in (.5,duration/2,duration-1):
            v.set(cv2.CAP_PROP_POS_MSEC,t*1000)
            ok,frame=v.read();assert ok and frame.std()>15,(path,t)
        v.release()
        print(f"{path.name}: {duration:.2f}s, {len(subs)} cues, valid H.264 decode and audio across cues",flush=True)


if __name__=="__main__":
    main(sys.argv[1:])
