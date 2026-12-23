import sys,glob,os,numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
def load(p):
    try: sr,x=wavfile.read(p)
    except Exception:
        import subprocess; b=subprocess.run(['ffmpeg','-v','quiet','-i',p,'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout
        return 48000,np.frombuffer(b,'f4').reshape(-1,2).mean(1).astype(float)
    x=x.astype(float); 
    if x.ndim>1: x=x.mean(1)
    return sr,x/(np.abs(x).max()+1e-9)
def f0of(x,sr,lo=55,hi=2300):
    n=len(x);X=np.fft.rfft(x*np.hanning(n),2*n);ac=np.fft.irfft(np.abs(X)**2);a,b=int(sr/hi),int(sr/lo)
    r=ac[a:b]/ac[0];pk=[i for i in range(1,len(r)-1) if r[i]>r[i-1] and r[i]>=r[i+1] and r[i]>.85*r.max()]
    i=min(max(pk[0] if pk else int(r.argmax()),1),len(r)-2); d=(r[i-1]-r[i+1])/(2*(r[i-1]-2*r[i]+r[i+1])+1e-12); return sr/(a+i+d)
def ana(x,sr,f=None,H=12):
    e=np.convolve(x**2,np.ones(int(.02*sr))/int(.02*sr),'same')**.5; on=np.argmax(e>.05*e.max())
    pk=e.max(); t50=(np.argmax(e>.5*pk)-on)/sr; t90=(np.argmax(e>.85*pk)-on)/sr
    s=x[on+int(.5*sr):on+int(1.7*sr)]
    if len(s)<sr*.5: s=x[on:on+int(sr)]
    f=f or f0of(s,sr); n=len(s);S=np.abs(np.fft.rfft(s*np.blackman(n),4*n))**2; fr=np.fft.rfftfreq(4*n,1/sr)
    h=[];nz=[]
    for k in range(1,H+1):
        if k*f>sr*.45: break
        w=max(.02*f*k**.5,8); h.append(S[(fr>k*f-w)&(fr<k*f+w)].sum()); nz.append(S[(fr>(k+.3)*f)&(fr<(k+.7)*f)].sum()/.4)
    h=np.array(h);nz=np.array(nz);R=h.sum(); 
    # pitch / amp wobble
    fs=[];st=int(.04*sr)
    for i in range(0,len(s)-2*st,st): fs.append(f0of(s[i:i+2*st],sr,f*.8,f*1.25))
    c=1200*np.log2(np.array(fs)/np.median(fs)); am=e[on+int(.5*sr):on+int(1.7*sr)][::st]
    return dict(f=f,h=10*np.log10(h/R+1e-12),nz=10*np.log10(nz/R+1e-12),t50=t50,t90=t90,pj=c.std(),aj=20*np.log10(am+1e-9).std())
if __name__=='__main__':
    for p in sys.argv[1:]:
        sr,x=load(p);a=ana(x,sr)
        print(f"{os.path.basename(p)[:30]:30s} f{a['f']:7.1f} t50 {a['t50']*1e3:4.0f} t90 {a['t90']*1e3:4.0f} pj {a['pj']:4.1f}c aj {a['aj']:3.1f} H "+' '.join(f'{v:4.0f}' for v in a['h'])+'\n'+' '*62+'N '+' '.join(f'{v:4.0f}' for v in a['nz']))
