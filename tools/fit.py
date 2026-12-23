from w import *
import glob,json,sys
from an import load,f0of
R='/home/claude/ref/vsco/Woodwinds/'
def spec(x,f,H):
    n=len(x);S=np.abs(np.fft.rfft(x*np.blackman(n),4*n))**2;fr=np.fft.rfftfreq(4*n,1/48000);h=[];z=[]
    for k in range(1,H+1):
        w=max(.02*f*k**.5,8);h.append(S[(fr>k*f-w)&(fr<k*f+w)].sum()+1e-20);z.append(S[(fr>(k+.3)*f)&(fr<(k+.7)*f)].sum()/.4+1e-20)
    h=np.array(h);r=h.sum();return 10*np.log10(h/r),10*np.log10(np.array(z)/r)
def target(files,H):
    A=[];Z=[];fs=[]
    for p in files:
        sr,x=load(p)
        if sr!=48000:
            from scipy.signal import resample_poly;x=resample_poly(x,48000,sr)
        e=np.abs(x);on=np.argmax(e>.1);s=x[on+24000:on+24000+48000];f=f0of(s,48000);h,z=spec(s,f,H);A.append(np.maximum(h,-60));Z.append(np.maximum(z,-68));fs.append(f)
    return np.mean(fs),np.mean(A,0),np.mean(Z,0)
F0=R+'Flute/';O=R+'Oboe/'
T={'flute':(0,[(['susNV/*C3_v1*','susNV/*E3_v1*'],.45),(['susNV/*C3_v3*','susNV/*E3_v3*','susvib/*C3_v1*'],.95),(['susNV/*A3_v1*','susNV/*C4_v1*'],.45),(['susNV/*A3_v3*','susvib/*A3*','susvib/*C4*'],.95),(['susNV/*E4_v1*','susNV/*A4_v1*'],.45),(['susNV/*E4_v3*','susNV/*A4_v3*'],.95)],F0),
   'oboe':(1,[(['Sus/*D3_v1*','Sus/*F3_v1*'],.6),(['Sus/*D3_v3*','Sus/*F3_v3*'],.95),(['Sus/*A#3_v1*','Sus/*D4_v1*'],.6),(['Sus/*A#3_v3*','Sus/*D4_v3*'],.95),(['Sus/*D5_v1*'],.6),(['Sus/*D5_v3*'],.95)],O)}
#        JETR JETG OFF DRIVE LOSS REFL TURB AIR AIRHZ RAD F1 G1 F2 G2 LEVEL
S={'flute':([.43,3.4,.6,.25,4.2,.84,.15,.1,2000,1.5,660,4,2000,6,.6,1],[.36,.7,0,.15,2,.6,.01,.0,900,0,300,-8,1500,-12,0,1],[.53,6,2.5,1.1,20,.97,.5,1,6000,2,1300,10,4500,10,4,1]),
   'oboe':([.13,.3,.08,.6,6,.93,.05,.03,2500,.5,1100,4,3000,3,.4,1],[.05,.12,-.15,0,2,.75,0,0,900,-.7,700,-6,2200,-14,0,1],[.45,.6,.35,1,30,.985,.3,.4,6000,3,1700,14,4500,12,1,1])}
if __name__=='__main__':
    nm=sys.argv[1];reed,G,base=T[nm];H=10;tg=[]
    for pats,br in G:
        fs=[f for q in pats for f in glob.glob(base+q.replace('#','[#]'))];f,h,z=target(fs,H);tg.append((f,br,h,z));print(f'{f:.0f} {br} H',h.round(),'N',z.round())
    x0,lo,hi=map(np.array,S[nm]);sc=np.array([0,0,0,0,1,0,0,0,1,0,1,0,1,0,0,0],bool)
    enc=lambda k:np.where(sc,(np.log(k)-np.log(lo.clip(1e-9)))/(np.log(hi)-np.log(lo.clip(1e-9))+1e-9),(k-lo)/(hi-lo+1e-9))
    dec=lambda u:np.where(sc,np.exp(np.log(lo.clip(1e-9))+u*(np.log(hi)-np.log(lo.clip(1e-9)))),lo+u*(hi-lo))
    wt=np.array([1,1,1,1,.8,.7,.6,.5,.4,.3])
    def cost(u,full=False):
        k=dec(u.clip(0,1)).tolist();c=0;rows=[]
        for f,br,h,z in tg:
            x,ct,co=note(k,reed,f,br,.75,1);s=x[16000:]
            if not np.isfinite(x).all() or abs(s).max()<.02: c+=60;continue
            a,b=spec(s*1.0,f,H);d=(wt*np.abs(np.maximum(a,-60)-h)).sum()/wt.sum();e=np.maximum(b,-68)-z;e=(wt*np.where(e>0,1.3*e,-e)).sum()/wt.sum()
            c+=d+.45*e+max(0,abs(ct)-4)*.3+30*abs(co-1.0)
            rows.append((f,br,ct,co,a.round(),b.round()))
        return (c/len(tg),rows) if full else c/len(tg)
    rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
    m=enc(x0);n=len(m);lam=18;mu=6;W=np.log(mu+.5)-np.log(np.arange(1,mu+1));W/=W.sum();C_=np.ones(n)*.04;sg=1.;best=(1e9,m)
    for gen in range(int(sys.argv[3]) if len(sys.argv)>3 else 45):
        P=m+sg*np.sqrt(C_)*rng.standard_normal((lam,n));P=P.clip(0,1);cs=[cost(p) for p in P];o=np.argsort(cs)
        if cs[o[0]]<best[0]: best=(cs[o[0]],P[o[0]].copy())
        E=P[o[:mu]];C_=.75*C_+.25*(W[:,None]*(E-m)**2).sum(0)+2e-5;m=(W[:,None]*E).sum(0)
    c,rows=cost(best[1],True);k=dec(best[1]);print('cost',c);print(' '.join(f'{a}={b:.4g}' for a,b in zip(K,k)))
    for r in rows: print(f'{r[0]:.0f} {r[1]} ct{r[2]:.1f} c{r[3]:.3f} H',r[4],'N',r[5])
    json.dump(k.tolist(),open(f'{nm}_{sys.argv[2] if len(sys.argv)>2 else 1}.json','w'))
