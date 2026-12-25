import subprocess,time,json,os
t={'kfb':('https://kifachblatt.de/ling-3-3-flash-architektur-analyse','2,20 CNY'),
   'iw':('https://intelligenz-welt.de/artikel/ling-3-3-flash-offene-gewichte/','2,20 CNY')}
p='/tmp/lingkfb/first.json'
st=json.load(open(p)) if os.path.exists(p) else {}
end=time.time()+100
while time.time()<end and len(st)<2:
    for k,(u,m) in t.items():
        if k in st: continue
        b=subprocess.run(['curl','-s','-m','20',u],capture_output=True,text=True).stdout
        if m in b:
            st[k]={'time':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'url':u}
            json.dump(st,open(p,'w'),indent=1); print('LIVE',k,st[k]['time'],flush=True)
    time.sleep(8)
print(st,flush=True)
