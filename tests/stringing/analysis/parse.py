import re,sys,math
f=sys.argv[1]
z=None;layer=0;rows=[]
x=y=0.0;F=0;lt={};cur_t=0.0;last_temp=None
retr=[];zhop=0;wipes=0;travF={};fans=[]
lines=open(f).read().splitlines()
prevZ=None;zcur=0
for i,l in enumerate(lines):
    if l.startswith(';LAYER_CHANGE'): layer+=1
    m=re.match(r';Z:([\d.]+)',l)
    if m: z=float(m.group(1))
    m=re.match(r'M10[49] S(\d+)',l)
    if m:
        s=int(m.group(1))
        if s!=last_temp: rows.append((i+1,layer,z,l.split(';')[0].strip())); last_temp=s
    m=re.match(r'M106 S(\d+)',l)
    if m: fans.append((layer,z,int(m.group(1))))
    if l.startswith('M107'): fans.append((layer,z,0))
    if 'WIPE' in l and l.startswith(';WIPE_START'): wipes+=1
    if l.startswith('G1') or l.startswith('G0') or l.startswith('G2') or l.startswith('G3'):
        d=dict(re.findall(r'([XYZEF])(-?[\d.]+)',l.split(';')[0]))
        if 'F' in d: F=float(d['F'])
        nx=float(d.get('X',x)); ny=float(d.get('Y',y)); nz=float(d.get('Z',zcur))
        dist=math.hypot(nx-x,ny-y)
        if 'E' in d and float(d['E'])<0 and dist==0: retr.append((float(d['E']),F))
        if 'Z' in d and 'X' not in d and nz>zcur+0.05 and layer>0: zhop+=1
        if 'E' not in d and dist>0 and layer>1: travF[F]=travF.get(F,0)+1
        if F>0: lt[layer]=lt.get(layer,0)+math.hypot(dist,nz-zcur)/(F/60)
        x,y,zcur=nx,ny,nz
print("TEMP CHANGES (line, layer, Z, cmd)")
for r in rows: print(r)
print("FAN:",sorted(set((a,c) for a,b,c in fans))[:20], "count",len(fans))
from collections import Counter
print("RETRACTS:",Counter(retr).most_common(5),"n=",len(retr))
print("Z-lifts (Z-only up moves after layer 0):",zhop," wipes:",wipes)
print("travel F:",sorted(travF.items(),key=lambda t:-t[1])[:5])
print("layer times (s, no accel) sample:",{k:round(v,1) for k,v in lt.items() if k in (1,2,3,5,10,30,31,32,50,80,100,130,150,155)})
