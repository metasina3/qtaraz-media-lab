#define main scene_main
#include "scene.cpp"
#undef main
map<string,vector<RGB>> photos;
struct Mask{
 int w=0,h=0;vector<unsigned char> m;
 Mask(string name){ifstream f("tmp/"+name+".msk",ios::binary);f>>w>>h;f.get();m.resize(w*h);f.read((char*)m.data(),m.size());assert(f);}
};
void blend(RGB& b,V col,float weight){float k=1-weight;b=rgb({k*b.r+col.x*weight,k*b.g+col.y*weight,k*b.b+col.z*weight});}
void label(const Mask& m,int cx,int cy,V col,float alpha=1){
 for(int i=0;i<m.h;i++)for(int j=0;j<m.w;j++)if(auto k=m.m[i*m.w+j])blend(buf[cy+i-m.h/2][cx+j-m.w/2],col,k*(alpha/255));}
void rect(int x,int y,int w,int h,V col,float alpha=1){
 for(int i=y;i<y+h;i++)for(int j=x;j<x+w;j++)blend(buf[i][j],col,alpha);}
struct Cue{int t;vector<Mask> m;};
void still(string name,float u,float z0,float z1,float x0,float x1,float centery=.5,int start=0,int finish=H){
 auto& src=photos[name];int w=name[0]=='A'?1283:1720;
 if(src.empty()){src.resize(w*2304);ifstream f("tmp/"+name+".raw",ios::binary);f.read((char*)src.data(),src.size()*3);assert(f);}
 float t=u*.54f+ease(u)*.46f,scale=1.18f/(z0+(z1-z0)*t);
 float X=clamp(w*(x0+t*(x1-x0))-scale*540.f,0.f,w-scale*1080-1);
 float Y=clamp(2304*(centery+.026f*(t-.5f))-scale*960,0.f,2303-scale*1920);
 if(finish<H&&name=="B1")Y=2304*.548f-scale*finish*.5f;
 for(int y=start;y<finish;y++){
 float v=Y+y*scale;int r=int(v);float a=v-r;
 RGB *s=src.data()+r*w;
 for(int x=0;x<W;x++){
 float h=X+x*scale;int j=int(h);float b=h-j;
 auto P=[&](int i){auto p=s[i];return V{float(p.r),float(p.g),float(p.b)};};
 V C=(P(j)*(1-b)+P(j+1)*b)*(1-a)+(P(j+w)*(1-b)+P(j+w+1)*b)*a;
 buf[y][x]=rgb(C);
 }}}
void shots(int id,float t,bool cover){
 if(id==1){
 if(cover)still("A1",.5,1.05,1.05,.5,.5);
 else if(t<1.5)still("A0",t/1.5,1.02,1.16,.5,.48,.54);
 else if(t<3.5)still("A1",(t-1.5)/2,1.11,1.015,.49,.5);
 else if(t<5.5)still("C0",(t-3.5)/2,1.01,1.14,.42,.49,.55);
 else if(t<7)still("A0",(t-5.5)/1.5,1.33,1.17,.54,.48,.46);
 else if(t<10.5)still("C1",(t-7)/3.5,1.13,1.02,.57,.45);
 else if(t<14)still("A2",(t-10.5)/3.5,1.05,1.19,.47,.54,.56);
 else if(t<18){float u=(t-14)/4;int r=round(930-184*ease(u*4));still("C1",u,1.01,1.12,.49,.58,.60,0,r);still("A2",u,1.17,1.02,.54,.5,.49,r,H);rect(0,r-3,1080,6,white);}
 else still("A3",(t-18)/6,1.04,1.20,.5,.54,.47);
 }else if(id==2){
 if(t<1.25||cover)still("B0",cover?.45:t/1.25,1.01,1.14,.54,.55,.49);
 else if(t<2.5)still("B1",(t-1.25)/1.25,1.17,1.02,.49,.49,.54);
 else if(t<4.5)still("B2",(t-2.5)/2,1,1.15,.51,.56);
 else if(t<6.5||t>=15.25&&t<17.5){
 float u=t<6.5?(t-4.5)/2:(t-15.25)/2.25;int r=808+int(70*ease(u));
 still("B1",u,1.05,1.14,.48,.5,.722,0,r);still("B2",u,1.34,1.18,.66,.59,.395,r,H);rect(0,r-3,W,6,white);}
 else if(t<10)still("B2",(t-6.5)/3.5,1.26,1.02,.61,.45);
 else if(t<13.5)still("C2",(t-10)/3.5,1.05,1.16,.53,.6,.54);
 else if(t<15.25)still("B1",(t-13.5)/1.75,1.24,1.07,.51,.5,.54);
 else still("B3",(t-17.5)/4.5,1.11,1.01,.57,.42);
 }else still("C3",t<3?t/3:(t-20)/5,t<3?1.01:1.16,t<3?1.15:1.01,.55,.54,.47);
}
void gradient(bool cover){
 for(int y=0;y<H;y++){
 float i=(cover?.95f:.91f)*a(y,cover?700:880,cover?1420:1550)+.76f*(1-a(y,100,540));
 for(int x=0;x<W;x++)blend(buf[y][x],{6,21,44},i);
 }}
