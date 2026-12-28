const navy='#0a2445',black='#06182F',blue='#135FFF',sky='#88C8FF',ice='#D6E8FF',paper='#F6F9FE',white='#FFFFFF',gold='#FFB854',slate='#3C5777',mint='#63E6D0';
const clamp=x=>Math.max(0,Math.min(x,1)),ease=x=>(x=clamp(x),x*x*(3-2*x)),step=(t,a,b)=>ease((t-a)/(b-a)),lerp=(a,b,u)=>a+(b-a)*u;
const repeat=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const g=(x,y,k,a,body,opacity=1)=>'<g opacity="'+opacity+'" transform="translate('+x+' '+y+') rotate('+a+') scale('+k+')">'+body+'</g>';
const R=(x,y,w,h,r,c,s='none',sw=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'" stroke="'+s+'" stroke-width="'+sw+'"/>';
const E=(x,y,rx,ry,c,s='none',sw=0)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="'+c+'" stroke="'+s+'" stroke-width="'+sw+'"/>';
const P=(d,c='none',s='none',sw=0,extra='')=>'<path d="'+d+'" stroke-linecap="round" stroke-linejoin="round" fill="'+c+'" stroke="'+s+'" stroke-width="'+sw+'" '+extra+'/>';
const L=(x,y,X,Y,s,sw,extra='')=>P('M'+x+' '+y+' L'+X+' '+Y,'none',s,sw,extra);
const txt=(x,y,s,size,c,w=700,anchor='middle',lang='fa')=>'<text x="'+x+'" y="'+y+'" direction="'+(lang=='fa'?'rtl':'ltr')+'" text-anchor="'+anchor+'" font-family="'+(lang=='fa'?'Noto Sans Arabic':'DejaVu Sans')+'" font-size="'+size+'" font-weight="'+w+'" fill="'+c+'">'+s+'</text>';
const svg=(body,h=1350)=>'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="'+h+'" viewBox="0 0 1080 '+h+'" lang="fa"><defs><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.8" fill="#7097CF" opacity=".32"/></pattern><linearGradient id="tint" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#204678"/><stop offset="1" stop-color="#061932"/></linearGradient><linearGradient id="wash" x1="0" x2="0.5" y1="0" y2="1"><stop stop-color="#F8FBFF"/><stop offset="1" stop-color="#D6E8FF"/></linearGradient></defs>'+body+'</svg>';
function streak(x,y,k,c){return g(x,y,k,0,P('M0 -43 Q3 -4 37 0 Q4 4 0 43 Q-4 4 -37 0 Q-3 -4 0 -43Z',c))}
function coin(x,y,k=1,angle=0){return g(x,y,k,angle,E(0,10,57,57,'#CB7026')+E(0,0,57,57,gold,navy,5)+E(0,0,39,39,'#FFDA90','#D78126',4)+P('M-16 0 H16 M0 -16 V16','none',navy,8))}
function bars(k=1){return g(0,0,k,0,[4,7,2,7,5,3,6,2,4,8,2,3,7,2,5,3,7].map((w,i)=>R(-83+10*i,-43,w,86,0,navy)).join(''))}
function receipt(x,y,k,angle,f=1,code=true){
 let base='M-141 -186 H141 V188'+repeat(10,i=>' l-14.1 -13 l-14.1 13')+'Z';
 return g(x,y,k,angle,P(base,white,navy,6)+R(-102,-145,88,18,8,blue)+repeat(4,i=>R(-102,-88+i*38,(i%2?196:143)*clamp(f*4-i),10,5,i==2?blue:'#9DB8D9'))+(code?g(0,109,.93,0,bars(.78),step(f,.7,1)):''))
}
function ledger(x,y,k,angle=0){return g(x,y,k,angle,R(-158,-183,316,392,39,navy)+R(-158,-198,316,389,39,blue,navy,6)+R(-128,-161,256,320,20,white)+repeat(3,i=>R(47,-90+79*i,36,36,7,ice,blue,5)+R(-88,-78+79*i,107,11,5,slate))+R(-70,-220,140,68,22,gold,navy,6)+R(-31,-192,62,10,5,navy))}
function till(x,y,k,a=0){return g(x,y,k,a,P('M-185 10 L-133 -131 Q-127 -150 -105 -150 H106 Q129 -150 134 -130 L182 10 Z',blue,navy,7)+R(-186,-9,372,124,30,navy)+R(-186,-20,372,106,26,sky,navy,7)+R(-152,6,304,53,14,white,navy,6)+R(-35,25,70,12,5,navy)+R(-90,-119,180,22,10,navy)+repeat(5,i=>R(-111+i*49,-72,32,24,7,i==4?gold:white)))}
function wallet(x,y,k,a=0){return g(x,y,k,a,R(-202,-120,380,245,40,navy)+g(0,-95,1,-17,R(-143,-55,299,147,12,mint,navy,6)+E(0,9,38,38,'none',navy,6))+R(-202,-89,394,243,40,blue,navy,7)+R(-178,-62,338,184,30,'none',sky,3)+R(62,-15,157,94,32,white,navy,7)+E(113,31,15,15,gold,navy,5))}
function scanner(x,y,k,a=0){return g(x,y,k,a,R(-47,-17,95,201,30,navy)+R(13,-52,56,123,24,gold,navy,5)+R(-147,-146,302,161,51,blue,navy,7)+R(81,-144,82,157,27,navy)+R(110,-113,23,94,10,mint)+R(-109,-93,76,15,7,white)+R(-110,-60,39,10,5,sky))}
function lens(x,y,k,a){return g(x,y,k,a,L(60,55,167,155,navy,61)+L(70,65,161,151,blue,42)+E(0,0,114,114,'#D9F9FF',navy,9)+E(0,0,87,87,white,sky,9)+P('M-39 -25 Q-37 -56 2 -56 C52 -56 53 -16 25 -3 Q-1 7 0 25 M0 54v1','none',blue,16))}
function arrow(x,y,k,a,c){return g(x,y,k,a,P('M0 -60 V54 M-36 19 L0 55 L36 19','none',c,15))}
