import json,os,re
F=re.compile(r'\w+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
for f in os.listdir('/input'):
 n,o,y,g=json.load(open('/input/'+f)).values()
 m={w.lower()for w in F(g)if len(w)>2}
 R=[]
 for h in y:
  if h[0]=='u':
   t=F(h[6:])
   if any(w.lower()in m for w in t):
    for w in t:
     if w[0].isupper()and w not in R:R.append(w)
 N=sorted({w for w in F(g)if w[0].isupper()})
 r=', '.join([n,M[o]]+R+['love you','xoxo'])
 json.dump({'reply':r,'remember':N},open('/output/'+f[:-3]+'.out','w'))
