from play import *
from scipy.io import wavfile
import subprocess,os
from an import load
O='/home/claude/work/out/';os.makedirs(O,exist_ok=True)
def save(n,x,db=-3):
    x=x/np.abs(x).max()*10**(db/20);wavfile.write(O+n+'.wav',48000,(x*32767).astype('i2'))
    subprocess.run(['ffmpeg','-y','-v','quiet','-i',O+n+'.wav','-b:a','256k',O+n+'.mp3'])
    m=x.mean(1);S=np.abs(np.fft.rfft(m))**2;f=np.fft.rfftfreq(len(m),1/48000);d=np.abs(np.diff(m)).max()
    print(f'{n}: {len(x)/48000:.0f}s rms {20*np.log10(x.std()):.1f} >5k {10*np.log10(S[f>5000].sum()/S.sum()):.0f} dB >8k {10*np.log10(S[f>8000].sum()/S.sum()):.0f} maxstep {d:.3f}')
def line(t,notes,inst=-1,ov=.06):
    ev=[]
    for d,k,v in notes:
        if k: ev.append((t,d+(ov if v<1.5 else 0),k,v%1.5 if v>=1.5 else v,inst))
        t+=d
    return ev
def swell(T,lo=.62,hi=1.,per=4.):
    return [(t,lo+(hi-lo)*(.5-.5*np.cos(2*np.pi*t/per))) for t in np.arange(0,T,.1)]
# 1 bass flute alone
a=line(.3,[(1.8,50,.7),(.6,53,.7),(.6,52,.7),(2.4,45,.75),(.6,0,0),(1.2,48,.7),(.6,50,.75),(.6,53,.8),(3.0,55,.85),(.6,0,0),(1.2,57,.85),(.6,55,.8),(.6,53,.75),(1.2,52,.7),(1.2,48,.7),(3.6,50,.7)],BA)
save('1 Bassfloete solo',render(a,24,inst=BA,mono=1,vib=.55,air=.6,room=.32,size=.45,spread=0,curve=swell(24,.7,1,5.4)))
# 2 the deep choir
ch=[(38,45,53,57,60),(34,46,53,57,62),(31,43,50,58,62),(33,45,52,55,61),(26,38,50,57,65)];ev=[];t=.2
for i,c in enumerate(ch):
    D=4.6 if i<4 else 7
    for j,k in enumerate(c): ev.append((t+.05*j,D-.25,k,.62+.05*(j==4),CB if j<2 else BA if j<4 else AL))
    t+=D
save('2 Tiefer Floetenchor',render(ev,30,vib=.3,air=.55,room=.42,size=.58,spread=.9,life=.7,curve=swell(30,.66,1,4.6)))
# 3 contrabass alone, very low
a=line(.3,[(3.2,38,.8),(1.6,36,.8),(1.6,33,.8),(3.6,29,.85),(.5,0,0),(1.6,31,.8),(1.6,33,.8),(4.5,26,.9)],CB)
save('3 Kontrabassfloete ganz tief',render(a,21,inst=CB,mono=1,vib=.3,air=.6,room=.3,size=.5,spread=0))
# 4 flute
m=[(.9,74,.75),(.3,76,.7),(.3,77,.75),(.3,79,.8),(1.2,81,.85),(.3,79,.75),(.3,77,.7),(.6,76,.7),(1.5,69,.7),(.3,0,0),(.6,72,.7),(.3,74,.75),(.3,76,.8),(.9,77,.85),(.3,76,.8),(.3,74,.75),(.3,72,.7),(1.2,70,.75),(.3,69,.7),(.3,67,.7),(2.8,69,.7)]
save('4 Querfloete solo',render(line(.3,m,FL),17.5,inst=FL,mono=1,vib=.6,air=.5,room=.34,size=.48,spread=0,curve=swell(18,.72,1,4.2)))
# 5 oboe
m=[(1.5,69,.75),(.5,71,.7),(.5,72,.75),(.5,74,.8),(1.5,76,.85),(.5,74,.75),(1.,72,.75),(2.,71,.7),(.4,0,0),(1.,64,.7),(.5,69,.75),(.5,71,.8),(1.5,72,.85),(.5,71,.75),(.5,69,.7),(.5,68,.7),(3.2,69,.7)]
save('5 Oboe solo',render(line(.3,m,OB),20,inst=OB,mono=1,vib=.55,air=.4,warm=.6,room=.34,size=.48,spread=0,curve=swell(20,.72,1,4.8)))
# 6 all together
ev=[];t=.2;pr=[(26,38,50,57,65),(34,41,50,58,62),(29,41,48,57,60),(24,36,52,55,64),(26,38,50,57,65)]
for i,c in enumerate(pr):
    D=4.8 if i<4 else 7.5
    for j,k in enumerate(c): ev.append((t+.04*j,D-.2,k,.55,CB if j<2 else BA if j<4 else AL))
    t+=D
low=render(ev,34,vib=.25,air=.5,room=.4,size=.56,spread=.9,life=.7,curve=swell(34,.7,1,4.8))
ob=render(line(5.0,[(1.2,65,.7),(.6,67,.7),(.6,69,.75),(1.2,70,.8),(1.2,69,.7),(2.4,72,.75),(1.2,69,.7),(1.2,65,.7),(2.4,67,.75),(.4,0,0)],OB),34,inst=OB,mono=1,vib=.55,warm=.65,air=.4,room=.4,size=.56,spread=0)
fl=render(line(14.6,[(1.2,76,.75),(.6,79,.75),(.6,77,.7),(1.2,76,.75),(1.2,72,.7),(1.2,74,.8),(1.2,77,.85),(4.6,81,.85)],FL),34,inst=FL,mono=1,vib=.6,air=.5,room=.42,size=.56,spread=0)
g=lambda x,p:x*np.array([np.sqrt(1-p),np.sqrt(1+p)])
save('6 Alle zusammen',low*1.0+g(ob,.35)*.6+g(fl,-.3)*.6)
# 7 real, then computed: same notes
W='/home/claude/ref/vsco/Woodwinds/';out=[]
for f,i,k in(('Flute/susvib/LDFlute_susvib_C3_v1_1.wav',FL,60),('Flute/susvib/LDFlute_susvib_A3_v1_1.wav',FL,69),('Oboe/Vib/Oboe_Vib_D3_v1_Main.wav',OB,62),('Oboe/Vib/Oboe_Vib_D4_v1_Main.wav',OB,74)):
    sr,x=load(W+f);
    if sr!=48000:
        from scipy.signal import resample_poly;x=resample_poly(x,48000,sr)
    on=np.argmax(abs(x)>.02);x=x[max(0,on-1000):][:int(2.6*48000)];x=np.pad(x,(0,int(2.9*48000)-len(x)));x[110000:124400]*=np.linspace(1,0,14400);x[124400:]=0
    y=render([(.02,2.4,k,.85)],3.2,inst=i,vib=.7,room=.12,size=.25,spread=0,air=.4)
    out+=[np.stack([x,x],1)/x.std()*.1,y/y.std()*.1,np.zeros((14400,2))]
save('7 Vergleich erst echt dann berechnet',np.concatenate(out))
