from tracks import *
import glob
W='/home/claude/ref/vsco/Woodwinds/Flute/'
# air between overtones over time: level, how much it moves, how fast, link to loudness, per register; and before the tone
def air(x,f,nm):
    ft,A,r=tracks(x,f,40);tot=10*np.log10((np.abs(A)**2).sum(0)+1e-12);on=np.argmax(tot>np.percentile(tot,95)-20);s=slice(on+80,min(len(tot)-40,on+700));o=[]
    for lo,hi in((300,1000),(1000,3000),(3000,8000)):
        b=butter(3,[lo,hi],'band',fs=SR,output='sos');y=sosfiltfilt(b,r);e=np.convolve(y**2,np.ones(1200)/1200,'same')[::HOP][:len(tot)];L=10*np.log10(e+1e-12);d=L[s]-tot[s].mean();w=np.convolve(d,np.ones(20)/20,'valid')
        F=np.abs(np.fft.rfft((d-d.mean())*np.hanning(len(d))))**2;fr=np.fft.rfftfreq(len(d),HOP/SR);c=np.corrcoef(d,tot[s])[0,1];cyc=0
        n=np.arange(len(y));ph=2*np.pi*np.cumsum(np.interp(n,np.arange(len(ft))*HOP,ft))/SR;q=y[s.start*HOP:s.stop*HOP]**2;p=ph[s.start*HOP:s.stop*HOP];cyc=2*abs((q*np.exp(-1j*p)).mean())/q.mean()
        pre=10*np.log10(np.mean(10**(L[max(0,on-16):max(1,on-4)]/10))+1e-12)-tot[s].mean();att=L[on:on+30].max()-tot[s].mean()
        o.append(f'{d.mean():4.0f}dB wob {w.std():.1f} <3Hz {100*F[(fr>.3)&(fr<3)].sum()/F[fr>.3].sum():.0f}% r{c:+.1f} cyc{cyc:.2f} pre{pre:4.0f} att{att:4.0f}')
    print(f'{nm:22s}',' | '.join(o))
if __name__=='__main__':
    for p in sorted(glob.glob(W+'susNV/*'))+sorted(glob.glob(W+'expvib/*'))[:6]:
        x=get(p);on=np.argmax(abs(x)>.03);x=x[max(0,on-9600):][:SR*4];import re;m=re.search(r'_([A-G]#?)(\d)_v',p);k={'C':0,'E':4,'A':9}[m[1]]+12*(int(m[2])+2);n=440*2**((k-69)/12);air(x,f0of(x[SR:SR*2],SR,n*.93,n*1.07),p[-18:-4])
    from play2 import *
    for i,k in((FL,60),(FL,72),(BA,45),(BA,57),(BA,69)):air(render([(.2,3.7,k,.7)],4,inst=i,vib=.0,room=0).sum(1),440*2**((k-69)/12),f'OURS {i} {k}')
