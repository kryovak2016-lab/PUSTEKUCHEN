import numpy as np,sys
sys.path.insert(0,'/home/claude/ref');sys.path.insert(0,'/home/claude/work')
from an import load,f0of
from scipy.signal import resample_poly,butter,sosfiltfilt,firwin,fftconvolve
SR=48000;HOP=240
def get(p):
    sr,x=load(p);return resample_poly(x,SR,sr) if sr!=SR else x
def f0track(x,f):
    """follow f0 by phase of the strongest of the first partials"""
    n=np.arange(len(x));best=None
    for h in(1,2,3):
        w=firwin(4801 if f>150 else 9601,min(.18*f,40)/(SR/2));z=fftconvolve(x*np.exp(-2j*np.pi*f*h*n/SR),w,'same')
        e=np.abs(z).mean();
        if best is None or e>best[0]*1.4: best=(e,h,z)
    _,h,z=best;ph=np.unwrap(np.angle(z));d=np.gradient(ph)/(2*np.pi)*SR/h;return f+np.where(np.abs(z)>.05*np.abs(z).max(),d,0)
def tracks(x,f,H=30):
    H=min(H,int(20000/f));ft=f0track(x,f);ph=2*np.pi*np.cumsum(ft)/SR;bw=min(.32*f,45);w=firwin(int(3.3*SR/bw)|1,bw/(SR/2));A=[]
    r=x.copy()
    for k in range(1,H+1):
        z=2*fftconvolve(x*np.exp(-1j*k*ph),w,'same');A.append(z[::HOP]);r-=np.real(z*np.exp(1j*k*ph))
    return ft[::HOP],np.array(A),r
def stats(x,f,name):
    ft,A,r=tracks(x,f);a=20*np.log10(np.abs(A)+1e-7);tot=10*np.log10((np.abs(A)**2).sum(0)+1e-12);pk=np.percentile(tot,95);on=np.argmax(tot>pk-30);n=a.shape[1]
    s0=on+100;s1=min(n-30,s0+500);S=slice(s0,s1);b=butter(2,[.7,30],'band',fs=SR/HOP,output='sos')
    fl=sosfiltfilt(b,a[:,S],axis=1);ft_=sosfiltfilt(b,tot[S]);sl=(fl@ft_)/(ft_@ft_+1e-9);ind=(fl-np.outer(sl,ft_)).std(1);c=sosfiltfilt(b,1200*np.log2(ft[S]/np.median(ft[S])))
    # onset: ms after -30 dB until each partial reaches 6 dB under its sustain
    sus=np.median(a[:,s0:s0+100],1);od=[(np.argmax(a[k,max(0,on-20):s0+100]>sus[k]-6)-20)*5 for k in range(min(8,len(a)))]
    R=np.abs(np.fft.rfft(r[s0*HOP:s1*HOP]*np.hanning((s1-s0)*HOP)))**2;fr=np.fft.rfftfreq((s1-s0)*HOP,1/SR);X=np.abs(np.fft.rfft(x[s0*HOP:s1*HOP]*np.hanning((s1-s0)*HOP)))**2
    nb=[10*np.log10(R[(fr>=c0/1.19)&(fr<c0*1.19)].sum()/X.sum()+1e-12) for c0 in(125,250,500,1000,2000,4000,8000)]
    K=min(10,len(a));print(f"{name[:34]:34s} f{f:6.1f} level std {ft_.std():.2f} pitch std {c.std():.1f}c\n   slope",sl[:K].round(1),'\n   indep',ind[:K].round(1),'\n   onset',od,'\n   sus',(sus-10*np.log10((10**(sus/10)).sum()))[:16].round().astype(int),'\n   noise',np.round(nb).astype(int))
W='/home/claude/ref/vsco/Woodwinds/'
if __name__=='__main__':
    from play import *
    for f,i,k,v in(('Flute/susNV/LDFlute_susNV_C3_v3_1.wav',FL,60,.8),('Flute/susvib/LDFlute_susvib_A3_v1_1.wav',FL,69,.8),('Flute/expvib/LDFlute_expvib_E4_v1_1.wav',FL,76,.8),('Oboe/Vib/Oboe_Vib_D3_v1_Main.wav',OB,62,.8),('Bassoon/vib/PSBassoon_G2_v1_1.wav',5,55,.8)):
        x=get(W+f);on=np.argmax(abs(x)>.02);x=x[max(0,on-9600):][:SR*4];n=440*2**((k-69)/12);F0=f0of(x[SR:SR*2],SR,n*.92,n*1.08);stats(x,F0,'REAL '+f[-26:])
        y=render([(.2,3.7,k,v)],4,inst=i,vib=.6,room=0,spread=0).sum(1);stats(y,n,'OURS')
