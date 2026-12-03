import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
i=sorted(os.listdir('/input'))[0]
d=json.loads(open('/input/'+i,'rb').read())
s={w for w in W.findall(d['message'].lower()) if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if s&{w.lower() for w in W.findall(t)}:
   for w in W.findall(t):
    if w[0].isupper() and w!='I' and w not in r:r.append(w)
n=[w for w in W.findall(d['message']) if w[0].isupper() and w!='I']
o='/output/'+i[:-3]+'.out'
os.makedirs('/output',exist_ok=True)
open(o,'wb').write(json.dumps({'reply':M[d['mood']]+' '+d['name']+', I remember '+(', '.join(r) if r else 'you')+' with you always.','remember':n}).encode())
