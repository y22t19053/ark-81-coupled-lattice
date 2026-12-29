// Execute with Node.js. This reads the local HTML as trusted source.
// Default to 11 positions per slider. Use --fine for all 51 positions in [0,1].
'use strict';
const {Worker,isMainThread,parentPort,workerData}=require('node:worker_threads');
const fs=require('node:fs');
const path=require('node:path');
function scan(n,id,workerCount) {
 const code=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
 const start=code.indexOf('  const WAGES'),stop=code.indexOf('const dict=');
 if(start<0||stop<=start)throw Error('ARK engine missing');
 const run=new Function(code.slice(start,stop)+';return (x,y,z)=>scenarios.filter(s=>simulate(s.w,s.s,s.c,s.tr,x,y,z,false).win).map(s=>s.idx+1)')();
 const grids=[],freq=Array(82).fill(0);
 for(let i=id;i<=n;i+=workerCount)for(let j=0;j<=n;j++)for(let k=0;k<=n;k++){
   const p=[i/n,j/n,k/n],win=run(...p);freq[win.length]++;
   if(win.length===41)grids.push({p,win});
 }
 return {freq,grids};
}
if(!isMainThread)parentPort.postMessage(scan(...workerData));
else {
 const n=process.argv.includes('--fine')?50:10,workers=n===50?5:2;
 const jobs=Array.from({length:workers},(_,i)=>new Promise((ok,fail)=>{
   const w=new Worker(__filename,{workerData:[n,i,workers]});
   w.once('message',ok);w.once('error',fail);w.once('exit',code=>{if(code!==0)fail(Error('worker exit '+code))});
 }));
 Promise.all(jobs).then(parts=>{
   const hist=Array.from({length:82},(_,i)=>parts.reduce((s,r)=>s+r.freq[i],0));
   const rows=parts.flatMap(r=>r.grids).sort((a,b)=>a.p[0]-b.p[0]||a.p[1]-b.p[1]||a.p[2]-b.p[2]);
   if(hist.reduce((a,b)=>a+b)!==(n+1)**3||hist[41]!==rows.length)throw Error('incomplete scan');
   console.log(JSON.stringify({range:[0,1],step:1/n,settings:(n+1)**3,trajectories:81*(n+1)**3,
     hits:rows.length,patterns:new Set(rows.map(r=>String(r.win))).size,counts_by_wins:hist,solutions:rows}));
 }).catch(e=>{console.error(e);process.exitCode=1});
}
