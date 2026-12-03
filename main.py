import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
T={'happy':'yay! what a lovely day to hear that.','sad':'i am so sorry to hear that.','tired':'please take a rest now.','anxious':'breathe with me, nice and slow.','angry':'go on and vent, i am listening.','excited':'woohoo! that sounds amazing.','lonely':'i am right beside you, always.','bored':'let us play a game now.'}
p='/input/'+os.listdir('/input')[0]
d=json.load(open(p,encoding='utf-8'))
m=d['message']
w={x.lower()for x in W(m)if len(x)>2}
r=[]
for l in d['history']:
 if l[:6]=='user: 'and any(x.lower()in w for x in W(l[6:])if len(x)>2):
  r+=[x for x in N(l[6:])if x not in r]
s=d['name']+', '+T[d['mood']]
if r:s+=' i remember '+', '.join(r)+'.'
s+=' i am here for you.'
os.makedirs('/output',exist_ok=True)
open(p.replace('/input/','/output/').replace('.in','.out'),'w').write(json.dumps({'reply':s,'remember':['mentioned '+x for x in N(m)]})+'\n')
