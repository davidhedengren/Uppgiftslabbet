'use strict';
// Räknar om varje led i facit som bara består av tal: "12\\cdot3 \\approx 36". Används av testet för omgång 313.
// avvikelser(bank) ger de led där nästa tal inte är det föregående avrundat till de skrivna siffrorna.
// Större avvikelser än 3 % är enhetsbyten (1 h = 60 min) och hoppas över.
function tolka(src){ // LaTeX -> JS-uttryck eller null
 let s=src.replace(/\{,\}/g,'.').replace(/\\left|\\right|\\big|\\Big|\\bigg|\\displaystyle/g,'').replace(/\\[,;!: ]|~|\u00a0/g,'').replace(/−/g,'-');
 s=s.replace(/\\(?:mathrm|text|textrm)\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}(\^\{?-?\d\}?)?/g,'').replace(/\\mathrm\s*[A-Za-zΩ]/g,'').replace(/\\%/g,'');
 s=s.replace(/\\[dt]?frac(\d)(\d)/g,'\\frac{$1}{$2}').replace(/\\[dt]frac/g,'\\frac').replace(/\\frac\s*(\d)\s*\{/g,'\\frac{$1}{').trim();
 let i=0;const ws=()=>{while(s[i]===' '||s[i]==='\n'||s[i]==='\r')i++};
 const grupp=()=>{ws();if(s[i]!=='{'){const c=s[i];if(/\d/.test(c)){i++;return +c}throw 0}i++;const v=summa();ws();if(s[i]!=='}')throw 0;i++;return v};
 function summa(){ws();let neg=false;if(s[i]==='-'){neg=true;i++}else if(s[i]==='+')i++;let v=prod();if(neg)v=-v;for(;;){ws();if(s[i]==='+'){i++;v+=prod()}else if(s[i]==='-'){i++;v-=prod()}else return v}}
 function prod(){let v=pot();for(;;){ws();if(s.startsWith('\\cdot',i)){i+=5;ws();let n=false;if(s[i]==='-'){n=true;i++}const u=pot();v*=n?-u:u}else if(s.startsWith('\\times',i)){i+=6;v*=pot()}else if(s[i]==='/'){i++;v/=pot()}else if(s.startsWith('\\div',i)){i+=4;v/=pot()}else if(/[\d(]/.test(s[i]||'')||s.startsWith('\\pi',i)||s.startsWith('\\sqrt',i)||s.startsWith('\\frac',i)||/^\\(sin|cos|tan|ln|lg|log|arcsin|arccos|arctan)/.test(s.slice(i))||(s[i]==='e'&&!/[a-z]/i.test(s[i+1]||' ')))v*=pot();else return v}}
 function pot(){let v=atom();ws();for(;;){if(s[i]==='^'){if(/^\^\{?\\circ\}?/.test(s.slice(i))){i+=s.slice(i).match(/^\^\{?\\circ\}?/)[0].length;grad=true;v={grad:v};v=v.grad;last='g';}else{i++;const e=grupp();v=Math.pow(v,e)}ws()}else if(s[i]==='!'){i++;let p=1;for(let k=2;k<=v;k++)p*=k;v=p}else return v}}
 let grad=false,last='';
 function atom(){ws();const r=s.slice(i);let m;if(m=r.match(/^\d+(?:\.\d+)?/)){i+=m[0].length;return +m[0]}
  if(s[i]==='('||s[i]==='['){const e=s[i]==='('?')':']';i++;const v=summa();ws();if(s[i]!==e)throw 0;i++;return v}
  if(s[i]==='{'){return grupp()}
  if(r.startsWith('\\frac')){i+=5;const a=grupp(),b=grupp();return a/b}
  if(m=r.match(/^\\sqrt\s*(?:\[(\d)\])?/)){i+=m[0].length;const v=grupp();return Math.pow(v,1/(+(m[1]||2)))}
  if(r.startsWith('\\pi')){i+=3;return Math.PI}
  if(m=r.match(/^\\(arcsin|arccos|arctan|sin|cos|tan|ln|lg|log)(_\{?\d+\}?)?/)){i+=m[0].length;ws();if(m[2])throw 0;let p=1,inv=false;if(s[i]==='^'){i++;p=grupp();if(p===-1){inv=true;p=1}}
   const g0=grad;grad=false;let v;ws();if(s[i]==='-'){i++;v=-arg()}else v=arg();const g=grad;grad=g0;const f=m[1];let u;
   if(f==='ln')u=Math.log(v);else if(f==='lg'||f==='log')u=Math.log10(v);else if(inv||f.startsWith('arc')){u={sin:Math.asin,cos:Math.acos,tan:Math.atan}[f.replace('arc','')](v);u.vinkel=1;vink=true}else u=Math[f](g?v*Math.PI/180:v);return Math.pow(u,p)}
  if(s[i]==='e'&&!/[a-z]/i.test(s[i+1]||' ')){i++;return Math.E}
  throw 0}
 function arg(){let v=pot();ws();while(s[i]&&(/[\d]/.test(s[i])||s.startsWith('\\pi',i)||(s.startsWith('\\cdot',i)&&!grad&&/^\\cdot\s*[\d]/.test(s.slice(i))))){if(s.startsWith('\\cdot',i))i+=5;v*=pot();ws()}return v}
 let vink=false;try{const v=summa();ws();if(i<s.length)return null;return{v,vink,tal:/^-?\d+(\.\d+)?(\\cdot10\^\{?-?\d+\}?)?$/.test(s.replace(/\s/g,'').replace(/\^\{?\\circ\}?/,'')),grad,s}}catch(e){return null}}

const FAKTORER = [1, 100, .01, 1e3, 1e-3, 60, 1 / 60, 3600, 1 / 3600, 3.6, 1 / 3.6, 1e6, 1e-6, 1e9, 1e-9, 1e4, 1e-4, 10, .1,
  1e12, 1e-12, 1e15, 1e-15, 24, 1 / 24, 365, 1 / 365, 180 / Math.PI];

function steget(s) { // värdet av den sista skrivna siffran
  const dec = s.replace(/\\cdot10.*/, '').match(/\.(\d+)/);
  const exp = s.match(/10\^\{?(-?\d+)/);
  let steg = dec ? 10 ** -dec[1].length : 10 ** ((s.match(/0+$/) || [''])[0].length);
  if (exp) steg = (dec ? steg : 1) * 10 ** +exp[1];
  return steg;
}

function avvikelser(bank) {
  const ut = [];
  let led = 0;
  for (const q of bank) {
    if (q.historisk) continue;
    for (const s of [q.s, ...(q.spelDelar || []).map((d) => d.s)]) {
      for (const m of String(s || '').matchAll(/\\\[([\s\S]*?)\\\]|\\\(([\s\S]*?)\\\)/g)) {
        const inre = (m[1] ?? m[2]).replace(/&(amp;)?/g, '').replace(/\\(begin|end)\{(aligned|gathered)\}/g, '')
          .replace(/\\\\(\[[^\]]*\])?\s*(?==|\\approx)/g, ' ');
        for (const rad of inre.split(/\\\\|\\q?quad|\\Rightarrow|\\Leftrightarrow|;(?!\})|,\\?\s/)) {
          const d = rad.split(/(=|\\approx)/);
          let fore = null;
          for (let i = 0; i < d.length; i += 2) {
            const x = tolka(d[i].trim());
            if (x && fore) {
              led++;
              const tal = x.tal ? x.s.replace(/\s/g, '') : null;
              const tol = d[i - 1] === '=' ? Math.abs(x.v) * 1e-6 : tal ? steget(tal) * 0.5001 : Math.abs(x.v) * 0.004;
              const ok = FAKTORER.some((k) => Math.abs(fore.v * k - x.v) <= tol + 1e-15);
              const rel = Math.abs(fore.v - x.v) / Math.abs(x.v || 1);
              if (!ok && rel < 0.03) ut.push([q.id, rad.trim()]);
            }
            fore = x;
          }
        }
      }
    }
  }
  return { led, ut };
}

module.exports = { avvikelser, tolka };
