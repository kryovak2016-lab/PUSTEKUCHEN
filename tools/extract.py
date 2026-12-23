from tracks import *
import glob,re
NN={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
K=48
def sus(p,key):
    x=get(p);on=np.argmax(abs(x)>.05);x=x[max(0,on-4800):][:SR*4];n=440*2**((key-69)/12);F0=f0of(x[SR:SR*2] if len(x)>2*SR else x[8000:],SR,n*.93,n*1.075)
    if abs(1200*np.log2(F0/n))>70: return None
    ft,A,r=tracks(x,F0,K);P=(np.abs(A)**2);tot=P.sum(0);on=np.argmax(tot>tot.max()*.02);s=slice(on+80,min(P.shape[1]-40,on+560))
    if s.stop-s.start<80: s=slice(on+20,P.shape[1]-10)
    lv=10*np.log10(P[:,s].mean(1)+1e-12);T=10*np.log10((10**(lv/10)).sum());lv-=T
    z=A[:,s];rel=z*np.exp(-1j*np.arange(1,len(A)+1)[:,None]*np.angle(z[0]));th=np.angle((rel/np.abs(rel).clip(1e-9)).mean(1))
    q=r[s.start*HOP:s.stop*HOP];R=np.abs(np.fft.rfft(q*np.hanning(len(q))))**2;X=np.abs(np.fft.rfft(x[s.start*HOP:s.stop*HOP]*np.hanning(len(q))))**2;fr=np.fft.rfftfreq(len(q),1/SR)
    nb=[10*np.log10(R[(fr>=c/2**.5)&(fr<c*2**.5)].sum()/X.sum()+1e-9) for c in(250,500,1000,2000,4000,8000)]
    l=np.full(K,-95.);l[:len(lv)]=np.maximum(lv,-95);t=np.zeros(K);t[:len(th)]=th;return l,t,np.array(nb)
W='/home/claude/ref/vsco/Woodwinds/'
SETS={'FLT':([('Flute/susNV/*_v1_*',0,0),('Flute/susNV/*_v[23]_*',1,0),('Flute/susvib/*',1,0)],12),'OBO':([('Oboe/Sus/*_v1_*',0,0),('Oboe/Vib/*_v1_*',0,0),('Oboe/Sus/*_v3_*',1,0),('Oboe/Vib/*_v3_*',1,0)],12),'BSN':([('Bassoon/sus/*_v1_*',0,0),('Bassoon/vib/*_v1_*',0,0),('Bassoon/sus/*_v2_*',1,0),('Bassoon/vib/*_v2_*',1,0)],12)}
if __name__=='__main__':
    out=open('/home/claude/pustekuchen/dsp/measured.inc','w');out.write('/* Measured, not sampled: level (dB) and phase of the overtones and the air in octave bands (250..8k), from\n   recordings of real instruments (VSCO 2 CE, CC0). Per anchor key: soft, loud. */\nstruct Anchor { int key; float lv[2][48]; float ph[48]; float air[2][6]; };\n')
    for nm,(gl,o) in SETS.items():
        D={}
        for g,dy,_ in gl:
            for p in sorted(glob.glob(W+g)):
                m=re.search(r'_([A-G]#?)(-?\d)_v',p);key=NN[m[1]]+12*(int(m[2])+2)
                r=None
                for off in(0,12,-12):
                    r=sus(p,key+off)
                    if r is not None: key+=off;break
                if r is None: print('skip',p[-30:]);continue
                D.setdefault(key,([],[]))[dy].append(r)
        rows=[]
        for k in sorted(D):
            a=[None,None]
            for d in(0,1):
                if D[k][d]: a[d]=(np.mean([r[0] for r in D[k][d]],0),D[k][d][0][1],np.mean([r[2] for r in D[k][d]],0))
            if a[0] is None: a[0]=(a[1][0]-np.minimum(np.arange(K)*.9,14),a[1][1],a[1][2]-3)
            if a[1] is None: a[1]=(a[0][0]+np.minimum(np.arange(K)*.9,14),a[0][1],a[0][2]+3)
            rows.append((k,a));print(nm,k,'soft',a[0][0][:9].round().astype(int),'loud',a[1][0][:9].round().astype(int),'air',a[1][2].round().astype(int))
        # smooth a little between neighbours so one odd recording does not stick out
        F=lambda v:','.join(f'{x:.1f}f' for x in v)
        out.write(f'static const Anchor {nm}[] = {{\n'+''.join(f'{{{k},{{{{{F(a[0][0])}}},{{{F(a[1][0])}}}}},{{{",".join(f"{x:.2f}f" for x in a[1][1])}}},{{{{{F(a[0][2])}}},{{{F(a[1][2])}}}}}}},\n' for k,a in rows)+f'}};\nstatic const int N{nm} = {len(rows)};\n')
    out.close()
