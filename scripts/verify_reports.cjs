const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true});
 try{
 const page=await browser.newPage({viewport:{width:1440,height:900},acceptDownloads:true}),errors=[];
 page.on('pageerror',e=>errors.push(e.message));await page.route(/^https?:\/\//,r=>r.abort());
 const root=pathToFileURL(path.resolve('index.html')).href;
 await page.goto(root+'#reports');await page.getByRole('heading',{name:'发现报告',exact:true}).waitFor();
 const data=await page.evaluate(()=>JSON.parse(document.getElementById('bundle').textContent).intelligence);
 assert(data.latest&&data.reports.length>=3,'real archived report required');assert(data.latest.summary.attempted_sources===10);
 await page.screenshot({path:'verification/intelligence/reports-desktop.png',fullPage:true});
 await page.locator('.report-tabs [data-rtab="github"]').click();
 for(const p of ['weekly','monthly','stars'])await page.locator('[data-rperiod="'+p+'"]').click();
 assert(await page.locator('.report-entry').count()>0);
 await page.locator('#report-q').fill('zz-no-matching-project-999');await page.getByText('暂无匹配项目',{exact:true}).waitFor();
 await page.locator('#report-reset').click();
 const candidate=page.locator('[data-candidate]').first();
 if(await candidate.count()){const p=page.waitForEvent('download');await candidate.click();const d=await p;assert.equal(d.suggestedFilename(),'candidate-url.txt');assert(/^https:\/\/github\.com\//.test(fs.readFileSync(await d.path(),'utf8')))}
 await page.locator('.report-tabs [data-rtab="media"]').click();await page.getByRole('heading',{name:'媒体资讯',exact:true}).waitFor();
 await page.locator('.report-tabs [data-rtab="recommend"]').click();await page.getByRole('heading',{name:'智能推荐',exact:true}).waitFor();
 for(const period of ['daily','weekly','monthly']){
   await page.goto(root+'#reports');await page.locator('.report-tabs [data-rtab="archive"]').click();await page.locator('[data-archive="'+period+'"]').click();
   await page.locator('.archive-card h3 a').first().click();await page.locator('#report-export').waitFor();
   const pending=page.waitForEvent('download');await page.locator('#report-export').click();const d=await pending;
   assert(d.suggestedFilename().endsWith('.md'));assert(fs.readFileSync(await d.path(),'utf8').includes('采集质量'));
 }
 await page.setViewportSize({width:390,height:844});await page.goto(root+'#reports');await page.getByRole('heading',{name:'发现报告',exact:true}).waitFor();
 await page.locator('.report-tabs [data-rtab="all"]').click();assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'mobile report overflow');
 await page.screenshot({path:'verification/intelligence/reports-mobile.png',fullPage:true});
 await page.goto(root+'#home');await page.getByRole('heading',{name:'探索开源世界'}).waitFor();assert.equal(await page.locator('#category-nav a').count(),13);assert.deepEqual(errors,[]);
 console.log('V07 REPORT BROWSER PASS: live data, periods, search, candidate export, report archives, Markdown, mobile, V06 home, offline.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
