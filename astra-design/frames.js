const fs=require('node:fs'),i=Number(process.argv[2]),mode=process.argv[3]||'render';
const folder='../concepts/'+fs.readdirSync('../concepts').find(s=>s.startsWith('0'+i+'-'))+'/output/';
const cues=JSON.parse(fs.readFileSync(folder+'timing-v01.json','utf8'));
const code=['drawing','motion'].map(f=>fs.readFileSync(f+'.js','utf8')).join('\n');
const make=new Function('t','sub','cover',code+'\nreturn '+(i===7?'barcode':'store')+'(t,sub,cover)');
function frame(t,cover=false){return make(t,cues.filter(a=>a[0]<=t).at(-1)[1],cover)}
if(mode=='cover')fs.writeFileSync(folder+'cover-v01.svg',frame(i==7?18:13,true))
else if(mode=='render'){for(let f=0;f<(i==7?480:576);f++)process.stdout.write(frame(f/24)+'\n')}
else process.stdout.write(frame(+mode)+'\n')
