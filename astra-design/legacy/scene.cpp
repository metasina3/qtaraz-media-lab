#include<bits/stdc++.h>
using namespace std;
constexpr int W=1080,H=1920;
const float pi=M_PI;
struct V{
 float x,y,z;
 V operator +(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator -(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator *(float f)const{return {x*f,y*f,z*f};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V norm()const{return *this*(1.f/sqrtf(dot(*this)+1e-12));}
 V rot(V a)const{float c=cos(a.x),s=sin(a.x),d=cos(a.y),e=sin(a.y),f=cos(a.z),g=sin(a.z);float Y=c*y-s*z,Z=s*y+c*z,X=x*d+Z*e;return {X*f-Y*g,X*g+Y*f,Z*d-x*e};}
};
V navy{21,43,78},white{235,245,255},blue{29,104,235},ice{141,203,255},gold{255,176,77},steel{144,173,201},ink{12,26,46};
float ease(float x){x=clamp(x,0.f,1.f);return x*x*(3-2*x);}
float a(float t,float t1,float t2){return ease((t-t1)/(t2-t1));}
struct Group{
 V pos,ang;float sc;
 V point(V v){return pos+v.rot(ang)*sc;}
};
struct Vertex{V p,c;};
float dep[H][W];struct RGB{unsigned char r,g,b;};RGB buf[H][W];
unsigned char bytec(float f){return clamp(int(f+.5),0,255);}
RGB rgb(V c){return {bytec(c.x),bytec(c.y),bytec(c.z)};}
void tri(Vertex A,Vertex B,Vertex C){
 V u=B.p-A.p,v=C.p-A.p,cu=B.c-A.c,cv=C.c-A.c;
 float dt=u.x*v.y-u.y*v.x;if(fabs(dt)<.0001)return;
 int x0=max(0,(int)ceil(min({A.p.x,B.p.x,C.p.x}))),x1=min(W-1,int(max({A.p.x,B.p.x,C.p.x})));
 int y0=max(0,(int)ceil(min({A.p.y,B.p.y,C.p.y}))),y1=min(H-1,int(max({A.p.y,B.p.y,C.p.y})));
 float inv=1/dt;
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
 float dx=x-A.p.x,dy=y-A.p.y,U=(dx*v.y-dy*v.x)*inv,T=(dy*u.x-dx*u.y)*inv;
 if(U<-.00001||T<-.00001||U+T>1.00001)continue;
 float z=A.p.z+U*u.z+T*v.z;if(z<dep[y][x])continue;
 dep[y][x]=z;buf[y][x]=rgb(A.c+cu*U+cv*T);
 }}
void box(Group G,V center,V size,V col,float radius=6,V rotation={}){
 if(G.sc<.002)return;
 float R=min({radius,size.x/2,size.y/2,size.z/2});V u=size*.5f-V{R,R,R};
 int n=R*G.sc>12?7:3;
 for(int k=0;k<3;k++)for(int sign:{-1,1}){
 Vertex grid[20][20];int N=n*2+1;
 for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){
 auto coord=[&](int i){return (i<=n?i-n:i-n-1)/float(n);};
 float A=coord(i),B=coord(j),U=i<=n?-1:1,T=j<=n?-1:1;
 auto v=[&](float x,float y,float z){return k==0?V{x,y,z}:k==1?V{z,x,y}:V{y,z,x};};
 V nor=v(A,B,sign).norm(),corn=v(U,T,sign);corn={corn.x*u.x,corn.y*u.y,corn.z*u.z};
 V p=G.point(center+(corn+nor*R).rot(rotation));V norm=nor.rot(rotation).rot(G.ang);
 float L=max(0.f,norm.dot({-.47,.71,.52})),rim=max(0.f,norm.dot({.83,.41,-.36}));
 float sp=powf(max(0.f,norm.dot({-.30,.41,.86})),18)*47+rim*rim*29;
 V c=col*(.72f+.34f*L+.09f*norm.y)+V{sp,sp+2,sp+6};
 grid[i][j]={{540+p.x,807-p.y,p.z},c};
 if(i&&j){tri(grid[i-1][j-1],grid[i][j-1],grid[i][j]);tri(grid[i-1][j-1],grid[i-1][j],grid[i][j]);}
 }}}
void icon(Group g,int i){
 box(g,{0,0,0},{170,170,41},i==0?blue:white,20);
 if(i==0){for(int j=0;j<3;j++){box(g,{-43.f+43*j,-14.f+(j%2)*14,30},{33.f,58.f+(j%2)*28,25},j==1?gold:white,6); }
 box(g,{0,-50,35},{139,11,28},navy,5);}
 if(i==1){float x=-57;for(int w:{4,9,3,7,5,11,4,3,9,5,4}){box(g,{x,0,22},{(float)w,87,6},navy,1);x+=w+5;}}
 if(i==2){box(g,{0,0,24},{91,121,12},ice,5);for(int j=0;j<4;j++)box(g,{j==3?11.f:0.f,32.f-21*j,32},{j==3?38.f:60.f,7,5},j==3?blue:navy,2);}
}
void shop(Group g,float fold){
 box(g,{0,-179,0},{578,48,278},navy,17);
 box(g,{0,-151,0},{562,15,259},white,7);
 box(g,{0,0,-94},{510,308,43},white,12);
 for(int i:{-1,1})box(g,{i*238.f,0,0},{35,307,196},ice,11);
 box(g,{0,156,0},{561,45,248},navy,13);
 for(int j=0;j<3;j++){
 box(g,{-84.f,-126.f+89*j,35},{268,12,120},blue,4);
 for(int i=0;i<5;i++){
 float h=47+((i*3+j)%4)*7; V c[]={gold,white,blue,ice,navy};
 box(g,{-188.f+i*51,-120.f+89*j+h*.5f,45},{40,h,64},c[(i+j*3)%5],5);
 }}
 box(g,{139,0,61},{145,284,42},navy,7);
 box(g,{139,0,86},{117,251,12},ice,5);
 box(g,{104,-10,101},{11,59,19},white,5);
 for(int i=-5;i<=5;i++){
 V c=(i%2)?blue:white;
 box(g,{i*50.f,121+fold*22,121-fold*95},{50,33,152},c,6,{.32f*(1-fold),0,0});
 box(g,{i*50.f,82+fold*48,188-fold*95},{50,59,31},c,14);
 }}
void phone(Group g){
 for(int s:{-1,1}){
 box(g,{s*237.f,0,0},{33,654,53},navy,10);
 box(g,{0,s*400.f,0},{322,33,53},navy,10);
 for(int q:{-1,1})for(int i=0;i<20;i++){float A=(i+.5)*pi/40;
 box(g,{q*(160+77*cos(A)),s*(323+77*sin(A)),0},{33,12,53},navy,5,{0,0,q*s*A});}}
 box(g,{0,401,27},{90,9,5},ice,2);
 box(g,{239,108,0},{38,81,22},blue,8);
}
void product(float t){
 float fold=a(t,.32,2.7),open=a(t,2.7,4.2),close=a(t,9.3,12.3),end=a(t,15.2,17.4);
 float yaw=.58-.9*fold+.67*a(t,2.6,10)-.62*a(t,10,19);
 Group frame{{0,13,0},{.19f,yaw,-.08f+.16f*sin(t*.4f)},a(t,1.58,2.84)*(.92f+.06f*end)};
 phone(frame);
 float turn=-1.05f*sin(pi*a(t,0,2.85));
 Group s{{0,0.f+18*fold+118*close-41*end,44},{.29f-.15f*fold,yaw+turn,frame.ang.z*fold},1.26f-.68f*fold-.13f*close+.13f*end};
 shop(s,4*fold*(1-fold));
 for(int i=0;i<3;i++){
 float A=i*2*pi/3+2*pi*a(t,2.85,10.6)+.21;
 float x=320*cos(A),y=296*sin(A)+45*cos(t*.85f+i)+25,z=423*sin(A);
 V p=V{x,y,z}*(1-close)+frame.point({(i-1)*140.f,-139-end*35,58})*close;
 Group g{p,{.24f*sin(t+i)*(1-close),.6f*cos(A)*(1-close)+yaw*close,.19f*cos(A*2)*(1-close)+frame.ang.z*close},a(t,2.7+i*.24,3.8+i*.24)*(1.02f+.17f*sin(A)*(1-close)-.38f*close)};
 icon(g,i);
 }}
void voucher(float t){
 int i=clamp(int((t-3)/6),0,2);float u=t-3-6*i;
 float intro=a(u,0,.7),out=a(u,5.55,6);
 Group g{{320*(1-intro)-390*out,0,0},{.23f+.10f*sin(u),-.42f+.66f*a(u,0,5.8)+.94f*(1-intro)-out,.13f*sin(.77f*u+i)+.17f},(1.05f+.035f*sin(u))*(.5f+.5f*intro-.45f*out)};
 if(i==0){
 box(g,{0,0,0},{462,565,53},navy,26);box(g,{0,-4,33},{399,501,20},white,10);
 box(g,{0,239,58},{196,83,41},steel,18);box(g,{0,257,78},{124,50,27},blue,13);
 for(int j=0;j<4;j++){float y=111-j*87;float b=.01+a(u,.5+j*.35,1.3+j*.35);
 box(g,{126,y,51},{34,34,11},blue,4);box(g,{73-112*b,y,48},{224*b,13,12},steel,5);}
 Group pen=g;pen.pos=g.point({237+22.f*sin(u*1.6f),-41.f+46*cos(u),113});pen.ang.z-=.36;
 box(pen,{0,0,0},{34,367,32},blue,16);box(pen,{0,171,0},{35,63,34},gold,12);box(pen,{0,-186,0},{17,45,16},navy,8);
 }else if(i==1){
 box(g,{0,-223,0},{412,60,220},navy,28);box(g,{0,-184,0},{206,49,133},steel,23);
 Group p=g;p.pos=g.point({0,36+65*sin(pi*a(u,.7,5.4)),0});p.ang.z-=.23+.21*sin(u);
 box(p,{1,-57,0},{104,312,114},navy,40);box(p,{48,24,7},{42,100,92},gold,18);
 box(p,{3,134,0},{317,183,240},blue,61);box(p,{132,134,0},{82,173,230},ink,40);
 box(p,{170,134,0},{19,102,165},ice,9);box(p,{-62,135,118},{71,14,9},white,4);
 }else{
 box(g,{0,-147,0},{499,203,230},navy,45);box(g,{0,-87,0},{429,100,221},blue,33);
 box(g,{0,-34,0},{385,22,82},ink,10);float L=123+232*a(u,.55,3.8);
 box(g,{0,-34+L/2,0},{321,L,18},white,7);
 for(int j=0;j<7;j++){float y=L-78-37*j;if(y>-32)box(g,{j%2?34.f:0.f,y,12},{j%2?146.f:216.f,11,7},steel,3);}
 }}
int main(int argc,char**argv){
 int id=atoi(argv[1]);int first=atoi(argv[2]),last=atoi(argv[3]);
 for(int f=first;f<last;f++){
 float t=f/24.f;
 for(int j=0;j<H;j++){
 float yy=(j-740)/1100.f;float h=(j-(id==3?1241:1175))/52.f;
 for(int i=0;i<W;i++){
 float x=(i-485)/960.f,sh=expf(-h*h-powf((i-560)/236.f,2))*.205f;
 V c=white-V{34,23,11}*(x*x+yy*yy+.18f*x+.38f*yy)-V{189,175,149}*sh;
 buf[j][i]=rgb(c);dep[j][i]=-10000;}}
 if(id==3)product(t);else voucher(t);
 for(int y=80;y<1510;y++)for(int x=42;x<W-42;x++){
 float z=dep[y][x];if(z<-9000)continue;
 float oc=0;for(int k:{3,8,18,34})for(int i:{-1,1})for(int j:{-1,1}){
 float d=dep[y+k*j][x+k*i]-z;
 if(d>k*.69f&&d<160)oc+=.026f*(1-d/190);}
 auto &b=buf[y][x];b.r*=1-oc;b.g*=1-oc;b.b*=1-oc*.84;
 }
 fwrite(buf,1,sizeof buf,stdout);
 } return 0;}
