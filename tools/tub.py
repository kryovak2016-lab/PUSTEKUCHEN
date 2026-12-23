from tracks import *
import play as T
o=open('/home/claude/pustekuchen/dsp/tube.inc','w');o.write('/* the colour of the first (tube) engine, low flutes: per key soft, loud (computed) */\n')
for nm,inst,keys in(('TBA',T.BA,(43,48,53,58,64,70,76)),('TCB',T.CB,(26,31,36,41,46,52,58,64))):
    L=[]
    for k in keys:
        R=[]
        for v in(.35,.95):
            y=T.render([(.05,3.2,k,v)],3.2,inst=inst,vib=0,room=0,life=0,spread=0).sum(1)[SR:];f,A,r=tracks(y,440*2**((k-69)/12),48);l=10*np.log10((np.abs(A[:,60:-60])**2).mean(1)+1e-12);l-=10*np.log10((10**(l/10)).sum());z=np.full(48,-95.);z[:len(l)]=np.maximum(l,-95);R.append(z)
        th=np.angle((A*np.exp(-1j*np.arange(1,len(A)+1)[:,None]*np.angle(A[0])))[:,60:-60].mean(1));t=np.zeros(48);t[:len(th)]=th
        L.append((k,R,t));print(nm,k,R[1][:10].round().astype(int))
    F=lambda v:','.join(f'{x:.1f}f' for x in v)
    o.write(f'static const Anchor {nm}[] = {{\n'+''.join(f'{{{k},{{{{{F(R[0])}}},{{{F(R[1])}}}}},{{{",".join(f"{x:.2f}f" for x in t)}}},{{{{0}},{{0}}}}}},\n' for k,R,t in L)+f'}};\nstatic const int N{nm} = {len(L)};\n')
o.close()
