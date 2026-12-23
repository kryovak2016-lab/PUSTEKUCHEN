#include "../dsp/engine.h"
using namespace pk;
extern "C"{
void* mk(){auto*e=new Engine;e->prepare(48000);return e;} void del(void*e){delete(Engine*)e;}
void st(void*e,int i,float x){auto&s=((Engine*)e)->s;switch(i){case 0:s.inst=(int)x;break;case 1:s.air=x;break;case 2:s.vib=x;break;case 3:s.vibHz=x;break;case 4:s.tongue=x;break;case 5:s.keys=x;break;case 6:s.warm=x;break;case 7:s.life=x;break;case 8:s.spread=x;break;case 9:s.room=x;break;case 10:s.size=x;break;case 11:s.volume=x;break;case 12:s.players=(int)x;break;case 13:s.mono=x>.5f;break;case 14:((Engine*)e)->expr=x;break;case 15:s.dyn=x;}}
void on(void*e,int k,float v,int in){((Engine*)e)->noteOn(k,v,in);} void off(void*e,int k,int in){((Engine*)e)->noteOff(k,in);}
void rn(void*e,float*l,float*r,int n){((Engine*)e)->render(l,r,n);}}
