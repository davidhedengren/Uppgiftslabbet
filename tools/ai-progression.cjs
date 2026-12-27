'use strict';
// Kör från valfri katalog. Lägg till --familjer för att se delmomenten.
const {elevkort}=require('./ai-elevkort.cjs');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const context={window:{}};
for(const file of ['strukturai.js','uppgifterai.js'])
  vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..',file),'utf8'),context);
const {BANKAI:bank,OMRAI:areas}=context.window;
function row(title,tasks){
  const cards=tasks.flatMap(elevkort);
  const counts=[1,2,3,4,5].map(level=>cards.filter(c=>c.traningsniva===level).length);
  if(counts.reduce((x,y)=>x+y,0)!==cards.length) throw Error('Okänd träningsnivå i '+title);
  console.log('| '+[title,tasks.length,cards.length,...counts].join(' | ')+' |');
}
console.log('| Område | Uppgifter | Elevkort | 1 | 2 | 3 | 4 | 5 |\n|---|---:|---:|---:|---:|---:|---:|---:|');
for(const t of bank) if(!areas[t.kap]?.[t.omr]) throw Error('Saknar område för '+t.id);
for(const [chapter,groups] of Object.entries(areas)){
  for(const [key,name] of Object.entries(groups)){
    const tasks=bank.filter(t=>t.kap===Number(chapter)&&t.omr===key);
    row(chapter+' · '+name,tasks);
    if(process.argv.includes('--familjer'))
      for(const family of new Set(tasks.map(t=>t.familj)))
        row('↳ '+family,tasks.filter(t=>t.familj===family));
  }
}
row('Totalt',bank);
