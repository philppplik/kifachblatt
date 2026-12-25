import subprocess,time,json,os
t={'kfbsa':('https://kifachblatt.de/seed-asr-2-5-bestehende-kennungen-analyse','Seed ASR 2.5'),
   'iwsa':('https://intelligenz-welt.de/artikel/seed-asr-2-5-byteplus-api/','Seed ASR 2.5'),
   'iwsap':('https://intelligenz-welt.de/ki-modelle/seed-asr-2-5/','Seed ASR')}
p='/tmp/sakfb/live.json'
st=json.load(open(p)) if os.path.exists(p) else {}
end=time.time()+int(os.environ.get('SECS','95'))
while time.time()<end and len(st)<len(t):
    for k,(u,m) in t.items():
        if k in st: continue
        b=subprocess.run(['curl','-s','-m','20',u],capture_output=True,text=True).stdout
        if m in b:
            st[k]={'time':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'url':u}
            json.dump(st,open(p,'w'),indent=1); print('LIVE',k,st[k]['time'],flush=True)
    time.sleep(7)
print(json.dumps(st,indent=1),flush=True)
