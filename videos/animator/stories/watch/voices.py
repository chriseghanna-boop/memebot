"""python voices.py OUTDIR : after elevenlabs.py, turns Tom into a giant and Wren into a small child (pitch), and keeps the word times in step."""
import json,subprocess,sys
from pathlib import Path
O=Path(sys.argv[1]);F={"pls":(.76,1.0),"t1":(.78,1.12),"t2":(.78,1.08),"w1":(1.17,.90),"w2":(1.17,.90),"w3":(1.15,.86)}   # pitch, speed
for k,(p,s) in F.items():
    raw=O/f"raw_{k}.wav"
    if not raw.exists():raw.write_bytes((O/f"voice_{k}.wav").read_bytes());(O/f"rawwords_{k}.json").write_text((O/f"words_{k}.json").read_text())
    f=f"asetrate={int(44100*p)},aresample=44100,atempo={s/p:.4f}"
    if p<1:f="[0:a]"+f+",asplit[a][b];[b]asetrate=33075,aresample=44100,atempo=1.3333,lowpass=f=900,volume=.7[c];[a][c]amix=2:duration=first:normalize=0"
    subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-filter_complex",f,"-ac","1","-ar","44100",O/f"voice_{k}.wav"],check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",O/f"voice_{k}.wav"],capture_output=True,text=True).stdout);w=json.loads((O/f"rawwords_{k}.json").read_text());(O/f"words_{k}.json").write_text(json.dumps([round(x*d/w[-1],3) for x in w]))
