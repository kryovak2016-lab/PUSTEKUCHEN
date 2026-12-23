import ctypes as C,numpy as np,sys
sys.path.insert(0,'/home/claude/ref')
from an import ana
L=C.CDLL('./lib.so');F=C.c_float;L.note.restype=F
L.note.argtypes=[C.POINTER(F),C.c_int,F,F,F,F,C.POINTER(F),C.c_int,C.POINTER(F)]
def note(k,reed,hz,br,secs=1.6,it=0,corr=1.,emb=0):
    a=(F*len(k))(*k);o=(F*int(secs*48000+4))();c=F(corr)
    ct=L.note(a,reed,hz,br,emb,secs,o,it,C.byref(c));return np.frombuffer(o,'f4')[:int(secs*48000)].astype(float).copy(),ct,c.value
K='JETR JETG OFF DRIVE LOSS REFL TURB AIR AIRHZ RAD F1 G1 F2 G2 BLOW END LEVEL'.split()
