#include "../dsp/alive.h"
using namespace pk::alive;
extern "C"{void* mk(){auto*e=new Players;e->prepare(48000);return e;} void del(void*e){delete(Players*)e;}
void st(void*e,int i,float x){auto&p=*(Players*)e;auto&s=p.s;switch(i){case 0:s.inst=(int)x;break;case 1:s.air=x;break;case 2:s.vib=x;break;case 3:s.vibHz=x;break;case 4:s.legato=x;break;case 6:s.warm=x;break;case 7:s.life=x;break;case 8:s.inhale=x;break;case 9:s.room=x;break;case 10:s.size=x;break;case 12:s.slide=x;break;case 11:s.volume=x;break;case 13:s.mono=x>.5f;break;case 14:p.expr=x;}}
void on(void*e,int k,float v,int in){((Players*)e)->noteOn(k,v,in);} void off(void*e,int k,int in){((Players*)e)->noteOff(k,in);}
void lean(void*e,int in,float x){((Players*)e)->lean(in,x);}
void rn(void*e,float*l,float*r,int n){((Players*)e)->render(l,r,n);}}
