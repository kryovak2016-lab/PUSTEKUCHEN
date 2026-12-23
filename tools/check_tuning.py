from cents import cents
from play import *
import time
from an import ana
# every key through the whole instrument: real pitch, without vibrato, dry
for i,n,lo,hi in((0,'flute',58,96),(1,'alto',53,86),(2,'bass',41,79),(3,'contra',24,67),(4,'oboe',57,91),(5,'cor',40,84)):
    w=[];lv=[];t9=[]
    for k in range(lo,hi+1,3):
        for ve in(.3,.9):
            x=render([(0.05,2.2,k,ve)],2.3,inst=i,vib=0,room=0,life=0,spread=0).sum(1);f=440*2**((k-69)/12)
            s=x[43200:105600];c=cents(s,f);w.append((abs(c),k,ve));e=np.sqrt(np.convolve(x**2,np.ones(1200)/1200,'same'));lv.append(20*np.log10(s.std()+1e-9));t9.append((np.argmax(e>.8*e[60000:].mean())/48-50,k))
    w.sort();print(n,'median %.2fc worst'%w[len(w)//2][0],[(round(float(a),1),k,v) for a,k,v in w[-3:]],'soft dB %.1f..%.1f loud %.1f..%.1f'%(min(lv[::2]),max(lv[::2]),min(lv[1::2]),max(lv[1::2])),'speak ms',[int(a) for a,_ in t9[1::2]])
t0=time.time();render([(0,9,k,.7) for k in(36,43,48,55,60,64,67,72)],10,inst=2);print('cpu 8 voices %.1f%%'%((time.time()-t0)*10))
