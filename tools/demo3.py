import demo_util;demo_util.O='/home/claude/work/out3/'
import os;os.makedirs(demo_util.O,exist_ok=True)
from demo2 import *
fl=[(.9,74,.6),(.3,76,.55),(.3,77,.6),(.3,79,.65),(1.3,81,.8),(.3,79,.65),(.3,77,.6),(.6,76,.55),(1.6,69,.5),(.6,0,0),(.6,72,.55),(.3,74,.6),(.3,76,.65),(1.,77,.75),(.3,76,.65),(.3,74,.6),(.3,72,.55),(1.2,70,.6),(.3,69,.5),(.3,67,.5),(2.8,69,.5)]
dn=lambda n,s,st=1.:[(d*st,k-s if k else 0,v) for d,k,v in n]
he=[(1.8,50,.65),(.6,53,.65),(.6,55,.7),(2.2,57,.8),(.6,55,.7),(1.2,53,.65),(2.2,48,.65),(.6,0,0),(1.2,46,.65),(.6,48,.7),(.6,50,.7),(1.8,53,.8),(.8,52,.65),(.8,48,.6),(3.2,45,.6)]
if __name__=='__main__':
    kw=dict(air=.55,inhale=.45)
    solo('1 Bassfloete lebendige Luft',bass,BA,**kw)
    solo('4a Melodie auf Altfloete',dn(fl,5,1.05),AL,vibhz=5.,**kw)
    solo('4b Melodie auf Bassfloete',dn(fl,12,1.12),BA,vibhz=4.8,**kw)
    solo('4c Melodie auf Kontraaltfloete - der Bariton',dn(fl,17,1.2),KA,vibhz=4.6,vib=.5,**kw)
    solo('5b Heckelphon ohne SLIDE',he,HE,vib=.45)
    solo('5b Heckelphon mit SLIDE',he,HE,vib=.45,slide=.55)
    solo('8 Bassfloete mit SLIDE',bass,BA,slide=.6,**kw)
    # like leaning on the Osmose: the next key pressed slowly, hesitating, back a little, then home
    t=[.4,3.2,7.0,11.2];ks=[50,57,53,45];ev=[(t[i],(t[i+1]-t[i]+.1) if i<3 else 4.2,ks[i],.7) for i in range(4)]
    ln=[(3.2,7.0,[(3.2,0),(3.9,.30),(4.5,.44),(4.9,.38),(5.7,1),(7,1)]),(7.0,11.2,[(7,0),(7.7,.5),(8.4,.5),(9.0,1),(12,1)]),(11.2,16,[(11.2,0),(12.0,.35),(12.5,.6),(13.3,1),(16,1)])]
    save('9 SLIDE mit Tastendruck wie Osmose',render_lean(ev,17.5,ln)) if 0 else save('9 SLIDE mit Tastendruck wie Osmose',Q.render(ev,17.5,inst=BA,mono=1,slide=.6,vib=.4,room=.3,size=.46,lean=ln,curve=[(0,.8),(3,.95),(5,.8),(6,1),(9,.85),(11,.95),(15,.7)],**kw))
