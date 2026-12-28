const TAU=Math.PI*2;
function pop(t,start,d=.6){
 const x=clamp((t-start)/d);return 1+2.55*(x-1)**3+1.55*(x-1)**2
}
function info(lines,y,size,ink=navy,spacing=size*1.35){
 return lines.split('|').map((s,i)=>txt(530,y+i*spacing,s,size,ink)).join('')
}
function master(i,t,art,title,sub,cover=false){
 let dark=i==7,fg=dark?white:navy;
 let b=R(0,0,1080,1920,0,dark?'url(#tint)':'url(#wash)')+R(0,470,1080,808,0,'url(#grid)');
 b+=txt(107,246,'QTaraz',45,fg,700,'start','en')+txt(962,245,'نمایش مفهومی',37,fg,700,'start')+L(108,290,965,290,dark?'#42618B':'#B3CAE6',2);
 b+=art;
 let two=title.includes('|');
 b+=info(title,two?394:429,cover?(i==8?61:79):two?60:title.length>24?55:67,dark?sky:blue);
 if(cover)return svg(b+info(sub,1430,55,fg),1920);
 let lines=sub.split('|');
 b+=info(sub,lines.length>1?1415:1457,54,fg,89);
 let n=i==7?4:3,m=i==7?[0,3,7,11,15,20]:[0,3,9,16,24];
 for(let j=0;j<=n;j++){
 let w=806/(n+1),x=939-j*w;
 b+=R(x-w+11,1590,w-11,7,3,dark?'#42618B':'#B3CAE6')+R(x-(w-11)*clamp((t-m[j])/(m[j+1]-m[j])),1590,(w-11)*clamp((t-m[j])/(m[j+1]-m[j])),7,3,dark?mint:blue)}
 return svg(b,1920)
}
function basket(x,y,k,a){
 return g(x,y,k,a,P('M-191 -65L-151 110Q-146 136 -120 136H120Q146 136 151 110L191 -65Z',blue,black,7)+repeat(5,i=>R(-120+55*i,-13,23,106,11,ice))+R(-215,-92,430,51,24,white,navy,7)+E(-159,-66,10,10,gold)+E(159,-66,10,10,gold));
}
function carton(x,y,k,a,b=true,c=gold){
 return g(x,y,k,a,R(-156,-155,312,314,26,c,black,7)+P('M-156 -64H156','none',navy,6)+P('M-34 -153V-29L0 -47L34 -29V-153Z',white,navy,5)+(b?R(-109,-9,218,132,14,white)+g(0,57,1.02,0,bars()):R(-81,23,165,49,22,white)))
}
function barcode(t,sub,cover){
 let phase=t<3?0:t<7?1:t<11?2:t<15?3:4;
 let title=['یک خرید ساده،|چند مرحله داره؟','شناسایی کالا','ثبت اقلام خرید','ثبت و رسید','کدوم مرحله خرید|برات مهم‌تره؟'][phase];
 const a=step(t,2.4,3.8),b=step(t,6.45,7.7),d=step(t,10.3,11.55),e=step(t,14.4,16);
 let art=E(540,913,397,368,'#132F58')+E(540,913,348,321,'none','#214573',3);
 art+=repeat(9,i=>{let A=TAU*i/9+t*.115;return g(540+391*Math.cos(A),917+362*Math.sin(A),.29+.17*Math.sin(t*2+i),A*57,streak(0,0,1,i%2?mint:gold))});
 if(t<7.7){
 let progress=step(t,0,.92),sz=(.76+.65*pop(t,0,1.22)-a*.27)*(1-b*.56)*(1-step(t,7,7.7)),x=540-156*a+156*b,y=886+118*(1-progress)+12*Math.sin(t*2)+28*b;
 art+=E(x,1160-52*a,207*sz,24,black)+carton(x,y,sz,-18*(1-progress)+3*Math.sin(t*2)*(1-a));
 let sc=pop(t,2.55,.91)*(1-b);
 if(sc>.001)art+=g(1150-340*sc,958+26*Math.sin(t*3),sc*.91,-14+6*Math.sin(t*2),'<g transform="scale(-1 1)">'+scanner(0,0,1,0)+'</g>');
 if(t>=3.3&&t<6.9){
 let v=step(t,3.3,3.85)*(1-step(t,6.35,6.9)),h=950-53*Math.cos((t-3.3)*3.95);
 art+=g(0,0,1,0,P('M660 897 L259 '+(h-10)+' L259 '+(h+10)+'Z','#5AE9E970')+L(270,h,503,h,mint,13)+L(270,h-2,503,h-2,white,4),v)
 }}
 if(t>6.48){
 let k=pop(t,6.48,1.05)*(1-.49*d+.05*e),x=540-254*d+254*e,y=1020-36*d-71*e+16*Math.sin(3*t)*step(t,8.5,9.3);
 if(k>0){
 art+=E(x,y+156*k,204*k,21*k,black);
 for(let j=0;j<3;j++){
 let f=pop(t,6.54+j*.79,.94),drop=step(t,6.68+j*.79,7.65+j*.79);
 if(f>.001)art+=carton(x+((j-1)*111+(1-drop)*(-1)**j*129)*k,y-(112+27*(j%2)+275*(1-drop))*k,.44*f*k,(j-1)*9+(1-drop)*65,j==1,[mint,gold,sky][j])
 }
 art+=basket(x,y,k,0);
 }}
 if(t>10.33){
 let k=pop(t,10.33,1.2)*(1.26-.6*e),x=540+115*d+175*e;
 if(k>.001)art+=receipt(x,945-66*d-13*e+10*Math.cos(t*2),k,10-8*e,step(t,11,14.2));
 }
 if(e>.001){
 art+=carton(250,872+12*Math.sin(t*3+1),.69*e,4*Math.cos(2*t));
 for(let i=0;i<2;i++){
 let k=step(t,15+i*.43,15.78+i*.43),x=391+i*302;
 if(k>0)art+=g(x,880,k,-90,arrow(0,0,.55,0,mint))+E(x-28+56*((t*.9)%1),821,6,6,gold)
 }
 art+=g(0,0,1,0,txt(247,1124,'کالا',40,white)+txt(540,1124,'سبد',40,white)+txt(837,1124,'رسید',40,white),step(t,15.69,16.3));
 }
 return master(7,t,art,cover?'از بارکد تا رسید':title,cover?'یک خرید ساده، چند مرحله داره؟':sub,cover)
}
function store(t,sub,cover){
 let phase=t<3?0:t<9?1:t<16?2:3;
 let title=['همه بخش‌های فروشگاهت|تصویر یکسانی دارن؟','یک فروشگاه، چهار بخش','جریان کار فروشگاه','اولویت مدیریت فروشگاهت چیه؟'][phase];
 const flow=step(t,2.4,5.5)-step(t,15.8,19.5),lift=step(t,0,1.8);
 const A=.74+.11*Math.sin(t*.37)+.14*step(t,19,23.96)-.23*(1-lift),C=Math.cos(A),S=Math.sin(A);
 const pitch=.484+.075*step(t,7,11)-.057*step(t,15,20);
 const proj=(x,y,z)=>[x*C-y*S,(x*S+y*C)*pitch-z];
 const path=(p,c,s='none',sw=0)=>P('M'+p.map(v=>v.join(' ')).join('L')+'Z',c,s,sw);
 function box(x,y,z,w,h,b,c,c1,c2){
 const a=x-w/2,d=y-h/2,X=a+w,Y=d+h;
 let V=(u,v,q)=>proj(u,v,q),top=z+b;
 let m=V(a,d,top),n=V(X,d,top),p=V(X,Y,top),r=V(a,Y,top),v=V(X,Y,z);
 return path([r,p,v,V(a,Y,z)],c1,c1,.9)+path([n,p,v,V(X,d,z)],c2,c2,.9)+path([m,n,p,r],c,c,.9)
 }
 const colors=[[white,'#C6DAF5','#93B4DE'],['#4B8AFF',blue,'#0842A3'],['#395980',navy,black],['#FFDC8D',gold,'#CD7416'],['#B1FAED',mint,'#22A696']];
 const B=(x,y,z,w,h,b,i)=>box(x,y,z,w,h,b,...colors[i]);
 function shelf(){
 let s=B(0,-46,17,218,14,174,2)+B(-104,0,18,11,101,181,1)+B(104,0,18,11,101,181,1);
 for(let j=0;j<3;j++){
 s+=B(0,0,21+j*57,201,101,8,0);
 for(let i=5;i>=0;i--){
 let h=(i+j)%3*7+27,e=pop(t,.21+.06*i+j*.19,.68);
 s+=B(80-i*32,18,30+j*57+39*(1-e),24,43,h,[3,1,4,0,1,3][(j+i)%6]);}}
 return s+B(0,0,197,225,111,12,1)
 }
 function pack(x,y,z,l,f){
 let h=l*.83,top=z+h+3;
 let s=B(x,y,z,l,l,h,3)+B(x,y,top-3,l,.21*l,4,0)+B(x+l/2,y,z+h*.72,2,.21*l,h*.28,0);
 s+=B(x+.09*l,y+l/2,z+12,.49*l,2,l*.24,0);
 for(let i=0;i<5;i++)s+=B(x+l*(i*.073-.066),y+l*.5+1,z+16,3,2,l*.14,2);
 return s
 }
 function stock(){
 let y=45*(1-step(t,.22,1.85)),wave=22*(1-Math.cos(6.28*step(t,3.54,5.67)));
 return B(0,0,14,223,174,15,2)+pack(37,-25,30,106)+pack(-65,31,30,85)+pack(38,63,30,65)+pack(37,-25,122+y+wave,86)
 }
 function counter(){
 let s=B(0,0,18,195,131,105,1)+B(0,0,119,218,153,15,0)+B(0,66,60,145,3,39,2)+B(0,70,72,48,2,7,0);
 s+=B(-29,0,134,115,98,37,2)+B(-29,-25,171,114,49,26,2)+B(-29,-22,198,81,12,1,1);
 for(let i=0;i<4;i++)s+=B(i*21-59,23,171,15,20,5,i==3?3:0);
 let z=45*step(t,3,6)+7*Math.sin(t*2)+42*step(t,19,22);
 return s+B(-29,-22,197,62,4,21+z,0)+B(72,0,134,49,67,61,3)+B(72,0,196,16,67,1,0)
 }
 function report(){
 let s=B(0,0,16,164,93,15,2)+B(0,-8,30,157,25,191,1)+B(0,8,48,137,9,154,0)+B(0,13,189,63,18,26,3);
 for(let i=0;i<4;i++){
 let f=.04+.96*step(t,4.1+.36*i,4.65+.36*i);
 s+=B(48-45*f,14,155-25*i,90*f,2,8,i==1?1:2)}
 return s
 }
 let src=[[-138,-100],[112,-111],[-111,120],[124,103]],dest=[[-204,-209],[209,-206],[-203,208],[209,212]];
 let items=[shelf,stock,counter,report],centers=[],bodies=[],base='',rays='',labels='';
 let k=.94+.09*lift-.16*flow+.075*step(t,7.8,11.8)-.05*step(t,15,19),oy=962+23*flow;
 let pl=1-flow;
 if(pl>.004)base=g(0,0,1,0,B(0,0,-58,530,501,47,2)+B(0,0,-11,530,501,11,0),pl);
 for(let i=0;i<4;i++){
 let f=step(t,2.49+.32*i,4.41+.32*i)-step(t,15.9+.38*i,18.3+.38*i);
 let x=lerp(src[i][0],dest[i][0],f),y=lerp(src[i][1],dest[i][1],f);
 let v=proj(x,y,0),drift=f*(22+9*Math.sin(1.7*t+i)),p=[v[0],v[1]-drift];
 let rise=(i===3?.02:.64)+(i===3?.98:.36)*pop(t,i===3?2.54:.18*i,.81);
 let scale=rise*(1-.09*f);
 let layer=B(0,0,-5,238,204,16,1)+B(0,0,11,238,204,7,0)+items[i]();
 centers.push(p);bodies.push(g(...p,scale,0,layer));
 base+=g(v[0],v[1]+24,1,0,E(0,0,158,47,'#173E77'),.085+.08*f)
 }
 for(let i=0;i<4;i++){
 let F=step(t,4.8+.83*i,6.35+.83*i),v=centers[i],q=centers[[1,3,0,2][i]],b=[lerp(v[0],q[0],F),lerp(v[1],q[1],F)];
 let u=((t*.46+i*.24)%1)*F;
 if(F>0)rays+=L(...v,...b,white,16)+L(...v,...b,blue,11)+E(lerp(v[0],q[0],u),lerp(v[1],q[1],u),12,12,gold,navy,3);
 }
 let order=[0,1,2,3].sort((a,b)=>centers[a][1]-centers[b][1]);
 let art=g(540,oy,k,0,base+rays+order.map(i=>bodies[i]).join(''));
 let coords=[[246,573],[841,1122],[200,1122],[533,1290]];
 for(let i=0;i<4;i++){
 let f=step(t,8.35+i*.32,9.43+i*.32)-step(t,15.63,16.58);
 if(f>0)labels+=g(coords[i][0],coords[i][1]+25*(1-f),.92+.08*f,0,R(-99,-39,198,78,27,navy)+txt(0,14,['کالا','موجودی','فروش','گزارش'][i],41,white),f)
 }
 return master(8,t,art+labels,cover?'مدیریت یکپارچهٔ فروشگاه':title,cover?'یک تصویر از جریان کار':sub,cover)
}
