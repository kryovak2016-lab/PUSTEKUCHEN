#include "../dsp/tones.h"
#include <cstdio>
#include <thread>
using namespace pk;
static const float BR[4]={0,.333f,.667f,1.f};
static float T[NINST][73][4],V[NINST][73],R[NINST][73];
static float meas(Wind&v,int in,int key,float br,float&corr,int iters,float*rms){const float sr=96000,hz=mtof(key);float c=0;std::vector<float>b;
 int W=(int)(sr/hz*std::max(10.f,std::round(.1f*hz)));int N=(int)(sr*.55f)+W*3;b.resize(N);
 for(int it=0;it<=iters;++it){v.clear();v.rng.s=77;v.t=TONES[in];v.control(hz,br,0,corr,true);v.P=0;for(auto&x:b)x=v.tick();
  double pp=0,sum=0;int n=0;const int hop=std::max(1,(int)(2*sr/hz));for(int s=(int)(sr*.55f);s+W<=N;s+=hop){double re=0,im=0;for(int i=0;i<W;++i){double w=.5-.5*cos(TAU*i/W),p=2*M_PI*fmod((double)hz*(s+i)/sr,1.0);re+=w*b[s+i]*cos(p);im-=w*b[s+i]*sin(p);}double ph=atan2(im,re);if(n){double d=ph-pp;while(d>M_PI)d-=2*M_PI;while(d<-M_PI)d+=2*M_PI;sum+=d;}pp=ph;++n;}
  c=1200*log2(1+sum/(n-1)/(2*M_PI)/(hop/(double)sr)/hz);if(it<iters)corr*=std::pow(2.f,clampf(c,-150,150)/1200*.95f);}
 if(rms){/* loudness: ear-ish weighting: a 1-pole high-pass at 220 Hz and an air shelf */double e=0;float lp=0,a=Wind::a1p(220,sr);for(int i=(int)(sr*.5f);i<N;++i){lp+=a*(b[i]-lp);float h=b[i]-.75f*lp;e+=h*h;}*rms=std::sqrt(e/(N-sr*.5));}
 return c;}
int main(){auto job=[](int a){Wind v;v.init(96000);for(int in=a;in<NINST;in+=2){for(int k=0;k<73;++k){int key=24+k,kk=std::max(KEYLO[in],std::min(KEYHI[in],key));float w=0;for(int b=0;b<4;++b){float c=b?T[in][k][b-1]:1.f;if(kk!=key){T[in][k][b]=1;continue;}float r=meas(v,in,key,press(in,BR[b]),c,9,b==2?&V[in][k]:nullptr);T[in][k][b]=c;w=std::max(w,std::fabs(r));if(std::fabs(r)>3)printf("  %s key %d d%.2f %.1fc\n",INST[in],key,BR[b],r);}R[in][k]=w;}}};
 std::thread t1(job,0),t2(job,1);t1.join();t2.join();
 FILE*f=fopen("dsp/tuning.inc","w");fprintf(f,"/* made by tools: length factor per instrument, key 24..96, breath 0 1/3 2/3 1; and the level */\nstatic const float TUNE[NINST][73][4]={\n");
 for(int in=0;in<NINST;++in){int lo=KEYLO[in]-24,hi=KEYHI[in]-24;float worst=0;int wk=0,bad=0;for(int k=lo;k<=hi;++k){if(R[in][k]>worst){worst=R[in][k];wk=k+24;}bad+=R[in][k]>3;}
  printf("%-17s worst %.2f c at key %d, %d keys > 3c, level %.3f..%.3f corr %.3f..%.3f\n",INST[in],worst,wk,bad,V[in][lo],V[in][hi],T[in][lo][2],T[in][hi][2]);
  for(int k=0;k<73;++k){int q=std::max(lo,std::min(hi,k));if(q!=k){for(int b=0;b<4;++b)T[in][k][b]=T[in][q][b];V[in][k]=V[in][q];}}
  fprintf(f,"{");for(int k=0;k<73;++k)fprintf(f,"{%.5ff,%.5ff,%.5ff,%.5ff},",T[in][k][0],T[in][k][1],T[in][k][2],T[in][k][3]);fprintf(f,"},\n");}
 fprintf(f,"};\nstatic const float LOUD[NINST][73]={\n");for(int in=0;in<NINST;++in){fprintf(f,"{");for(int k=0;k<73;++k)fprintf(f,"%.4ff,",V[in][k]);fprintf(f,"},\n");}fprintf(f,"};\n");fclose(f);}
