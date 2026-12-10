"""Tạo tiếng nói tại máy và khớp phụ đề theo số mẫu âm thanh của từng câu."""
import hashlib
import json
import os
import re
import wave
from pathlib import Path

import numpy as np
import onnxruntime as ort
from piper import PiperVoice, SynthesisConfig
from piper.config import PiperConfig
from piper.voice import ESPEAK_DATA_DIR
from noidung import scenes

BASE = Path(__file__).resolve().parent
OUT = BASE.parent
CACHE = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "codex-course-audio"
MODEL = CACHE / "vi_VN-vais1000-medium.onnx"
RATE = 22050
FPS = 25
PRONOUNCE = {"IaaS": "ai át", "PaaS": "pa át", "SaaS": "sa át",
             "AWS": "a vê kép ét", "EBS": "i bi ét", "S3": "ét ba",
             "hypervisor": "hai pơ vai zơ"}


def phrases(paragraph):
    result = []
    for sentence in re.split(r"(?<=[.?!])\s+", paragraph):
        fragments = re.split(r"(?<=,)\s+", sentence) if len(sentence) > 112 else [sentence]
        combined = ""
        for fragment in fragments:
            if combined and len(combined + fragment) > 108:
                result.append(combined)
                combined = ""
            combined = (combined + " " + fragment).strip()
        if combined:
            result.append(combined)
    return result


def timecode(frame):
    ms = round(frame / FPS * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"


def main(lesson_scenes=None, work_dir=BASE, output_dir=OUT, stem="On-thi-Cloud-D23", pronunciations=None):
    lesson_scenes = scenes if lesson_scenes is None else lesson_scenes
    dictionary = dict(PRONOUNCE, **(pronunciations or {}))
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 3
    opts.inter_op_num_threads = 1
    voice = PiperVoice(config=PiperConfig.from_dict(json.loads(MODEL.with_suffix(".onnx.json").read_text(encoding="utf8"))),
                       session=ort.InferenceSession(str(MODEL), opts, providers=["CPUExecutionProvider"]),
                       espeak_data_dir=ESPEAK_DATA_DIR, download_dir=CACHE)
    cfg = SynthesisConfig(noise_scale=.5, noise_w_scale=.333)
    clips = CACHE / "doan-am-D23"
    clips.mkdir(exist_ok=True)
    timeline, captions, pcm = [], [], []
    frame = 0
    for i, scene in enumerate(lesson_scenes):
        for k, paragraph in enumerate(scene.speech):
            for j, phrase in enumerate(phrases(paragraph)):
                spoken = phrase
                for term, sound in dictionary.items():
                    spoken = spoken.replace(term, sound)
                key = hashlib.sha256(spoken.encode()).hexdigest()[:20]
                datafile = clips / (key + ".pcm")
                if not datafile.exists():
                    data = b"".join(chunk.audio_int16_bytes for chunk in voice.synthesize(spoken, cfg))
                    if len(data) < 300:
                        raise ValueError(f"Empty narration: {phrase}")
                    datafile.write_bytes(data)
                samples = np.frombuffer(datafile.read_bytes(), dtype="<i2").astype(np.float32)
                peak = np.max(np.abs(samples))
                samples = np.int16(samples * min(1, 27000 / max(1, peak)))
                start = frame
                frames = int(np.ceil(len(samples)*FPS/RATE))
                frame += frames
                captions.append(dict(start=start, end=frame, text=phrase))
                frame += 5 if phrase[-1] in '.!?' else 2
                pad = (frame-start)*(RATE//FPS) - len(samples)
                pcm.extend([samples.tobytes(), bytes(2*pad)])
                timeline.append(dict(scene=i, step=k, first=(j==0), start=start, end=frame,
                                     subtitle=phrase, speech_end=start+frames))
            if scene.kind in ("quiz","oral") and k==0:
                end = frame+getattr(scene,"pause_seconds",5)*FPS
                timeline.append(dict(scene=i,step=k,start=frame,end=end,quiz_pause=True,subtitle=""))
                pcm.append(bytes((end-frame)*(RATE//FPS)*2))
                frame=end
        last=round(.72*FPS)
        timeline.append(dict(scene=i,step=len(scene.speech)-1,start=frame,end=frame+last,subtitle=""))
        pcm.append(bytes(last*(RATE//FPS)*2))
        frame+=last
        print(f"{i+1}/{len(lesson_scenes)}  {frame/FPS:.1f}s", flush=True)
    with wave.open(str(work_dir/"thuyet-minh.wav"),"wb") as writer:
        writer.setparams((1,2,RATE,0,"NONE","not compressed"))
        writer.writeframes(b"".join(pcm))
    (work_dir/"moc.json").write_text(json.dumps(timeline,ensure_ascii=False,indent=1),encoding="utf8")
    (output_dir/(stem+".srt")).write_text("\n\n".join(
        f"{j}\n{timecode(c['start'])} --> {timecode(c['end'])}\n{c['text']}" for j,c in enumerate(captions,1)
    )+"\n",encoding="utf-8-sig")


if __name__=="__main__":
    main()
