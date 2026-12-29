"""Reads the lesson files in tools/content.  # stage | == lesson | T tip | W word=meaning=picture | S sentence=meaning=picture, with [right|wrong|wrong] for the grammar gap."""
import re,os,json,collections
HERE=os.path.dirname(os.path.abspath(__file__));P=os.path.join(HERE,'..','pics')
have={f[:-5] for f in os.listdir(P)}
units=[];stages=[]
for f in ['c1.txt','c2.txt','c3.txt','c4.txt']:
    for n,l in enumerate(open(os.path.join(HERE,'content',f),encoding='utf-8'),1):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='#': a,b=l[2:].split('|');stages.append({'en':a,'ur':b});continue
        if l[:2]=='==': i,en,ur=l[3:].split('|');units.append({'id':i,'en':en,'ur':ur,'st':len(stages)-1,'tips':[],'w':[],'s':[]});continue
        k,r=l.split(' ',1);u=units[-1]
        if k=='T': u['tips'].append(r)
        elif k=='W':
            p=r.split('=');assert len(p)in(3,4),(f,n,l);u['w'].append({'u':p[0],'e':p[1],'p':p[2],**({'g':p[3]} if len(p)>3 else {})})
        else:
            p=r.split('=');assert len(p)==3,(f,n,l);d={'u':p[0],'e':p[1],'p':p[2]}
            m=re.search(r'\[(.*?)\]',p[0])
            if m:
                o=m[1].split('|');assert len(o)==3 and len(set(o))==3,(f,n,l);d['o']=o;d['u']=p[0].replace(m[0],'⟦'+o[0]+'⟧')
            if len(k)>1:d['v']=k[1]
            u['s'].append(d)
def split_pic(p):
    m=re.match(r'^(.*?)(?:@(\w+))?$',p);base,bad=m[1],m[2]
    parts=re.split(r'[+<>]',base);out=[]
    for x in parts:
        x=re.sub(r'^[!?]+','',x);x=re.sub(r'^(near|far):','',x);x=re.sub(r'\*\d+$','',x);x=re.sub(r'^[!?]+','',x);out.append(x)
    return out,bad
CARD=r'^(num|clk|cal|day|pos|pro|q|tag):'
def name(x): return re.sub('[: ]','',x.replace(':','-',1)).lower() if re.match(CARD,x) else x   # picture code -> file name in pics/
pics=set();bad=set();nocard=set()   # used, missing paintings, and cards that tools/cards.py can make
def use(x):
    n=name(x)
    if n in have: pics.add(n)
    elif re.match(CARD,x) or n in('hand-down','meadow','danger','forbidden','then','allah'): nocard.add(x)
    else: bad.add(x)
for u in units:
    for k in 'ws':
        seen={}
        for it in u[k]:
            xs,who=split_pic(it['p'])
            for x in xs: use(x)
            if who in('I','we','you','aap','he','they'): use('pro:'+who)
            if re.search('near:|far:',it['p']): use('hand-down')
            if 'far:' in it['p']: use('meadow')
            if it['p'] in seen and u['id'][0]!='S': print('DUP',u['id'],k,it['p'],it['u'],'|',seen[it['p']])
            seen[it['p']]=it['u']
def toks(s): return [t for t in re.sub(r'[⟦⟧۔؟،!:()]',' ',s).split() if t]
if __name__=='__main__':
    print('missing',bad,'cards to make',nocard);print(len(units),'units',sum(len(u['w'])for u in units),'w',sum(len(u['s'])for u in units),'s',len(pics),'pics')
    c=collections.Counter()
    for u in units:
        for it in u['w']+u['s']:
            for t in toks(it['u']):c[t]+=1
            for o in it.get('o',[]):
                for t in toks(o):c[t]+=1
    print(len(c));print(' '.join(sorted(c)))
