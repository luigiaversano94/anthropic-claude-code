import json,glob,sys,re,collections,statistics as st
T=sys.argv[1]; rows=[]
allw=[];opens=[];closes=[];sentlens=[]
for f in sorted(glob.glob(T+'/*.json')):
    d=json.load(open(f)); W=[w for s in d['segments'] for w in s['words']]
    if len(W)<15: rows.append((d['file'],len(W),None)); continue
    span=W[-1]['e']-W[0]['s']
    gaps=[W[i+1]['s']-W[i]['e'] for i in range(len(W)-1)]
    pauses=[g for g in gaps if g>=0.25]
    speech=span-sum(pauses)
    txt=' '.join(s['text'] for s in d['segments'])
    sents=[x for x in re.split(r'(?<=[.?!])\s+',txt) if x.strip()]
    sl=[len(x.split()) for x in sents]; sentlens+=sl
    rows.append((d['file'],len(W),dict(dur=round(d['duration']),span=round(span,1),wpm=round(len(W)/span*60),wpm_net=round(len(W)/speech*60),n_pause=len(pauses),pause_med=round(st.median(pauses),2) if pauses else 0,pause_per_min=round(len(pauses)/span*60,1),sent_mean=round(st.mean(sl),1),q=txt.count('?'))))
    opens.append((d['file'],' '.join(sents[:2])));closes.append((d['file'],' '.join(sents[-2:])))
    allw+= [re.sub(r"[^\wàèéìòù']",'',w['w'].lower()) for w in W]
json.dump(dict(rows=rows,opens=opens,closes=closes,sentlens=sentlens,words=allw),open(sys.argv[2],'w'),ensure_ascii=False)
ok=[r[2] for r in rows if r[2]]
for k in ['dur','wpm','wpm_net','pause_per_min','pause_med','sent_mean']:
    v=[r[k] for r in ok]; print(k,'median',st.median(v),'p10',sorted(v)[len(v)//10],'p90',sorted(v)[9*len(v)//10])
print('n',len(ok),'skipped',[r[0] for r in rows if not r[2]])
