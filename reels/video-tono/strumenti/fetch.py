import json,os,subprocess,sys,gdown,re
S=sys.argv[1]; D=S+'/drive_dl'; A=S+'/audio'
l=[x for x in json.load(open(S+'/drive_list.json')) if x['path'].lower().endswith('.mp4')]
for x in l:
    slug=re.sub(r'[^a-z0-9]+','_',x['path'].lower().rsplit('.',1)[0]).strip('_')
    out=f'{A}/{slug}.mp3'
    if os.path.exists(out): continue
    src=f"{D}/{x['path']}"
    if not os.path.exists(src):
        os.makedirs(os.path.dirname(src),exist_ok=True)
        try: gdown.download(id=x['id'],output=src,quiet=True)
        except Exception as e: print('FAIL',x['path'],e,flush=True); continue
    r=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',src,'-vn','-ac','1','-ar','16000','-b:a','48k',out])
    print('OK' if r.returncode==0 else 'FFFAIL',x['path'],flush=True)
    os.remove(src)
