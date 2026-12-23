sys_path=0
import sys,random
import play2 as Q
import play as T
from play2 import FL,AL,BA,KA,CB,OB,CO,HE,FA
from demo_util import *
rnd=random.Random(5)
def song(t0,notes,inst=-1,breaths=True):
    """(beats sec, key, vel[, 'b' = new breath before]) -> bound phrases played by a person: time gives a little, long notes swell"""
    ev=[];t=t0;cv=[(0,.8)]
    ph=[];cur=[]
    for n in notes:
        if n[1]==0: ph.append((cur,n[0]));cur=[]
        else: cur.append(n)
    ph.append((cur,0))
    for c,rest in ph:
        T_=sum(n[0] for n in c);u=0;cv.append((t-.02,.70))
        for i,n in enumerate(c):
            d=n[0]*(1+rnd.uniform(-.035,.035))*(1.06 if i==len(c)-1 else 1)
            a=t;ev.append((a+rnd.uniform(-.006,.006),d+(.05 if i<len(c)-1 else -.08),n[1],n[2],inst));x=(u+n[0]/2)/T_
            top=.74+.26*np.sin(np.pi*min(1,x*1.05))
            if d>1.1: cv+=[(a+.05,top-.10),(a+d*.55,top+.05),(a+d*.95,top-.16)]
            else: cv.append((a+d/2,top))
            t+=d;u+=n[0]
        t+=rest
    return ev,sorted(cv),t
def solo(name,notes,inst,t0=.5,tail=3.6,**k):
    ev,cv,t=song(t0,notes);o=dict(inst=inst,vib=.55,room=.3,size=.46,mono=1,life=.5,air=.5);o.update(k);x=Q.render(ev,t+tail,curve=cv,**o)
    if name: save(name,x)
    return x
