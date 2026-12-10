"""Lấy hai khung hình từ mỗi cảnh của MP4 và đo âm lượng của chính bản mã hóa."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import cv2
import imageio_ffmpeg
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]


def inspect(key):
    movie=ROOT/"Video D23"/("Chuyen-de-"+key+".mp4")
    work=Path(os.environ["LOCALAPPDATA"])/"codex-course-audio"/("chuyen-de-"+key)
    cues=json.loads((work/"moc.json").read_text(encoding="utf8"))
    audio=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),"-hide_banner","-nostats","-i",str(movie),
        "-map","0:a:0","-af","loudnorm=I=-16:TP=-1.5:LRA=9:print_format=json","-f","null","-"],
        capture_output=True,encoding="utf8",errors="replace",check=True).stderr
    meter=json.JSONDecoder().raw_decode(audio[audio.rindex("{"):])[0]
    count=max(c["scene"] for c in cues)+1
    cap=cv2.VideoCapture(str(movie)); sheet=Image.new("RGB",(1024,count*288),"white")
    for i in range(count):
        spoken=[c for c in cues if c["scene"]==i and c.get("subtitle")]
        for col,k in enumerate([0,spoken[-1]["step"]]):
            clips=[c for c in spoken if c["step"]==k]
            cue=clips[len(clips)//2]
            cap.set(cv2.CAP_PROP_POS_MSEC,(cue["start"]+cue["speech_end"])*20)
            ok,frame=cap.read()
            if not ok:raise ValueError((movie,i,k))
            im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB))
            im.thumbnail((512,288));sheet.paste(im,(col*512,i*288))
    cap.release()
    path=Path(tempfile.gettempdir())/("d23-cut-"+key+".jpg");sheet.save(path,quality=89)
    print(key, meter["input_i"],"LUFS,",meter["input_tp"],"dBTP,",meter["input_lra"],"LU;",path,flush=True)
    print("Chapter seconds:",[min(c["start"] for c in cues if c["scene"]==i)/25 for i in range(count)],flush=True)


if __name__=="__main__":
    for key in sys.argv[1:]:inspect(key)
