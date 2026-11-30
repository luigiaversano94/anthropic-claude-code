import json,os,subprocess,sys,gdown,re
S=sys.argv[1]; want=sys.argv[2:]
l={x['path']:x['id'] for x in json.load(open(S+'/drive_list.json'))}
for p in want:
    slug=re.sub(r'[^a-z0-9]+','_',p.lower().rsplit('.',1)[0]).strip('_')
    out=f'{S}/raw_audio/{slug}.mp3'
    if os.path.exists(out): continue
    src=f'{S}/raw_dl/tmp.mov'
    gdown.download(id=l[p],output=src,quiet=True)
    r=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',src,'-vn','-ac','1','-ar','16000','-b:a','48k',out])
    print('OK' if r.returncode==0 else 'FAIL',p,flush=True); os.remove(src)
