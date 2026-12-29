"""Pronunciation: turns the roman spellings in content/lexicon.txt into sounds for the voice, and into the roman letters shown in the app."""
import os,re,unicodedata
LEX={}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'content','lexicon.txt'),encoding='utf-8'):
    a,b,c=l.rstrip('\n').split(' ',2);LEX[a]=(b,c)
C=[('chh','cʰ'),('kh','kʰ'),('gh','ɡʰ'),('ch','c'),('jh','ɟʰ'),('Th','ʈʰ'),('Dh','ɖʰ'),('th','tʰ'),('dh','dʰ'),('ph','pʰ'),('bh','bʰ'),('Rh','r.h'),('sh','ʃ'),
('T','ʈ'),('D','ɖ'),('R','r.'),('x','x'),('G','ɣ'),('q','q'),('k','k'),('g','ɡ'),('j','ɟ'),('t','t'),('d','d'),('p','p'),('b','b'),('m','m'),('n','n'),('y','j'),('r','r'),('l','l'),('w','ʋ'),('v','ʋ'),('s','s'),('h','h'),('z','z'),('f','f'),("'",'')]
V=[('aa','aː'),('ii','iː'),('uu','uː'),('ai','ɛ'),('au','ɔː'),('a','ʌ'),('i','ɪ'),('u','ʊ'),('e','eː'),('E','ɛ'),('o','oː')]
WEAK=set('hai ho haa~ hai~ huu~ kaa kii ke ko se me~ par ne to aur yaa jo gaa gii ge thaa thii the is us kyaa bhii'.split())
# written roman where stress or the usual sound needs help
FIX={'bahut':'bˈɔhʊt','sallallaahualaihiwasallam':'səllˈʌllaːhʊ əlˈɛhɪ ʋəsˈʌlləm','allaah':'əllˈaːh','muhammad':'mʊhˈʌmmʌd',"qur'aan":'qʊrʔˈaːn',"in'aam":'ɪnˈaːm','wo':'wˈoː','dho-o':'dʰˈoːʊoː','so-o':'sˈoːʊoː','nahii~':'nahˈiːn','hai~':'hẽːn','naii':'nˈʌiː','gaii':'ɡˈʌiː','subah':'sˈʊbʌh','jagah':'ɟˈʌɡʌh','wajah':'ʋˈʌɟʌh','chhE':'cʰˈɛː'}
def parse(w):
    out=[];i=0
    while i<len(w):
        for a,b in V:
            if w.startswith(a,i):
                i+=len(a);nas=i<len(w) and w[i]=='~'
                if nas:i+=1
                out.append(['V',a,b,nas]);break
        else:
            for a,b in C:
                if w.startswith(a,i): i+=len(a);out.append(['C',a,b]) if b else None;break
            else:
                if w[i]=='-': i+=1;continue
                raise ValueError(w[i:])
    return out
def ipa(w):
    if w in FIX: return FIX[w]
    s=parse(w);vi=[k for k,x in enumerate(s) if x[0]=='V'];n=len(vi)
    def weight(j):
        a=s[vi[j]][1];L=2 if len(a)==2 or a in'eo' else 1
        nxt=(vi[j+1] if j+1<n else len(s))-vi[j]-1
        coda=nxt if j==n-1 else max(0,nxt-1)
        return L+coda+(1 if s[vi[j]][3] and L==1 else 0)
    if n==1: st=0
    elif weight(n-1)>=3: st=n-1
    elif n==2 or weight(n-2)>=2: st=n-2
    else: st=n-3
    if w in WEAK: st=-1
    r=''
    for k,x in enumerate(s):
        if x[0]=='C': r+=x[2];continue
        j=vi.index(k);a,b,nas=x[1],x[2],x[3];last=k==len(s)-1
        if a=='a' and j!=st: b='a' if j==0 or True else b
        if a=='ii' and last and not nas and n>1: b='i'
        tail=''
        if nas:
            if a=='uu' and last: tail='n';
            elif a=='ii' and last: tail='n'
            elif a in('ai','e'): b='ẽ' if a=='ai' or last else 'ẽː'
            else: b=b[0]+'\u0303'+b[1:]
        r+=('ˈ' if j==st else '')+b+tail
    return r
def toks(s): return [t for t in re.sub(r'[⟦⟧۔؟،!:()]',' ',s).split() if t]
def sent(u):
    u=u.replace('⟦','').replace('⟧','');out=''
    for t in re.findall(r'[۔؟،!:]|[^\s۔؟،!:()]+',u):
        if t in '۔؟،!:': out+={'۔':'.','؟':'?','،':',','!':'!',':':','}[t]
        else: out+=(' ' if out else '')+ipa(LEX[t][0])
    out=unicodedata.normalize('NFD',out)
    return out if out[-1] in '.?!' else out+'.'
DISP=[('x','ḵh'),('G','ġh'),('Rh','ṛh'),('R','ṛ'),('Th','ṭh'),('T','ṭ'),('Dh','ḍh'),('D','ḍ'),('aa','ā'),('ii','ī'),('uu','ū'),('~','ṉ'),('E','e'),("'",'’')]
NAMES={'Ehmad','umar','zainab','faatimaa','yuusuf','allaah','muhammad',"qur'aan",'paakistaan','urduu','ramzaan','makkaa'}
def disp(b):
    if b.startswith('sallall'): return 'ṣallallāhu ʿalaihi wa sallam'
    if b=='Ehmad': return 'Ahmad'
    cap=b in NAMES
    for a,c in DISP:b=b.replace(a,c)
    return b[0].upper()+b[1:] if cap else b
if __name__=='__main__':
    for t in 'لڑکا بیمار ہے|میں مَیں ہیں ہوں نہیں|خوبصورت'.split('|')[:2]: print(sent(t))
    for w in list(LEX)[::23]: print(w,LEX[w][0],ipa(LEX[w][0]),disp(LEX[w][0]),end=' ; ')
