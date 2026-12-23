import ctypes as C,numpy as np,sys
sys.path.insert(0,'/home/claude/ref')
E=C.CDLL('/home/claude/work/eng2.so');F=C.c_float;V=C.c_void_p;PF=C.POINTER(F)
E.mk.restype=V;E.del_=getattr(E,'del');E.del_.argtypes=[V];E.st.argtypes=[V,C.c_int,F];E.on.argtypes=[V,C.c_int,F,C.c_int];E.off.argtypes=[V,C.c_int,C.c_int];E.rn.argtypes=[V,PF,PF,C.c_int]
P=dict(inst=0,air=1,vib=2,vibhz=3,legato=4,keys=5,warm=6,life=7,spread=8,inhale=8,room=9,size=10,vol=11,slide=12,mono=13,expr=14,dyn=15)
FL,AL,BA,KA,CB,OB,CO,HE,FA=range(9)
def render(ev,secs,**s):
    """ev: (t,dur,key,vel[,inst]) ; expr curve via s['curve']=[(t,x)...]"""
    e=E.mk();cv=s.pop('curve',None);ln=s.pop('lean',None);E.lean.argtypes=[V,C.c_int,F]
    for k,x in s.items():E.st(e,P[k],x)
    q=[]
    for v in ev:
        t,d,k,ve=v[:4];i=v[4] if len(v)>4 else -1;q+=[(t,1,k,ve,i),(t+d,0,k,0,i)]
    q.sort(key=lambda a:(a[0],a[1]));N=int(secs*48000);B=64;out=np.zeros((N,2));l=(F*B)();r=(F*B)();j=0
    for p in range(0,N-B,B):
        while j<len(q) and q[j][0]*48000<=p:
            _,o,k,ve,i=q[j];(E.on(e,k,ve,i) if o else E.off(e,k,i));j+=1
        if cv: E.st(e,14,float(np.interp(p/48000,[c[0] for c in cv],[c[1] for c in cv])))
        if p==int((secs-4)*48000)//B*B: E.st(e,8,0.)
        if ln:
            for a,b,pts in ln:
                if a<=p/48000<b: E.lean(e,int(s['inst']),float(np.interp(p/48000,[c[0] for c in pts],[c[1] for c in pts])))
        E.rn(e,l,r,B);out[p:p+B,0]=l;out[p:p+B,1]=r
    E.del_(e);return out
