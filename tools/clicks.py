import numpy as np,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
for p in sys.argv[1:]:
    sr,x=wavfile.read(p);x=x.astype(float)/32768;s=butter(4,9000,'high',fs=sr,output='sos');y=sosfilt(s,x.sum(1));e=np.abs(y);W=2400
    n=len(e)//W;b=e[:n*W].reshape(n,W);m=np.median(b,1);k=b.max(1);med=np.array([np.median(m[max(0,i-6):i+7]) for i in range(n)]);r=k/(med+2e-6)
    i=[q for q in np.argsort(r)[::-1][:12] if r[q]>9];print(p[-34:],[(round(q*W/sr,2),round(float(r[q]),0),'%.4f'%k[q]) for q in sorted(i)])
