from play2 import *
from scipy.signal import butter,sosfiltfilt
from an import f0of
for i,k0,k1 in((HE,50,57),(BA,55,50)):
  for sl in(0,.55):
    x=render([(.1,1.6,k0,.7),(1.6,1.6,k1,.7)],3.4,inst=i,mono=1,vib=0,life=.5,room=0,slide=sl).sum(1);o=[]
    for t in np.arange(1.5,2.5,.06):
        a=int(t*48000);s=x[a:a+2400];f=f0of(s,48000,90,330);h=sosfiltfilt(butter(3,2500,'high',fs=48000,output='sos'),x)[a:a+2400];o.append((round(float(69+12*np.log2(f/440)),1),int(20*np.log10(s.std())),int(20*np.log10(h.std()))))
    print(i,sl,o)
