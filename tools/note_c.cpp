#include "../dsp/wind.h"
using namespace pk;
/* render at 96k -> crude 2:1; returns cents error of fundamental via demod */
extern "C" float note(const float *k,int reed,float hz,float br,float emb,float secs,float *out,int iters,float *corr){
  const float sr=96000;Wind v;v.init(sr);std::copy(k,k+NK,v.t.k);v.t.reed=reed;float cents=0;
  int N=(int)(secs*sr);std::vector<float> b(N);
  for(int it=0;it<=iters;++it){v.clear();v.rng.s=0x1234567;v.control(hz,br,emb,*corr,true);v.P=0;
    for(int i=0;i<N;++i)b[i]=v.tick();
    /* demod: phase slope over the last 55 % */
    int a=(int)(N*.45),W=(int)(sr/hz*std::max(8.f,std::round(.08f*hz)));const int hop=std::max(1,(int)(2*sr/hz));double pp=0,ph0=0;int cnt=0;double sum=0;
    for(int s=a;s+W<=N;s+=hop){double re=0,im=0;for(int i=0;i<W;++i){double w=.5-.5*cos(TAU*i/W);double p=2*M_PI*fmod((double)hz*(s+i)/sr,1.0);re+=w*b[s+i]*cos(p);im-=w*b[s+i]*sin(p);}
      double ph=atan2(im,re);if(cnt){double d=ph-pp;while(d>M_PI)d-=2*M_PI;while(d<-M_PI)d+=2*M_PI;sum+=d;}pp=ph;++cnt;}
    double df=cnt>1?sum/(cnt-1)/(2*M_PI)/(hop/(double)sr):0;cents=1200*log2(std::max(.5,1+df/hz));
    if(it<iters)*corr*=std::pow(2.f,cents/1200*.9f);
  }
  if(out)for(int i=0;i+1<N;i+=2)out[i/2]=.5f*(b[i]+b[i+1]);
  return cents;}
