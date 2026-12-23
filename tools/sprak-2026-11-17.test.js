'use strict';
/* Språkgranskningen 2026-11-17 (agent/SPRAKGRANSKNING_2026-11-17.md). Uppgiftstexterna skrivs som lärarens egna
   prov och skrivs om för hand, område för område. Rättningsinstruktioner (tecken, positiv riktning, svarsform)
   ligger i fältet kgInstruktion, som bara Kunskapsgymmet visar. Enheten visas i Kunskapsgymmet via svarEnhet.
   Testet kontrollerar de områden som är klara, så att AI-mönstren inte kommer tillbaka. */
const {test}=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
function bank(file,key){const c={window:{}};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'..',file),'utf8'),c);return c.window[key];}

const KLARA={ 'uppgiftermatf1.js|BANKMATF1':['venndiagram','mangdlara_grund','mangdoperatorer','mult_add_principen','ladprincipen','permutationer','kombinationer','binomialsatsen','kombinatorik_sannolikhet','delbarhet_primtal','gemensamma_faktorer','talbaser','kongruens','inledning_talfoljder','aritm_geom_talfoljder','talfoljder_tillampningar','rekursionsformler','induktionsbevis','indirekta_bevis','direkta_bevis','partiell_integration','generaliserade_integraler','forandringshastigheter','linjar_approximation','integraler_area','repetition_derivator','vad_ar_diffekv','verifiering','homogena_forsta','tillvaxt_begransning','forandringsmodeller','inhomogena_forsta','inhomogena_andra','homogena_andra','riktningsfalt_euler'], 'uppgiftermato2.js|BANKMATO2':['enhetscirkeln_trianglar','enhetscirkeln_formler','dubbla_vinkeln','additionsformler','trig_identiteter','trig_ekv_formler','asinx_bcosx','trig_grundekvationer','trig_problemlosning_1','kurvor_radianer','sinus_cosinuskurvor','trig_problemlosning_2','tan_kurvan','radianbegreppet','cirkelsektorn','kort_om_derivator','kvotregeln','produktregeln','derivata_sammansatta','exp_log_derivata','derivatan_sin_cos','derivata_problemlosning','forandringshastigheter','grafer_derivator','olika_grafer','kurvor_asymptoter','sneda_asymptoter','integraler_primitiva','areor_mellan_kurvor','grafiska_metoder','integraler_areor','integraler_storheter','sannolikhetsfordelning','skivmetoden','imaginara_tal','konjugat_raknesatt','avlasa_rita','komplexa_vektorer','mult_div_polar','polar_form','eulers_formel','ekvationen_zn','de_moivre','polynomekv_hogre','polynomdivision','andragradsekv_komplexa','faktorsatsen','sinusformad_kurva','forskjutna_kurvor'], 'uppgiftermato1.js|BANKMATO1':['polynom','funktioner','forkorta_rationella','tangent_sekant','absolutbelopp','faktorisera_polynom','gransvarde','polynomekvationer','rationella_ekvationer','algebra_polynom','rakna_rationella','kontinuitet','polynomfunktioner','rationella_uttryck','andringskvoter','derivata_potens','tangenter','derivata_a_x','begreppet_derivata','naturliga_logaritmer','talet_e','numerisk_derivering','exp_tillampningar','derivatans_definition','deriveringsregler','derivata_polynom','andraderivatan','extrempunkter','derivatan_och_grafen','problemlosning_derivata','derivata_exponential','primitiva','storsta_minsta','integralberakning','integral_tillampningar','extremvarde_modellering','primitiva_villkor','fler_extremvarde','integral_area','enhetscirkeln','cosinussatsen','trig_tillampningar','linjar_optimering','geometriska_summor','areasatsen','trig_ratvinkliga','sinussatsen_tva_fall','trig_ekvationer','sinussatsen','deriverbarhet'], 'uppgifterma2.js|BANKMA2':['multiplicera_parenteser','konjugatregeln','rata_linjens_ekvation','bestamma_linjara_funktioner','linjara_representationer','kvadreringsreglerna','linjara_ekvationssystem','substitutionsmetoden','additionsmetoden','grafisk_losning_ekvationssystem','speciella_ekvationssystem','ekvationssystem_tre_obekanta','ekvationssystem_tillampningar','faktorisering','enkla_andragradsekvationer','losningsformel_andragrad','andragradsfunktioner','andragradsfunktion_graf','fran_graf_till_formel','symmetrilinje_extrempunkt','exponentialfunktioner','exponentialgraf','logaritmbegreppet','exponentialekvationer','regressionsanalys_olika_modeller','rotekvationer','kvadratkomplettering','funktionsskrivsatt_rep','andragradsekvationer_tillampningar','samband_roter_koefficienter','andragradsfunktioner_tillampningar','logaritmlagar','jamfora_exponential_potens','mer_om_andragradsekvationer','nollproduktmetoden','potensregler','potensekvationer','potensfunktioner','geometriska_begrepp_definitioner','yttervinkelsatsen','randvinkel_medelpunkt','pythagoras','avstandsformeln_mittpunktsformeln','likformighet','topptriangel_transversal','kordasatsen_biskarningssatsen','sats_bevis','koordinatgeometri_problemlosning','bevis_likformighet','geometri_problemlosning','lagesmatt','kvartiler_percentiler','ladagram','standardavvikelse','normalfordelat_material','normalfordelning_digitala_verktyg','linjar_regression','korrelation_koefficient','ekonomiprogrammet','vard_omsorgsprogrammet','vvs_fastighetsprogrammet','samhallsvetenskapsprogrammet','tabeller_diagram'], 'uppgifter2.js|BANK2':['cirkel','kast','fjadrar','svangningar','pendlar','vagrorelser','staende_vagor','ljud_horsel','ljudvagor','interferens','elektriska_falt','magnetism','orsted','laddade_partiklar','jordens_magnetfalt','induktion','induktion_ledare','vaxelstrom','vaxelstrom_spole_kondensator','kast_elfalt','spolar','em_vagor','vagrorelselara','temperaturstralning','straloptik','ljus_partikelstrom','de_broglie','atomstruktur','farg_ljusstyrka','exoplaneter','stjarnornas_utveckling','kosmologi','avstandsmatning','magnituder','tidsdilatation','langdkontraktion','relativistisk_energi'], 'uppgifter.js|BANK':['rorelsemangd','kollisioner','rorelseenergi','arbete','effekt','blandat_energi','tyngdkraft','aktivitet','em_stralning','fission','fusion','fyra_krafterna','karnreaktioner','medicinska_metoder','nuklider','sonderfall','standardmodellen','straldoser','stralning_materia','tryck','vatsketryck','arkimedes','gaslagen','varme','fasandring','enheter','medelhastighet','densitet','matnogg','vektorer','st_diagram','acceleration','vt_diagram','at_diagram','konstacc','kraftvektorer','newton1','newton2','newton3','normalkraft','gravitation','fjadrar','friktion','lutande_plan','moment','blandat_kraft','laddning','coulomb','strom','kretsar','multimeter','seriekoppling','parallellkoppling','kopplingar','falt','potential'], 'uppgifterma1.js|BANKMA1':['enhetsbyten','prefix','tiopotenser_prefix','proportionalitet_grunder','brakform','forhallanden','brakrakning','negativa_tal','tal_rakneordning','decimaltal_positionssystem','avrundning','overslag_grunder','andelar','algebraiska_uttryck','ekv_brak','ekv_flera_variabeltermer','ekv_parenteser','ekv_problemlosning','faktorisering','forenkla_uttryck','formler','intervall','linjara_ekvationer','linjara_olikheter','monster_samband','multiplicera_uttryck','funktionsbegreppet','definitionsmangd_vardemangd','representationer','grafisk_ekvationslosning','jamfora_modeller','linjara_funktioner','rata_linjens_ekvation','bestamma_linjar_funktion','exponentialfunktioner','potensfunktioner','potensregler','potensekvationer','procent','index','forandringsfaktor','upprepade_forandringar','genomsnittlig_forandring','ranta','amortering','omkrets_area','volym','kvadratrotter','pythagoras','sinus_cosinus_tangens','arcusfunktioner','strackor_vinklar','koordinatgeometri','vektorer','vektor_addition_subtraktion','vektor_absolutbelopp','vektor_skalar','grundlaggande_sannolikhet','oberoende_handelser','beroende_handelser','komplementhandelse','sannolikhet_flera_steg','risk_sakerhet','korrelation','urvalsmetoder','signifikans','kalkylprogram','samhallsliv','programmering','proportionalitet_yrke','skala_likformighet','matning_enheter','uppskattning_overslag','matfel_felmarginal','spill_svinnostnad','kostnadsberakningar','sakerhetsmarginaler','yrkesformler','yrkesverktyg'] };

