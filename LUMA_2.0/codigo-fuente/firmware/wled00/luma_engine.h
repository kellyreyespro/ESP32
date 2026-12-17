#pragma once
#include <vector>
#include <string>
#include <cmath>
#include <algorithm>
namespace Luma {
using Frame=std::vector<uint32_t>;
inline double clamp(double v,double a=0,double b=1){return std::max(a,std::min(b,v));}
inline uint32_t mix(uint32_t a,uint32_t b,double t){t=clamp(t);uint32_t c=0;for(int s=0;s<=16;s+=8)c|=uint32_t(std::floor(((a>>s)&255)+(((b>>s)&255)-double((a>>s)&255))*t+.5))<<s;return c;}
inline uint32_t dim(uint32_t a,double f){return mix(0,a,f);}
inline uint32_t hue(double h){h=(h-std::floor(h))*6;double x=1-std::abs(std::fmod(h,2)-1);double c[6][3]={{1,x,0},{x,1,0},{0,1,x},{0,x,1},{x,0,1},{1,0,x}};auto p=c[int(h)%6];return (int(p[0]*255+.5)<<16)|(int(p[1]*255+.5)<<8)|int(p[2]*255+.5);}
struct Mapping {int total=150,first=1,visible=150;bool reverse=false;std::vector<int> overrides;int layer(int id)const {if(id<first||id>=first+visible)return 0;if(id<int(overrides.size())&&overrides[id]>0)return overrides[id];return std::min(43,int(std::floor((reverse?first+visible-1-id:id-first)*43.0/visible))+1);}};
struct Step {std::string type="rise";bool led=false;int from=1,to=43,width=20,cycles=1,level=100;double time=4;uint32_t color=0xffe1a0,color2=0x75a8ff;Frame snapshot;};
struct Scene {std::string id,name;bool paint=false,parallel=false,loop=true,finishOff=false;int repeat=0,bri=5;std::vector<Step> steps;Frame pixels;};
inline void apply(Frame&p,const Step&s,double f,const Mapping&m){
  if(s.type=="snapshot"){for(int j=0;j<m.total;j++)p[j]=m.layer(j+1)?mix(p[j],dim(j<int(s.snapshot.size())?s.snapshot[j]:0,s.level/100.0),f):0;return;}
  const double pi=3.14159265358979323846,phase=f*s.cycles,q=f==1?1:phase-std::floor(phase);int n=std::abs(s.to-s.from)+1,d=s.to>=s.from?1:-1;auto old=p;auto co=dim(s.color,s.level/100.0),co2=dim(s.color2,s.level/100.0);
  for(int i=0;i<n;i++){double pos=n==1?0:i/double(n-1);uint32_t v=co;auto t=s.type;
    if(t=="hold")continue;
    if(t=="rise"||t=="fall"){if(i>=std::floor(f*n))continue;if(t=="fall")v=0;}
    else if(t=="off")v=0;
    else if(t=="travel"||t=="bounce"){double head=(t=="bounce"?1-std::abs(2*q-1):q)*(n-1);v=std::abs(i-head)<std::max(1,int(std::floor(n*s.width/100.0+.5)))/2.0?co:0;}
    else if(t=="pulse")v=dim(co,(1-std::cos(2*pi*phase))/2);
    else if(t=="rainbow")v=dim(hue(pos-q),s.level/100.0);
    else if(t=="gradient")v=mix(co,co2,pos);
    else if(t=="blink")v=phase-std::floor(phase)<.5?co:0;
    else if(t=="twinkle"){double seed=std::sin((i+1)*127.1+std::floor(phase*16)*311.7)*43758.5453;v=seed-std::floor(seed)<s.width/100.0?co:co2;}
    else if(t=="wave")v=mix(co,co2,(1+std::sin(2*pi*(pos-q)))/2);
    else if(t=="aurora")v=dim(mix(co,co2,(1+std::sin(2*pi*(pos*1.4-q)+.5*std::sin(2*pi*q)))/2),.65+.35*std::pow(std::cos(2*pi*(pos-q)),2));
    else if(t=="fire")v=dim(mix(co,co2,pos),.65+.25*std::sin(2*pi*(pos*3-q))+.10*std::cos(2*pi*(pos*7+q*2)));
    else if(t=="sunset")v=mix(co,co2,clamp(pos*.65+q*.35));
    else if(t=="sparkle")v=mix(dim(co2,.12),co,std::pow((1+std::cos(2*pi*(phase+std::sin(i*12.9898)*4)))/2,5));
    else if(t=="center"){if(std::abs(pos-.5)>f*.5)continue;}
    else if(t=="edges"){if(std::min(pos,1-pos)>f*.5)continue;}
    else if(t=="breathecolor")v=mix(co,co2,(1-std::cos(2*pi*phase))/2);
    else if(t=="comettail"){double dist=q*(1+s.width/100.0)-pos;v=dist>=0&&dist<=s.width/100.0?dim(co,1-dist/(s.width/100.0)):0;}
    int target=s.from+i*d;for(int j=1;j<=m.total;j++)if(m.layer(j)&&(s.led?j==target:m.layer(j)==target))p[j-1]=(t=="fade"||t=="fadeoff")?mix(old[j-1],t=="fade"?co:0,f):v;
  }
}
class Engine {public:Mapping map;Scene scene;Frame frame;std::vector<Frame>bases;double duration=0;bool running=false,paused=false;double elapsed=0;
 void load(const Scene&s){scene=s;frame.assign(map.total,0);bases.clear();duration=0;Frame base=frame;for(auto &st:s.steps){bases.push_back(base);apply(base,st,1,map);duration=s.parallel?std::max(duration,st.time):duration+st.time;}if(s.paint){frame=s.pixels;frame.resize(map.total);for(int j=0;j<map.total;j++)if(!map.layer(j+1))frame[j]=0;}running=!s.paint;paused=false;elapsed=0;}
 void render(double time){if(scene.paint||paused||!running)return;elapsed=time;double max=scene.loop?(scene.repeat?duration*scene.repeat:1e15):duration;bool end=time>=max;double t=end?duration:(scene.loop&&duration>0?std::fmod(time,duration):time);frame.assign(map.total,0);if(scene.parallel){for(auto&s:scene.steps){bool repeat=s.type=="blink"||s.type=="pulse"||s.type=="travel"||s.type=="bounce"||s.type=="rainbow";double f=repeat&&scene.loop?std::fmod(t,s.time)/s.time:clamp(t/s.time);apply(frame,s,f,map);}}else{double off=0;for(size_t i=0;i<scene.steps.size();i++){auto&s=scene.steps[i];if(t<off+s.time||i+1==scene.steps.size()){frame=bases[i];apply(frame,s,clamp((t-off)/s.time),map);break;}off+=s.time;}}if(end){running=false;if(scene.finishOff)std::fill(frame.begin(),frame.end(),0);}}
};
}
