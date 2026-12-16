'use strict';
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const analysis=fs.readFileSync(path.join(__dirname,'../analys/index.html'),'utf8');
const plain=value=>JSON.parse(JSON.stringify(value));
function load(c,source,names){
  for(const name of names){
    const m=new RegExp(`(?:async )?function ${name}\\(`).exec(source);
    assert.ok(m,`Saknar ${name}`);
    let end=source.indexOf('\n',m.index),script;
    while(end>=0){
      try{script=new vm.Script(source.slice(m.index,end));break;}
      catch(e){if(!(e instanceof SyntaxError)) throw e;}
      end=source.indexOf('\n',end+1);
    }
    assert.ok(script,`Kan inte läsa ${name}`);script.runInContext(c);
  }
}
function setup(){
  let uuid=0;
  const bank=['a','b','c','d'].map((id,i)=>({id,t:'<p>'+id+'</p>',s:'Facit '+id,
    kap:0,omr:'area'+i,niva:i===2?'C':'E',poang:i===2?'0/1/0':'1/0/0',familj:'Familj '+id,
    formaga:['procedur'],rättSvar:i,miniräknare:false,geogebra:false}));
  const c=vm.createContext({state:{blad:[bank[0],bank[3]],spår:'1c'},DB:{bank,omr:{}},AKTIV:{id:'ma1'},
    skyddaSparat:async()=>true,sparUuid:()=> 'group-'+(++uuid),structuredClone,
    rita:()=>{},ritaBlad:()=>{},dokumentTyp:()=> 'ovning',
    $:()=>({value:'Prov',checked:false}),sparLasaAlla:()=>[],sparInstallningar:()=>({}),AKTIV_SPAR_ID:null,
    dokumentOmraden:()=>[]});
  load(c,html,['sparSnapshotUppgift','bladDelbokstav','bladGrupper','bladGemensamInstruktion','bladNumrering',
    'bladDelrubrik','bladSattDelrubrik','bladTaBort',
    'bladNormaliseraGrupper','bladSlappUppgift','bladSeparera','bladFlytta','bladOrdna',
    'bladOrdnaDelar','bladFlyttaGrupp','bladSattProvdel',
    'sparByggDokument','sparUppgifterUrDokument','analysNiva','analysPoangSumma','analysDelar','byggAnalysOverforing']);
  return c;
}
test('Släpp på en uppgift skapar a/b/c med egna facit, poäng och original-ID:n',async()=>{
  const c=setup(),before=plain(c.DB.bank);
  assert.equal(await c.bladSlappUppgift('b','a'),true);
  assert.equal(await c.bladSlappUppgift('c','b'),true);
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1 a)','1 b)','1 c)','2.']);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['a','b','c','d']);
  assert.deepEqual(plain(c.state.blad.map(t=>t.s)),['Facit a','Facit b','Facit c','Facit d']);
  assert.deepEqual(plain(c.state.blad.map(t=>t.poang)),['1/0/0','1/0/0','0/1/0','1/0/0']);
  assert.deepEqual(plain(c.DB.bank),before,'Bankuppgifterna får inte få dokumentmetadata');
});
test('En vald uppgift flyttas utan dubblett och behåller sin lokala redigering',async()=>{
  const c=setup();c.state.blad[1]={...c.state.blad[1],t:'Redigerad',_utrymme:25};
  await c.bladSlappUppgift('d','a');
  assert.equal(c.state.blad.length,2);
  assert.equal(c.state.blad[1].t,'Redigerad');assert.equal(c.state.blad[1]._utrymme,25);
  const before=plain(c.state.blad);
  assert.equal(await c.bladSlappUppgift('a','a'),false);
  assert.equal(await c.bladSlappUppgift('d','a'),false);
  assert.deepEqual(plain(c.state.blad),before);
});
test('Avbrutet skydd för ett sparat prov ändrar inget; okända mål godtas inte',async()=>{
  const c=setup(),before=plain(c.state.blad);let draws=0;
  c.ritaBlad=()=>draws++;c.skyddaSparat=async()=>false;
  assert.equal(await c.bladSlappUppgift('b','a'),false);
  assert.equal(await c.bladSlappUppgift('b','saknas'),false);
  assert.equal(await c.bladSlappUppgift('saknas','a'),false);
  assert.deepEqual(plain(c.state.blad),before);assert.equal(draws,0);
});
test('Kursbyte under skyddsdialogen får inte lägga gamla kursens uppgift i det nya bladet',async()=>{
  const c=setup();c.skyddaSparat=async()=>{c.AKTIV={id:'fy1'};c.state.blad=[];return true;};
  assert.equal(await c.bladSlappUppgift('b'),false);assert.equal(c.state.blad.length,0);
});
test('Släpp i tom yta ger en egen uppgift; ensam kvarvarande del får vanligt nummer',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('b');
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['a','d','b']);
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1.','2.','3.']);
  assert.ok(c.state.blad.every(t=>!t._delgrupp));
});
test('Separera gör delarna till egna uppgifter och behåller deras ordning',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  await c.bladSeparera('b');
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1.','2.','3.','4.']);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['a','b','c','d']);
  assert.ok(c.state.blad.every(t=>!t._delgrupp));
});
test('Flyttpilar ändrar ordning inom en grupp och flyttar hela gruppen förbi andra uppgifter',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  c.bladFlytta(1,-1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['b','a','c','d']);
  c.bladFlytta(2,1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['d','b','a','c']);
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1.','2 a)','2 b)','2 c)']);
});
test('Sortering av en del flyttar dess grupp; en egen uppgift kan inte splittra gruppen',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  c.bladOrdna([0,2,3,1],1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['d','a','b','c']);
  c.bladOrdna([1,0,2,3],0);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['d','a','b','c']);
});
test('En grupp håller ihop i samma provdel både vid tillägg och byte av provdel',async()=>{
  const c=setup();c.state.blad[0]={...c.state.blad[0],_provdel:1};
  await c.bladSlappUppgift('b','a');assert.equal(c.state.blad[1]._provdel,1);
  c.bladSattProvdel(1,2);assert.equal(c.state.blad[0]._provdel,2);assert.equal(c.state.blad[1]._provdel,2);
  c.bladSattProvdel(0,0);assert.ok(c.state.blad.every(x=>!x._provdel));
});
test('Dragning inom en grupp ändrar delarnas ordning utan att flytta andra uppgifter',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  c.bladOrdnaDelar([2,0,1]);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['c','a','b','d']);
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1 a)','1 b)','1 c)','2.']);
  const before=plain(c.state.blad);
  for(const invalid of [[0,0,1],[0,1],[0,1,3],[]]) c.bladOrdnaDelar(invalid);
  assert.deepEqual(plain(c.state.blad),before,'Ofullständiga ordningar får inte tappa eller dubblera delar');
});
test('Layoutens flyttpilar flyttar hela gruppen även från dess första del',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  c.bladFlyttaGrupp(0,1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['d','a','b','c']);
  c.bladFlyttaGrupp(2,-1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['a','b','c','d']);
  c.bladFlyttaGrupp(0,-1);
  assert.deepEqual(plain(c.state.blad.map(t=>t.id)),['a','b','c','d']);
});
test('Dokumentet och facit har huvudnumret en gång och delarna i ett gemensamt block',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');await c.bladSlappUppgift('c','a');
  Object.assign(c,{wordDatum:x=>x,wordEsc:x=>x,LOGO:'logo.png',uppgiftsText:x=>x.t,
    utskriftsVerktyg:()=>'',LOS:x=>x,altFacit:()=>''});
  load(c,html,['bladHTML','totalpoang']);
  c.state.visaPoäng=true;
  const output=c.bladHTML({facit:true,hjalpmedel:false});
  assert.deepEqual([...output.matchAll(/class="pn">([^<]+)/g)].map(m=>m[1]),['1.','2.']);
  assert.equal([...output.matchAll(/class="pu pdf-pu pdf-grupp"/g)].length,1);
  assert.deepEqual([...output.matchAll(/class="pdf-delbokstav">([^<]+)/g)].map(m=>m[1]),['a)','b)','c)']);
  assert.deepEqual([...output.matchAll(/class="pdf-deluppgift" data-i="(\d+)"/g)].map(m=>+m[1]),[0,1,2]);
  assert.match(output,/class="pu pdf-pu" data-i="3"/,'Nästa uppgift behåller sitt index i den platta datamodellen');
  assert.match(output,/<div class="fu fu-grupp"><b>1\.<\/b>/);
  assert.deepEqual([...output.matchAll(/class="fu-del"><b>([^<]+)/g)].map(m=>m[1]),['a)','b)','c)']);
  for(const task of c.state.blad){
    assert.ok(output.includes(task.t));assert.ok(output.includes(task.s));assert.ok(output.includes('('+task.poang+')'));
  }
});
test('Gemensamma hjälpmedel visas en gång; olika tillåtelser visas för respektive del',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');
  Object.assign(c,{wordDatum:x=>x,wordEsc:x=>x,LOGO:'logo.png',uppgiftsText:x=>x.t,
    utskriftsVerktyg:x=>`<span class="verktyg">${x.miniräknare?'räknare':'utan räknare'}</span>`});
  load(c,html,['bladHTML','totalpoang']);
  let output=c.bladHTML({facit:false});
  assert.equal([...output.matchAll(/class="verktyg"/g)].length,2,'En symbol för gruppen och en för den vanliga uppgiften');
  c.state.blad[1].miniräknare=true;
  output=c.bladHTML({facit:false});
  assert.equal([...output.matchAll(/class="verktyg"/g)].length,3);
  assert.ok(output.includes('>räknare</span>'));
  assert.ok(!c.bladHTML({facit:false,hjalpmedel:false}).includes('class="verktyg"'));
});
test('Gemensam instruktion lyfts från enkla uttryck utan att ändra uppgifterna',()=>{
  const c=setup();c.uppgiftsText=x=>x.t;
  const tasks=[{t:'<p>Förenkla \\(3(x-5)\\).</p>'},
    {t:'<p>Förenkla uttrycket \\(-4(2x+3)\\).</p>'}];
  const before=plain(tasks);
  assert.deepEqual(plain(c.bladGemensamInstruktion({uppgifter:tasks})),{
    rubrik:'Förenkla:',texter:['<p>\\(3(x-5)\\).</p>','<p>\\(-4(2x+3)\\).</p>']
  });
  assert.deepEqual(tasks,before);
  assert.equal(c.bladGemensamInstruktion({uppgifter:[tasks[0]]}),null);
  const equations=[{t:'<p>Lös ekvationen \\(x+2=5\\).</p>'},{t:'<p>Lös ekvationen \\(2x=8\\).</p>'}];
  assert.equal(c.bladGemensamInstruktion({uppgifter:equations}).rubrik,'Lös ekvationerna:');
});
test('Olika instruktioner och särskilda villkor får inte förkortas',()=>{
  const c=setup();c.uppgiftsText=x=>x.t;
  const first={t:'<p>Förenkla \\(x+2x\\).</p>'};
  for(const t of [
    '<p>Beräkna \\(3+2\\).</p>',
    '<p>Förenkla \\(x/x\\). Ange förbjudna värden.</p>',
    '<p>Förenkla \\(x/x\\).</p><p>Anta att x inte är noll.</p>',
    '<p>Förenkla \\(x+x\\) och \\(y+y\\).</p>',
    '<p>Förenkla \\(x+x\\).</p><svg></svg>',
    '<p>Förenkla uttrycket och förklara ditt svar.</p>'
  ])assert.equal(c.bladGemensamInstruktion({uppgifter:[first,{t}]}),null,t);
});
test('Dokumentets gemensamma rubrik bevarar delnummer och enskilda uppgifters instruktioner',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');
  c.state.blad[0].t='<p>Förenkla \\(3(x-5)\\).</p>';
  c.state.blad[1].t='<p>Förenkla \\(-4(2x+3)\\).</p>';
  c.state.blad[2].t='<p>Förenkla \\(x+x\\).</p>';
  Object.assign(c,{wordDatum:x=>x,wordEsc:x=>x,LOGO:'logo.png',uppgiftsText:x=>x.t,
    utskriftsVerktyg:()=>'',LOS:x=>x,altFacit:()=>''});
  load(c,html,['bladHTML','totalpoang']);
  const before=plain(c.state.blad),output=c.bladHTML({facit:true});
  assert.match(output,/class="pdf-gruppinstruktion">Förenkla:<\/div>/);
  assert.deepEqual([...output.matchAll(/class="pdf-delbokstav">([^<]+)/g)].map(m=>m[1]),['a)','b)']);
  assert.equal((output.match(/Förenkla/g)||[]).length,2,'En gemensam rubrik och en fristående uppgift');
  assert.match(output,/data-i="2"[\s\S]*Förenkla \\\(/);
  assert.deepEqual(plain(c.state.blad),before);
});
test('Sparade snapshots återskapar grupperna; äldre dokument behåller vanlig numrering',async()=>{
  const c=setup();await c.bladSlappUppgift('b','a');
  const doc=c.sparByggDokument('Grupperat prov','save');
  c.state.blad=c.sparUppgifterUrDokument(plain(doc));
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1 a)','1 b)','2.']);
  c.state.blad=c.sparUppgifterUrDokument({tasks:[{bankId:'b',order:1},{bankId:'a',order:0}]});
  assert.deepEqual(plain(c.bladNumrering().map(n=>n.etikett)),['1.','2.']);
});
test('Analys får delarnas egna nivåer, poäng, ämnestaggar och samma gruppering',async()=>{
  const c=setup();await c.bladSlappUppgift('c','a');
  const transfer=plain(c.byggAnalysOverforing());
  assert.deepEqual(transfer.data.tasks.map(t=>t.level),[1,3,1]);
  assert.deepEqual(transfer.data.tasks.map(t=>t.areas),[['area0'],['area2'],['area3']]);
  assert.equal(transfer.data.tasks[0].source.documentGroup,transfer.data.tasks[1].source.documentGroup);
  const a=vm.createContext({state:{tasks:transfer.data.tasks},validTasks:()=>transfer.data.tasks,nextId:100,
    partLevel:(p,t)=>p.level||t.level,commitBuild:()=>{}});
  load(a,analysis,['letter','taskNo','partCode','dupTask']);
  assert.deepEqual(transfer.data.tasks.map(t=>a.taskNo(t)),['1a','1b',2]);
  assert.equal(a.partCode(1,0,1),'1b');
  assert.equal(a.partCode(0,1,2),'1a.b');
  a.dupTask(0);
  assert.deepEqual(plain(a.state.tasks.map(t=>a.taskNo(t))),['1a','1b',2,3]);
  assert.ok(!a.state.tasks[2].source.documentGroup);
});
test('Långa grupper fortsätter med aa) efter z)',()=>{
  const c=setup();c.state.blad=Array.from({length:28},(_,i)=>({id:String(i),_delgrupp:'g'}));
  assert.equal(c.bladNumrering()[25].etikett,'1 z)');
  assert.equal(c.bladNumrering()[26].etikett,'1 aa)');
});

