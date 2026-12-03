import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';
import { createRequire } from 'node:module';
import { mkdtemp, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { homedir, tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
const exec=promisify(execFile);
const root=await mkdtemp(join(process.argv[2] || tmpdir(),'tour-check-'));
const fixtures=new Map([['/','<a id="preview" href="/preview">Preview</a>'],['/preview',
  '<style>body{height:1800px} #menu{padding:12px;font-size:20px}</style><button id="menu" aria-expanded="false" aria-controls="panel">Details</button><div id="panel" hidden>More detail</div><script>const m=document.querySelector("#menu"),p=document.querySelector("#panel");m.onclick=()=>{p.hidden=!p.hidden;m.setAttribute("aria-expanded",String(!p.hidden))}; onkeydown=e=>{if(e.key==="Escape"){p.hidden=true;m.setAttribute("aria-expanded","false");m.focus()}}</script>']]);
const server=createServer((req,res)=>{res.setHeader('Content-Type','text/html');res.end(fixtures.get(new URL(req.url, 'http://127.0.0.1').pathname)||'');});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const url='http://127.0.0.1:'+server.address().port;
const script=fileURLToPath(new URL('../scripts/benchmark-tour.mjs', import.meta.url));
const run=(...args)=>exec(process.execPath,[script,root,...args],{timeout:35000});
const journal=async()=>(await readFile(join(root,'journal.jsonl'),'utf8')).trim().split('\n').map(JSON.parse);
const codex=process.env.CODEX_HOME||join(homedir(),'.codex');
const tooling=process.env.WEBSITE_TOUR_PLAYWRIGHT||(await readFile(join(codex,'website-art-direction-playwright.txt'),'utf8')).trim();
const require=createRequire(join(tooling,'package.json'));
const {chromium}=require('playwright');
try{
 await run('start',url,'user');
 assert.equal(JSON.parse((await run('status')).stdout).driver,'user');
 await assert.rejects(run('capture','#preview'),/The user drives/);
 const session=JSON.parse(await readFile(join(root,'tour.json'),'utf8'));
 const controller=await chromium.connectOverCDP('http://127.0.0.1:'+session.port,{noDefaults:true});
 try{
   const page=await controller.contexts()[0].newPage();
   await page.goto(url+'/preview?fixture=private-query');
   const cdp=await controller.newBrowserCDPSession();
   await cdp.send('Target.createTarget',{url:url+'/other-window',newWindow:true});
   await cdp.detach();
   await page.locator('#menu').click();
 } finally {await controller.close();}
 const watched=(await run('watch','1')).stdout;
 assert.match(watched,/\/preview/);
 assert.doesNotMatch(watched,/private-query|other-window/);
 const options=JSON.parse((await run('tabs')).stdout);
 const chosen=options.find(tab=>tab.source===url+'/preview');
 assert.ok(chosen && !chosen.selected);
 await assert.rejects(run('select',chosen.id),/The user drives/);
 const note=join(root,'note.txt');
 await writeFile(note,'I like the simple details control.');
 await run('note',note,url+'/preview');
 await run('handoff','agent');
 await run('select',chosen.id);
 const first=JSON.parse((await run('capture','#menu','screenshot','rules')).stdout);
 assert.equal(first.source,url+'/preview');
 assert.equal(first.panel,true);
 assert.ok(first.matchedRules.some(rule=>rule.selectors.includes('#menu')));
 const plan=join(root,'check.json');
 await writeFile(plan,JSON.stringify({steps:[{target:'#menu',press:'Escape',expect:{expanded:'false',panel:false,focused:true}},{target:'#menu',click:'#menu',expect:{expanded:'true',panel:true}}]}));
 assert.equal(JSON.parse((await run('check',plan)).stdout).verdict,'verified');
 await writeFile(plan,JSON.stringify({steps:[{target:'#menu',expect:{expanded:'false'}}]}));
 await assert.rejects(run('check',plan));
 await run('handoff','user');
 await assert.rejects(run('go',url),/The user drives/);
 await run('handoff','agent');
 await run('end');
 assert.equal(JSON.parse((await run('status')).stdout).status,'ended');
 const events=await journal();
 assert.ok(events.some(e=>e.type==='user-opinion'));
 assert.ok(events.some(e=>e.type==='agent-check'&&e.verdict==='failed'));
 assert.ok(events.some(e=>e.type==='end'));
 console.log('Verified visible Chrome start, same-tab state, both handoff directions, tab scope, private URL stripping, note separation, passed and failed checks, capture and clean close.');
}finally{
 server.close();
 try {
   const state=JSON.parse(await readFile(join(root,'tour.json'),'utf8'));
   if(state.status==='active'){
     const browser=await chromium.connectOverCDP('http://127.0.0.1:'+state.port,{timeout:1500,noDefaults:true});
     const exit=await browser.newBrowserCDPSession();
     await exit.send('Browser.close');
     await browser.close();
   }
 }catch(error){ if(error.code!=='ENOENT')console.error(error.message); }
}
