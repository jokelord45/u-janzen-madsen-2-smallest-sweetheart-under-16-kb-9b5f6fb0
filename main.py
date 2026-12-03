import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
T={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
p='/input/'+os.listdir('/input')[0]
d=json.load(open(p,encoding='u8'))
m=d['message']
w={x.lower()for x in W(m)if len(x)>2}
r=[]
for l in d['history']:
 if l[:6]=='user: 'and any(x.lower()in w for x in W(l[6:])if len(x)>2):
  r+=[x for x in N(l[6:])if x not in r]
s=d['name']+','+T[d['mood']]
if r:s+=' i remember '+' '.join(r)
s+=' i am here for you.'
os.makedirs('/output',exist_ok=True)
open(p.replace('/input/','/output/').replace('.in','.out'),'w').write(json.dumps({'reply':s,'remember':N(m)})+'\n')
