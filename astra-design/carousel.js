function deck(d,n){
 const dark=n==1,ink=dark?white:navy,active=dark?sky:blue;
 let s=R(0,0,1080,1350,0,dark?'url(#tint)':paper);
 s+=txt(84,106,'QTaraz',42,ink,700,'start','en')+txt(995,106,d==5?'مدیریت مالی فروشگاه':'آمادگی برای کالابرگ',34,ink,700,'start')+L(84,150,996,150,dark?'#436087':'#CBD9EB',2);
 function right(y,words,size,c=ink,w=700){s+=txt(989,y,words,size,c,w,'start')}
 function lines(y,arr,size,gap){arr.forEach((v,i)=>right(y+gap*i,v,size,i==arr.length-1?active:ink))}
 function copy(words,y=1003){words.forEach((v,i)=>right(y+i*79,v,51,navy,400))}
 function call(v){s+=R(80,1103,920,100,30,blue)+txt(953,1169,v,41,white,700,'start')+g(151,1153,.55,90,arrow(0,0,1,0,white))}
 function stage(y,k,body){
  s+=g(540,y,k,0,E(0,0,355,233,dark?'#153965':'#E6F0FF')+R(-455,-230,910,460,100,'url(#grid)')+E(-6,188,298,23,dark?black:'#CEDFF7')+body)
 }
 const ghost=dark?sky:blue;
 if(d==5&&n==1){
 lines(300,['فروش بالا همیشه','یعنی سود بالا؟'],98,142);
 stage(813,1,receipt(20,-73,1.04,-10)+till(-225,67,.91)+wallet(238,75,.82,8)+coin(-306,-167,.83,-17)+coin(-180,-99,.61,7)+streak(275,-132,1.14,gold)+streak(-380,-10,.6,mint));
 s+=txt(775,1140,'پول باقی‌مانده',43,white)+txt(308,1140,'پول ورودی',43,white);
 }else if(d==5&&n==2){
 right(309,'فروش',103);
 stage(658,.96,till(0,66,1.5)+arrow(-309,-103,.85,-36,blue)+arrow(302,-103,.85,36,blue)+coin(0,-182,1.05)+coin(-190,-176,.65,-15)+coin(174,-107,.74,12)+streak(-93,-126,.61,blue));
 copy(['مبلغی که از فروش کالا و خدمات','به دست میاد.'],1048);
 }else if(d==5&&n==3){
 right(309,'سود',103);
 s+=R(78,403,924,445,62,'#E6F0FF')+R(78,403,924,445,62,'url(#grid)');
 s+=coin(829,567,1.31,9)+receipt(539,559,.52,-9)+wallet(238,583,.45,6);
 s+=L(665,568,709,568,navy,12)+L(371,556,416,556,navy,11)+L(371,582,416,582,navy,11);
 s+=txt(829,754,'درآمد',51,navy)+txt(539,754,'هزینه‌ها',51,navy)+txt(238,754,'سود',51,blue);
 copy(['درآمد منهای هزینه‌ها؛','برای فهم سود واقعی باید','هزینه‌ها هم بررسی بشن.'],962);
 }else if(d==5){
 right(309,'نقدینگی',103);
 stage(585,.90,wallet(-12,10,1.27,-7)+coin(168,-130,.99,7)+coin(-277,77,.75,-25)+streak(-253,-146,.8,blue)+streak(340,91,.76,blue));
 copy(['پولی که در دسترس کسب‌وکار قرار داره؛','سود و نقدینگی همیشه یکسان نیستن.'],926);
 call('شما کدوم رو بیشتر بررسی می‌کنید؟');
 }else if(n==1){
 lines(292,['قبل از راه‌اندازی کالابرگ','در فروشگاهت،','این سه سؤال رو بپرس.'],76,115);
 stage(865,1.05,ledger(-34,-8,1,-9)+lens(137,27,.99,-8)+streak(-305,-118,1.1,mint)+streak(250,-167,.7,gold));
 }else if(n==2){
 right(307,'شرایط پذیرندگی چیه؟',85);
 stage(675,1.08,ledger(0,-10,1,6)+g(-165,-5,1,24,R(-21,-145,42,270,9,gold,navy,6)+P('M-21 118L0 178L21 118Z',white,navy,5)+R(-21,-148,42,44,6,blue,navy,5))+streak(247,-96,.84,blue));
 copy(['ضوابط روز و منابع رسمی رو','بررسی کن.'],1048);
 }else if(n==3){
 lines(290,['چه تجهیزات و','نرم‌افزاری لازمه؟'],83,109);
 stage(726,.94,till(117,31,1.06)+scanner(-179,-24,1.1,14)+receipt(126,-113,.42,0)+streak(310,-136,.73,blue));
 copy(['سازگاری و شرایط استفاده رو','پیش از تهیه بررسی کن.'],1070);
 }else{
 lines(289,['ثبت و پیگیری تراکنش','چطور انجام می‌شه؟'],77,109);
 stage(748,1.02,receipt(-44,-6,1.07,-8)+lens(125,32,.93,-8)+streak(247,-169,.74,blue)+streak(-281,-80,.99,blue));
 call('برای راه‌اندازی، کدوم بخش برات مبهمه؟')
 }
 s+=repeat(4,i=>R(895-i*99,1264,83,9,4,i==n-1?active:dark?'#476389':'#CAD9ED'));
 if(n!=4)s+=P('M165 1268H85 M107 1246L85 1268L107 1290','none',ink,6);
 else s+=streak(104,1268,.55,active);
 return svg(s)
}
