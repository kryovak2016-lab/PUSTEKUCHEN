from play2 import *
from cents import cents
for i,n,lo,hi in((0,'Fl',60,93),(1,'Alt',55,86),(2,'Bass',48,81),(3,'KAlt',43,77),(4,'KBass',26,60),(5,'Ob',58,89),(6,'EH',52,81),(7,'Heck',46,74),(8,'Fg',36,69)):
    c=[cents(render([(.05,2.4,k,v)],2.4,inst=i,vib=0,life=0,room=0).sum(1)[48000:110000],440*2**((k-69)/12)) for k in range(lo,hi+1,4) for v in(.3,.9)]
    print(n,'max %.2f cent'%max(map(abs,c)))
