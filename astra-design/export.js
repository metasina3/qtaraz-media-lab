const fs=require('node:fs');
const out=i=>'../concepts/'+fs.readdirSync('../concepts').find(s=>s.startsWith('0'+i+'-'))+'/output/';
eval(fs.readFileSync('drawing.js','utf8')+'\n'+fs.readFileSync('carousel.js','utf8')+'\nfor(let i of [5,6])for(let n=1;n<5;n++)fs.writeFileSync(out(i)+"slide-0"+n+"-v01.svg",deck(i,n))')
