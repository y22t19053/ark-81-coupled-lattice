/* Offline smoke test for this repository's trusted inline page script.
   Supply a minimal DOM and a fixed device clock, never a network or real storage. */
'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/../index.html','utf8');
const source=html.split('<script>')[1].split('</script>')[0];
const elements={},saved=[],printed=[],translations=[],links=[{},{}];
const ctx={clearRect(){},arc(){},beginPath(){},stroke(){},fill(){},fillRect(){},
 fillText(t){printed.push(t)},measureText(t){return {width:t.length*20}}};
function element(){return {children:[],value:'',textContent:'',hidden:false,
 setAttribute(k,v){this[k]=v},replaceChildren(){this.children=[]},append(...items){this.children.push(...items)},
 scrollIntoView(){},getContext(){return ctx},toBlob(){},click(){},remove(){}}}
for(const match of html.split('<script>')[0].matchAll(/\bid="([^"]+)"/g)){
 assert.equal(elements[match[1]],undefined,'duplicate ID '+match[1]);elements[match[1]]=element()
}
for(const m of html.split('<script>')[0].matchAll(/data-l="([^"]+)"/g))translations.push({dataset:{l:m[1]}});
const document={getElementById:id=>elements[id],createElement:element,documentElement:{},
 querySelectorAll:s=>s==='.submit'?links:translations,addEventListener(){}};
let raw=null,clock=Date.parse('2026-12-30T01:00:00Z');
class MockDate extends Date{constructor(...args){super(...(args.length?args:[clock]))}static now(){return clock}}
const context=vm.createContext({document,location:new URL('https://example.org/?lang=en#challenge'),
 localStorage:{getItem(){return raw},setItem(k,s){raw=s}},navigator:{language:'en'},
 history:{replaceState(){}},requestAnimationFrame:f=>f(),setInterval(){},Date:MockDate,URLSearchParams,URL,
 capture:(v,f)=>saved.push([v,f]),Blob:class{constructor(parts){this.data=parts.join('')}}});
const run=code=>vm.runInContext(code,context);
run(source);run('savefile=capture');
assert.ok(translations.every(t=>t.textContent));
assert.equal(elements.wins.value,'33 / 81');
function set(a){run('values='+JSON.stringify(a)+';sim()')}
set([0,0,0]);assert.equal(elements.wins.value,'80 / 81');
set([1,1,1]);assert.equal(elements.liveCount.textContent,'0 / 81');
for (const [mode,step] of [['coarse',.1],['fine',.02]]) {
 const data=JSON.parse(fs.readFileSync(__dirname+'/../challenge/'+mode+'.json'));
 run('chooseStep('+step+')');
 const counts=new Map();
 for(const item of data.solutions)counts.set(item.win.join(','),(counts.get(item.win.join(','))||0)+1);
 for(const item of data.solutions){
  set(item.p);
  assert.equal(run('profile.wins.join(",")'),item.win.join(','));
  assert.equal(run('tally().join("/")'),counts.get(item.win.join(','))+'/'+data.hits);
 }
 printed.length=0;run('card(true)');assert.ok(printed.some(t=>t.includes(' of '+data.hits+' winning ')));
}
function enter(alias,p,why){
 elements.name.value=alias;elements.name.oninput();elements.prob.value=String(p);elements.why.value=why;
 elements.entry.onsubmit({preventDefault(){}});clock+=1000;
}
enter('one',54,'private-1');enter('two',67,'private-2');
assert.equal(JSON.parse(raw).length,2);
assert.equal(elements.list.children.length,1);
elements.export.onclick();
assert.ok(!saved.at(-1)[0].data.includes('private-1'));assert.ok(saved.at(-1)[0].data.includes('private-2'));
run('select(0)');assert.ok(links.every(l=>l.hidden));assert.equal(elements.headline.textContent,'Practice forecasts');
run('select(20)');assert.ok(links.every(l=>!l.hidden));assert.match(elements.roundDetails.textContent,/10:00 UTC/);
clock=Date.parse('2026-12-31T10:00:00Z');run('timing()');assert.match(elements.edition.textContent,/CLOSED/);
elements.lang.onclick();assert.match(elements.edition.textContent,/封盘/);
clock=Date.parse('2027-04-01T00:00:00Z');run('timing()');assert.equal(elements.save.disabled,true);
run('select(0)');assert.equal(elements.save.disabled,false);
raw='broken';enter('three',12,'local only');assert.equal(raw,'broken');assert.equal(run('storage'),false);
console.log('Passed 711 winning settings, cards, local aliases, broken-storage handling and deadline transitions.');
