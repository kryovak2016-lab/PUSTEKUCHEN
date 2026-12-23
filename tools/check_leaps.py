from cents import cents
from play import *
from an import ana,load,f0of
from fit import spec
import random
random.seed(3)
# bound leaps, every instrument: does each new note land on pitch, how fast, any click
for i,n,lo,hi in((0,'flute',60,90),(1,'alto',55,84),(2,'bass',43,76),(3,'contra',26,62),(4,'oboe',58,88),(5,'cor',44,80)):
    bad=[];st=[];k=(lo+hi)//2;ks=[]
    for _ in range(40):
        ks.append(k);k=random.choice([q for q in(k+d for d in(-12,-7,-5,-4,-3,-2,-1,1,2,3,4,5,7,12)) if lo<=q<=hi])
    D=.8;x=render([(.05+D*j,D+.05,k,random.choice([.4,.65,.9])) for j,k in enumerate(ks)],D*40+.5,inst=i,mono=1,vib=0,life=0,room=0,spread=0).sum(1)
    for j,k in enumerate(ks):
        f=440*2**((k-69)/12);a=int((.05+D*j+.42)*48000);s=x[a:a+16000];h,_=spec(s,f,6);c=cents(s,f)
        hs=np.abs(np.fft.rfft(s*np.hanning(16000)))**2;fr=np.fft.rfftfreq(16000,1/48000);on=sum(hs[abs(fr-f*m)<9].sum() for m in range(1,15))/hs.sum()
        if abs(c)>4 or on<.9 or h[0]<-15: bad.append((ks[j-1] if j else 0,k,round(float(c),1),round(float(on),2),h[:3].round()))
    print(n,'bad',len(bad),bad[:6])
W='/home/claude/ref/vsco/Woodwinds/'
for f,i,k in(('Flute/susvib/LDFlute_susvib_C3_v1_1.wav',FL,60),('Flute/susvib/LDFlute_susvib_A3_v1_1.wav',FL,69),('Flute/susNV/LDFlute_susNV_A3_v1_1.wav',FL,69),('Oboe/Vib/Oboe_Vib_D3_v1_Main.wav',OB,62),('Oboe/Vib/Oboe_Vib_D4_v1_Main.wav',OB,74)):
    sr,x=load(W+f);from scipy.signal import resample_poly;x=resample_poly(x,48000,sr) if sr!=48000 else x;on=np.argmax(abs(x)>.05);r=x[on+24000:on+72000];h,z=spec(r,f0of(r,sr),14)
    y=render([(.02,2.4,k,.85 if 'vib' in f.lower() else .5)],2.5,inst=i,vib=0,room=0,spread=0,air=.4).sum(1)[30000:78000];a,b=spec(y,440*2**((k-69)/12),14)
    print(f[-24:],'\n real',h.round().astype(int),z.round().astype(int),'\n ours',a.round().astype(int),b.round().astype(int))
