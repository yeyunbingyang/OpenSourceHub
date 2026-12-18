const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true});
 try{
 const page=await browser.newPage({viewport:{width:1440,height:900},acceptDownloads:true}),errors=[];
 page.on('pageerror',e=>errors.push(e.message));await page.route(/^https?:\/\//,r=>r.abort());
 const root=pathToFileURL(path.resolve('index.html')).href;
 await page.goto(root+'#reports');await page.getByRole('heading',{name:'GitHub 热门项目',exact:true}).waitFor();
 const data=await page.evaluate(()=>JSON.parse(document.getElementById('bundle').textContent).intelligence);
 const registry=JSON.parse(fs.readFileSync('registry.json','utf8'));
 assert(data.latest&&data.reports.length>=3,'real archived report required');
 const boards=[['daily','trending-daily','GitHub 日榜'],['weekly','trending-weekly','GitHub 周榜'],['monthly','trending-monthly','GitHub 月榜'],['new','new-repositories','GitHub 新项目'],['stars','stars-top100','GitHub Stars 总榜']];
 assert.equal(await page.locator('.rail-btn[data-rtab]').count(),6);
 assert.equal(await page.getByText('情报来源',{exact:true}).count(),0);
 fs.mkdirSync('verification/intelligence',{recursive:true});
 await page.screenshot({path:'verification/intelligence/reports-desktop.png',fullPage:true});
 for(const [key,source,title] of boards){
   await page.locator('.rail-btn[data-rtab="'+key+'"]').click();
   await page.getByRole('heading',{name:title,exact:true,level:2}).waitFor();
   const allItems=data.latest.sources[source].snapshot.items;
   const items=key==='new'?allItems.slice(0,50):allItems;
   const expected=items.length;
   assert.equal(await page.locator('.b-card').count(),expected,'board card count '+key);
   assert.equal(Number(await page.locator('.rail-btn[data-rtab="'+key+'"] .cnt').innerText()),expected,'board sidebar count '+key);
   if(key==='new'&&allItems.length>50){
     const excluded=allItems[50].repository;
     await page.locator('#report-q').fill(excluded);
     assert.equal(await page.locator('.b-card h3 a').filter({hasText:excluded}).count(),0,'excluded rank must stay excluded under search');
     await page.locator('#report-reset').click();
   }
   for(const [index,item] of items.entries()){
     const card=page.locator('.b-card').nth(index);
     if(item.analysis?.overview){
       assert.equal(await card.locator('.desc').textContent(),item.analysis.overview,'direct research overview '+key);
       assert.equal(await card.locator('details').getAttribute('open'),null);
     }else{
       const registered=registry.resources.find(resource=>resource.id===data.resource_map[item.repository.toLowerCase()]);
       assert.equal(await card.locator('.desc').textContent(),registered?.summary||registered?.description||item.description||'暂无项目说明','description fallback '+key);
       assert.equal(await card.locator('.summary-missing').count(),registered?.summary||registered?.description?0:1);
     }
   }
   if(key==='monthly')assert((await page.locator('#report-board-top .sub').innerText()).includes('github.com/trending?since=monthly'));
 }
 await page.locator('#report-q').fill('zz-no-matching-project-999');await page.getByText('暂无匹配项目',{exact:true}).waitFor();
 assert.equal(await page.evaluate(()=>document.activeElement?.id),'report-q','search keeps focus');
 await page.locator('#report-reset').click();assert.equal(await page.locator('.b-card').count(),data.latest.sources['stars-top100'].snapshot.items.length);
 await page.locator('.rail-btn[data-rtab="daily"]').click();
 const candidate=page.locator('[data-candidate]').first();
 if(await candidate.count()){const p=page.waitForEvent('download');await candidate.click();const d=await p;assert.equal(d.suggestedFilename(),'candidate-url.txt');assert(/^https:\/\/github\.com\//.test(fs.readFileSync(await d.path(),'utf8')))}
 await page.locator('.rail-btn[data-rtab="archive"]').click();await page.getByRole('heading',{name:'历史报告',exact:true,level:2}).waitFor();
 assert(await page.evaluate(()=>document.querySelector('#report-search').hidden),'search hidden in archive');
 for(const period of ['daily','weekly','monthly']){
   await page.locator('[data-archive="'+period+'"]').click();
   await page.locator('.archive-card h3 a').first().click();await page.locator('#report-export').waitFor();
   const reportId=decodeURIComponent(new URL(page.url()).hash.slice('#report/'.length));
   for(const [index,item] of data.details[reportId].projects.entries()){
     if(item.analysis?.overview)assert.equal(await page.locator('.b-card').nth(index).locator('.desc').textContent(),item.analysis.overview,'archived direct overview');
   }
   assert.equal(await page.getByRole('heading',{name:'媒体与社区资讯',exact:true}).count(),0);
   assert.equal(await page.getByRole('heading',{name:'来源与采集质量',exact:true}).count(),0);
   const pending=page.waitForEvent('download');await page.locator('#report-export').click();const d=await pending;
   assert(d.suggestedFilename().endsWith('.md'));assert(fs.readFileSync(await d.path(),'utf8').includes('采集质量'));
   await page.goto(root+'#reports');await page.locator('.rail-btn[data-rtab="archive"]').click();
 }
 await page.setViewportSize({width:390,height:844});await page.goto(root+'#reports');await page.getByRole('heading',{name:'GitHub 热门项目',exact:true}).waitFor();
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'mobile report overflow');
 await page.screenshot({path:'verification/intelligence/reports-mobile.png',fullPage:true});
 await page.goto(root+'#home');await page.getByRole('heading',{name:'探索开源世界'}).waitFor();assert.equal(await page.locator('#category-nav a').count(),13);assert.deepEqual(errors,[]);
 console.log('REPORT BROWSER PASS: sidebar boards, five modules, search focus, history archive, Markdown, mobile, V06 home, offline.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