def pad(x,n): return np.concatenate([x,np.zeros((max(0,n-len(x)),2))])[:n]
bass=[(1.8,50,.7),(.6,53,.65),(.6,52,.65),(2.4,45,.7),(.55,0,0),(1.2,48,.65),(.6,50,.7),(.6,53,.75),(3.0,55,.85),(.55,0,0),(1.2,57,.85),(.6,55,.75),(.6,53,.7),(1.2,52,.65),(1.2,48,.6),(3.6,50,.6)]
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'all'
    if w in('all','1'): solo('1 Bassfloete solo NEU',bass,BA)
    ch=[(38,45,53,57,60),(34,46,53,57,62),(31,43,50,58,62),(33,45,52,55,61),(26,38,50,57,65)];ev=[];t=.2
    for i,c in enumerate(ch):
        D=4.6 if i<4 else 7
        for j,k in enumerate(c): ev.append((t+.05*j,D-.25,k,.62+.05*(j==4),T.CB if j<2 else T.BA if j<4 else T.AL))
        t+=D
    sw=lambda T_,lo,hi,per:[(q,lo+(hi-lo)*(.5-.5*np.cos(2*np.pi*q/per))) for q in np.arange(0,T_,.1)]
    if w in('all','2'): save('2 Tiefer Floetenchor SIGNATURE ohne Knackser',T.render(ev,34,vib=.3,air=.55,room=.42,size=.58,spread=.9,life=.7,vol=.6,curve=sw(34,.66,1,4.6)))
    if w in('all','3'): solo('3 Kontrabassfloete NEU',[(3.2,38,.7),(1.6,36,.7),(1.6,33,.7),(3.6,29,.8),(.6,0,0),(1.6,31,.7),(1.6,33,.75),(4.5,26,.85)],CB,vib=.3,size=.52)
    fl=[(.9,74,.6),(.3,76,.55),(.3,77,.6),(.3,79,.65),(1.3,81,.8),(.3,79,.65),(.3,77,.6),(.6,76,.55),(1.6,69,.5),(.45,0,0),(.6,72,.55),(.3,74,.6),(.3,76,.65),(1.,77,.75),(.3,76,.65),(.3,74,.6),(.3,72,.55),(1.2,70,.6),(.3,69,.5),(.3,67,.5),(2.8,69,.5)]
    if w in('all','4'): solo('4 Querfloete NEU',fl,FL,vib=.65,vibhz=5.1)
    if w in('all','5'):
        solo('5a Englischhorn - die tiefere Oboe',[(1.5,57,.6),(.5,60,.6),(.5,62,.65),(2.,64,.75),(.5,62,.65),(1.,60,.6),(2.,55,.6),(.5,0,0),(1.,57,.6),(.5,60,.65),(.5,64,.75),(1.8,67,.85),(.6,65,.7),(.6,64,.65),(.6,60,.6),(3.,57,.55)],CO,vib=.5)
        solo('5b Heckelphon - eine Oktave unter der Oboe',[(1.8,50,.65),(.6,53,.65),(.6,55,.7),(2.2,57,.8),(.6,55,.7),(1.2,53,.65),(2.2,48,.65),(.5,0,0),(1.2,46,.65),(.6,48,.7),(.6,50,.7),(1.8,53,.8),(.8,52,.65),(.8,48,.6),(3.2,45,.6)],HE,vib=.45)
        solo('5c Fagott - das tiefste',[(1.4,43,.65),(.5,46,.65),(.5,50,.7),(2.,53,.8),(.5,50,.65),(1.,48,.65),(2.,41,.7),(.5,0,0),(1.,43,.65),(.5,45,.7),(.5,46,.7),(1.6,50,.8),(.7,46,.65),(.7,41,.65),(3.2,38,.7)],FA,vib=.35)
    if w in('all','6'):
        # five parts, each one player who binds his line and keeps a common note; low ones the first engine, above them the new one
        prog=[(26,38,50,57,65),(34,41,50,58,62),(29,41,48,57,60),(24,36,52,55,64),(26,38,50,57,65)];Ds=[4.8,4.8,4.8,4.8,7.5];N=36*48000;mixd=np.zeros((N,2))
        for j,(ins,eng,g,p) in enumerate(((T.CB,T,.75,0),(T.CB,T,.6,-.25),(T.BA,T,.55,.3),(BA,Q,.5,-.5),(AL,Q,.42,.5))):
            ev=[];t=.2+.03*j;i=0
            while i<5:
                k=prog[i][j];d=Ds[i];n=i
                while n<4 and prog[n+1][j]==k: n+=1;d+=Ds[n]
                ev.append((t+rnd.uniform(0,.05),d+(.06 if n<4 else -.25),k,.62));t+=d;i=n+1
            x=pad(eng.render(ev,35.5,inst=ins,mono=1,vib=.25,air=.55,room=.4,size=.56,life=.7 if eng is T else .5,vol=.6,curve=sw(36,.68,1,4.8+.13*j)),N);mixd+=x/x.std()*.05*g*np.array([1-p,1+p])
        a=solo(None,[(1.2,53,.6),(.6,55,.6),(.6,57,.65),(1.2,58,.75),(1.2,57,.65),(2.4,60,.75),(1.2,57,.6),(1.2,53,.6),(2.6,55,.6)],HE,t0=5,tail=6,room=.38,size=.56);b=solo(None,[(1.2,76,.6),(.6,79,.65),(.6,77,.6),(1.2,76,.6),(1.2,72,.55),(.4,0,0),(1.2,74,.65),(1.2,77,.75),(4.6,81,.7)],FL,t0=17,tail=5,room=.4,size=.56,vib=.6)
        mixd+=pad(a,N)/a.std()*.042*np.array([.75,1.25])+pad(b,N)/b.std()*.036*np.array([1.2,.8]);save('6 Alle zusammen NEU',mixd)
    if w in('all','7'):
        sys.path.insert(0,'/home/claude/ref');from tracks import get
        W='/home/claude/ref/vsco/Woodwinds/';out=[]
        for f,i,k,v in(('Flute/susvib/LDFlute_susvib_C3_v1_1.wav',FL,60,.85),('Flute/susvib/LDFlute_susvib_A3_v1_1.wav',FL,69,.85),('Oboe/Vib/Oboe_Vib_D4_v1_Main.wav',OB,74,.6),('Bassoon/vib/PSBassoon_G1_v2_1.wav',FA,43,.85)):
            x=get(W+f);on=np.argmax(abs(x)>.02);x=x[max(0,on-3000):][:134400].copy();x[-19200:]*=np.linspace(1,0,19200);y=Q.render([(.06,2.4,k,v)],3.4,inst=i,vib=.7,room=.14,size=.25)
            out+=[np.stack([x,x],1)/x.std()*.1,np.zeros((12000,2)),y/y[:120000].std()*.1,np.zeros((14400,2))]
        save('7 Vergleich erst echt dann NEU',np.concatenate(out))
