import json,os,re
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
W=re.compile(r'\w+').findall
N=lambda s:[x for x in W(s) if x!='I' and x[0].isupper()]
for f in os.listdir(I):
 if f[-3:]=='.in':
  n,m,h,s=json.load(open(I+'/'+f)).values()
  u=[x[6:] for x in h if x[:6]=='user: ']
  g={x.lower() for x in W(s) if len(x)>2}
  R=list(dict.fromkeys(x for l in u if any(len(y)>2 and y.lower() in g for y in W(l)) for x in N(l)))
  T=list(dict.fromkeys(N(s)))
  p=f'{n} {M[m]} dear'
  if R:p+=' '+' '.join(R)
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':T}))