test('Till analys hämtar valt sparat dokument när en annan kurs har samma uppgifts-ID',async()=>{
  const c=setup(), före=plain(c.state.blad);
  c.KURSER=[{id:'annan',titel:'Annan kurs'}];
  c.läsKursdata=async()=>({bank:[{id:'a',kap:1,omr:'rörelse',niva:'A',poang:'0/0/3',t:'Sparad kurs'}],omr:{1:{rörelse:'Rörelse'}}});
  let överfört;
  c.localStorage={setItem:(_,v)=>{överfört=JSON.parse(v);}};
  c.window={location:{}};c.APP_ROOT='/';c.ANALYS_TRANSFER_KEY='test';c.sparAutosparaNu=()=>{};
  load(c,html,['analyseraSparatDokument']);
  await c.analyseraSparatDokument({course:'annan',tasks:[{bankId:'a'}],settings:{title:'Mitt sparade blad',className:'TE2'}});
  assert.equal(överfört.data.testName,'Mitt sparade blad');
  assert.equal(överfört.className,'TE2');assert.equal(överfört.courseName,'Annan kurs');
  assert.deepEqual(överfört.data.tasks[0].areas,['Rörelse']);
  assert.equal(överfört.data.tasks[0].parts[0].max,3);
  assert.deepEqual(plain(c.state.blad),före);
  assert.equal(c.window.location.href,'/analys/?from=uppgiftslabbet');
  assert.doesNotMatch(html,/<button[^>]+id="tillAnalys"/);
});

test('delrubriken följer gruppen, sparas och påverkar inte originalen',async()=>{
  const c=setup(),bank=plain(c.DB.bank);
  await c.bladSlappUppgift('b','a');
  c.bladSattDelrubrik(0,'Huvudräkning');
  c.bladOrdnaDelar([1,0]);
  c.bladNormaliseraGrupper();
  assert.equal(c.bladDelrubrik(c.state.blad[0]),'Huvudräkning');
  assert.equal(c.bladDelrubrik(c.state.blad[1]),'');
  c.bladFlyttaGrupp(0,1);
  c.state.blad=c.sparUppgifterUrDokument(c.sparByggDokument('Test'));
  assert.equal(c.bladDelrubrik(c.state.blad[1]),'Huvudräkning');
  c.bladTaBort([1]);
  c.bladNormaliseraGrupper();
  assert.equal(c.bladDelrubrik(c.state.blad[1]),'Huvudräkning');
  c.bladSattDelrubrik(0,'Enheter');
  c.bladTaBort([0]);
  assert.equal(c.bladDelrubrik(c.state.blad[0]),'Huvudräkning');
  assert.deepEqual(plain(c.DB.bank),bank);
});
