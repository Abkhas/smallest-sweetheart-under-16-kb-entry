import json,os,re
W=re.compile(r'[^\W_]+')
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
i=sorted(os.listdir(I))[0]
d=json.loads(open(I+'/'+i,'rb').read())
s={w for w in W.findall(d['message'].lower()) if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if s&{w.lower() for w in W.findall(t)}:
   for w in W.findall(t):
    if w[0].isupper() and w!='I' and w not in r:r.append(w)
n=[w for w in W.findall(d['message']) if w[0].isupper() and w!='I']
os.makedirs(O,exist_ok=True)
open(O+'/'+i[:-3]+'.out','wb').write(json.dumps({'reply':M[d['mood']]+' '+d['name']+', I remember '+(', '.join(r) if r else 'you')+' with you always.','remember':n}).encode())