/* ”från vila” är tillåtet sedan 2026-12-04: läraren skriver det själv (korpusjämförelsen i SPRAKOMSKRIVNING_INSTRUKTION.md). */
const FORBJUDET=[
 [/[Vv]älj ett alternativ/,'Välj ett alternativ'],[/[Mm]arkera det korrekta/,'Markera det korrekta alternativet'],
 [/\(Svara /,'(Svara …)'],[/[Ss]vara med (tre|två|en) (värdesiffr|decimal)/,'precisionskrav'],
 [/\b(?:[Ee]n|[Ee]tt|[Tt]vå|[Tt]re) (?:[a-zåäö]+ )?[a-zåäö]+ på [\d ,]+ ?(kg|g|ton)\b/,'"en kloss på 2 kg" (bestämd form som "lådan på 20 kg" pekar ut ett föremål och får stå)'],[/\b[Vv]ågrät|\b[Ll]odrät/,'vågrät/lodrät'],
 [/[Pp]ositiva? riktning/,'positiv riktning'],[/[Mm]ed tecken\b|[Aa]nge tecken\b/,'med tecken'],
 [/andra krafters impuls|den korta stöten/,'stöt-förbehåll'],[/[Rr]äkna (bara )?på /,'Räkna på …'],[/[Ss]ammanlagd/,'sammanlagd'],
 [/[Bb]ortse från andra krafters/,'Bortse från andra krafters …'],[/[Ee]ndast .{0,40} verkar|[Bb]ara .{0,40} verkar/,'Endast … verkar'],
 [/utan tecken|\bentydigt\b/,'modellspråk'],[/[Mm]iniräknare får användas|[Bb]ehåll oavrundade|[Ff]ördjupning utanför/,'metatext'],
];
/* I matematik är 'lodrät linje' och 'vågrät mark' lärarens egna ord (korpus); de två fysikreglerna gäller bara Fy1 och Fy2. */
const BARA_FYSIK=new Set(FORBJUDET.map(x=>x[1]).filter(n=>/^vågrät|^"en kloss/.test(n)));
const synlig=h=>String(h||'').replace(/<svg[\s\S]*?<\/svg>/g,' ').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');

test('klara områden har uppgiftstexter utan AI-mönster',()=>{
 const fel=[];
 for(const [nyckel,omraden] of Object.entries(KLARA)){
  const [fil,glob]=nyckel.split('|');
  for(const u of bank(fil,glob).filter(u=>omraden.includes(u.omr))){
   const texter=[['t',u.t],['spelIntro',u.spelIntro],...(u.spelDelar||[]).flatMap((d,i)=>[[`del${i} t`,d.t],[`del${i} fraga`,d.fraga]])];
   for(const [falt,txt] of texter) for(const [rx,namn] of FORBJUDET) if(!(BARA_FYSIK.has(namn)&&!/^uppgifter2?\.js$/.test(fil))&&rx.test(synlig(txt))) fel.push(`${u.id} ${falt}: ${namn}`);
  }
 }
 assert.deepEqual(fel,[]);
});

test('kgInstruktion är kort och står inte i uppgiftstexten',()=>{
 for(const [nyckel,omraden] of Object.entries(KLARA)){
  const [fil,glob]=nyckel.split('|');
  for(const u of bank(fil,glob).filter(u=>omraden.includes(u.omr))){
   for(const x of [u,...(u.spelDelar||[])]) if(x.kgInstruktion){
    assert.equal(typeof x.kgInstruktion,'string',u.id);/* 2026-11-23: svarsinstruktioner för a), b), c) samlas här, därför högre gräns */assert.ok(x.kgInstruktion.length<320,u.id);
    assert.ok(!String(x.t||'').includes(x.kgInstruktion),u.id);
    // Användarbeslut 2026-11-17: "svara med tecken" skrivs inte, eleverna förstår det själva.
    assert.doesNotMatch(x.kgInstruktion,/tecken/i,u.id);
   }
  }
 }
});

test('pilotexempel: Fy1 rörelsemängd skrivet som lärarens prov',()=>{
 const fy=bank('uppgifter.js','BANK'),q=id=>fy.find(u=>u.id===id);
 assert.match(q('5.277').t,/En boll med massan 0,20 kg rör sig med farten 8,0 m\/s\. Hur stor rörelsemängd har bollen\?/);
 // Negativt svar: tecknet krävs bara i Kunskapsgymmet.
 assert.equal(q('5.282').rättSvar,-8.1);assert.doesNotMatch(q('5.282').t,/positiv|tecken/);assert.equal(q('5.282').kgInstruktion,'Höger räknas som positiv riktning.');
 assert.equal(q('5.32').spelDelar[1].kgInstruktion,'Höger räknas som positiv riktning.');assert.ok(!q('5.32').spelDelar[0].kgInstruktion);
 // Formel ur frågan, svarsformen a·10⁻²¹ bara i Kunskapsgymmet och pappersfacit med hela svaret.
 assert.doesNotMatch(q('5.158').t,/p = mv/);
 assert.match(q('5.16').spelDelar[1].kgInstruktion,/a · 10⁻²¹/);assert.doesNotMatch(q('5.16').t,/talet a/);assert.match(q('5.16').s,/3,35 · 10⁻²¹ kg·m\/s/);
 // Lösningen hör inte hemma i frågan.
 assert.doesNotMatch(q('5.392').t,/Kraft · stopptid/);
});

test('Ma1: fristående geometrikort ger rätt underlag och papperet visar valen',()=>{
 const ma1=bank('uppgifterma1.js','BANKMA1'),q=id=>ma1.find(u=>u.id===id);
 const triangel=q('4.38'),delB=triangel.spelDelar.find(d=>d.etikett==='b');
 for(const text of [triangel.t,delB.t]) assert.match(text,/kateterna (?:är )?8 och 15/);
 assert.equal(triangel.rättSvar[1],Math.hypot(8,15));
 for(const d of q('4.167').spelDelar){
  for(const matt of ['28°','30 m','41°']) assert.ok(d.t.includes(matt),d.etikett);
  assert.doesNotMatch(d.t,/<p>[^<]*<p>/);
 }
 for(const id of ['4.85','4.116','4.226','4.508','4.761','4.798']){
  const u=q(id);assert.equal(u.visaAlternativ,true,id);assert.ok(u.alternativ.length>=2,id);
 }
});

test('Ma1: sannolikhetsuppgifter godtar rätt avrundning och skiljer den från grannvärdena',()=>{
 const ma1=bank('uppgifterma1.js','BANKMA1');
 for(const [id,del,exakt,decimaler] of [
  ['5.561',0,132/480,2],
  ['5.568',0,25/216,3],
  ['5.568',1,27/216,3],
  ['5.569',0,130/600,3],
 ]){
  const u=ma1.find(q=>q.id===id);
  const svar=[].concat(u.rättSvar)[del], tolerans=[].concat(u.tolerans)[del];
  const steg=10**-decimaler, avrundat=Math.round(exakt/steg)*steg;
  for(const varde of [exakt,avrundat]) assert.ok(Math.abs(svar-varde)<=tolerans+1e-12,id);
  for(const varde of [avrundat-steg,avrundat+steg]) assert.ok(Math.abs(svar-varde)>tolerans+1e-12,id);
 }
});