int main(int argc,char**argv){
 int id=atoi(argv[1]);string sn=to_string(id);
 ifstream l("tmp/cues"+sn);int f,n;vector<Cue> cues;
 while(l>>f>>n){Cue c{f,{}};for(int i=0;i<n;i++)c.m.emplace_back(sn+"-"+to_string(cues.size())+"-"+to_string(i));cues.push_back(c);}
 Mask brand("brand"),title("title"+sn);
 int length=cues.back().t;bool cover=argc>2;bool check=argc>3;
 int first=check?atoi(argv[3]):cover?(id==3?400:12):0;
 for(f=first;f<(cover?first+1:length);f++){
 float t=f/24.f;
 bool bright=id==3||(id==4&&t>=3&&t<20);
 if(bright){if(fread(buf,1,sizeof buf,stdin)!=sizeof buf)return 2;}
 else {shots(id,t,cover);gradient(cover);}
 int j=0;while(j+1<cues.size()&&f>=cues[j+1].t)j++;
 if(cover&&!check)j=cues.size()-1;
 auto& c=cues[j];float age=t-c.t/24.f;
 V col=bright?navy:V{251,253,255},accent=bright?V{21,93,207}:V{126,209,255};
 label(brand,111+brand.w/2,237,col);rect(109,275,44,7,bright?blue:accent);
 label(title,928-title.w/2,237,col);
 if(id==4&&bright){
 int k=int((t-3)/6);Mask part("part"+to_string(k));label(part,526,375,blue);
 for(int h=0;h<3;h++){int x=575-h*94;rect(x,434,82,8,{187,210,234});if(k>=h)rect(x,434,round(82*(k==h?a(t,3+6*h,min(20,9+6*h)):1)),8,blue);}}
 bool cv=cover&&!check;
 int Y=cv?(id==3?1430:1330):(bright?1412:1352);
 float start=cv||!j?1:a(age,0,.24);
 int gap=cv?151:123;
 int y=Y-((int)c.m.size()-1)*gap/2;
 float growth=cv?0:a(age,-.12,.55);
 int line=round(124*growth);
 rect(522-line/2,y-(cv?108:91),line,8,bright?blue:accent);
 for(int r=0;r<c.m.size();r++){
 float move=cv||!j?1:a(age,.04*r,.28+.04*r);
 label(c.m[r],522,y+gap*r+round(22*(1-move)),r==1&&(cv||j==0||j==cues.size()-2)?accent:col,.73+.27*move);}
 if(!cv){int w=round(820*(f+1.f)/length);rect(112,1576,820,4,col,.28);rect(932-w,1576,w,4,bright?blue:accent);}
 fwrite(buf,1,sizeof buf,stdout);
 }}
