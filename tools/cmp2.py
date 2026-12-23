from tracks import *
from play2 import *
import time
for f,i,k,v in(('Flute/susNV/LDFlute_susNV_C3_v3_1.wav',FL,60,.8),('Flute/susvib/LDFlute_susvib_A3_v1_1.wav',FL,69,.8),('Flute/expvib/LDFlute_expvib_E4_v1_1.wav',FL,76,.8),('Oboe/Vib/Oboe_Vib_D3_v1_Main.wav',OB,62,.8),('Bassoon/vib/PSBassoon_G2_v1_1.wav',FA,55,.8)):
    y=render([(.2,3.7,k,v)],4,inst=i,vib=0. if 'susNV' in f else .6,room=.0,mono=1).sum(1);stats(y,440*2**((k-69)/12),'NEW '+f[-20:])
t=time.time();render([(0,9,k,.7) for k in(36,43,48,55,60,64,67,72)],10,inst=2,mono=0);print('cpu 8 voices %.1f%%'%((time.time()-t)*10))
