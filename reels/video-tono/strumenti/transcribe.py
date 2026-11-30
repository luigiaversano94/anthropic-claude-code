import sys,os,json,time,subprocess,numpy as np
def load(p):
    b=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    return np.frombuffer(b,np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
A=sys.argv[1]; T=sys.argv[2]; os.makedirs(T,exist_ok=True)
m=WhisperModel(sys.argv[3] if len(sys.argv)>3 else 'large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
files=sorted(f for f in os.listdir(A) if f.endswith('.mp3'))
if len(sys.argv)>4: files=files[:int(sys.argv[4])]
for f in files:
    out=f'{T}/{f[:-4]}.json'
    if os.path.exists(out): continue
    t=time.time()
    segs,info=m.transcribe(load(f'{A}/{f}'),language='it',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False)
    S=[dict(start=s.start,end=s.end,text=s.text.strip(),words=[dict(w=w.word,s=round(w.start,2),e=round(w.end,2),p=round(w.probability,2)) for w in s.words]) for s in segs]
    json.dump(dict(file=f,duration=info.duration,segments=S),open(out,'w'),ensure_ascii=False)
    print(f,round(info.duration),'s in',round(time.time()-t),'s',flush=True)
