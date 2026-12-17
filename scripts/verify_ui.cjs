const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true}),errors=[];
 try{
 const page=await browser.newPage({viewport:{width:1440,height:900},acceptDownloads:true});
 page.on('pageerror',e=>errors.push(e.message));
 const root=pathToFileURL(path.resolve('index.html')).href;
 const data=JSON.parse(fs.readFileSync('registry.json','utf8')),p=data.resources[0];
 await page.goto(root);
 await page.getByRole('heading',{name:'探索开源世界'}).waitFor();
 await page.locator('#atlas').waitFor();
 await page.locator('#pause').click();await page.locator('#zoomin').click();await page.locator('#zoomout').click();await page.locator('#reset').click();
 assert.equal(await page.locator('#category-nav a').count(),data.categories.length+1);
 fs.mkdirSync('verification',{recursive:true});await page.screenshot({path:'verification/desktop.png',fullPage:true});
 await page.getByRole('textbox',{name:'全局搜索'}).fill(p.name);
 await page.getByRole('button',{name:'探索 →'}).click();
 await page.locator('#results .name').filter({hasText:p.name}).waitFor();
 await page.getByRole('textbox',{name:'关键词'}).fill('zzzz-no-result-123');
 await page.getByText('未找到符合条件的资源。',{exact:true}).waitFor();
 await page.locator('#clear').click();await page.locator('#sort').selectOption('stars');
 await page.locator('#results .name').filter({hasText:p.name}).click();
 await page.getByRole('heading',{name:'完整项目档案',exact:true}).waitFor();
 assert(await page.getByRole('heading',{name:'使用场景',exact:true}).count()>0);
 if(p.download)assert(await page.locator('a[href="'+p.download+'"]').count()>0);
 await page.screenshot({path:'verification/detail.png',fullPage:true});
 for(const [hash,heading] of [['downloads','软件下载中心'],['versions','上游版本追踪'],['inbox','候选审核清单'],['rules','管理规范']]){
   await page.goto(root+'#'+hash);
   const frame=page.frameLocator('iframe');
   await frame.getByRole('heading',{name:heading,exact:true}).waitFor();
   if(hash==='inbox'){const d=page.waitForEvent('download');await frame.getByRole('button',{name:'正式库 JSON'}).click();assert((await d).suggestedFilename().endsWith('.json'))}
 }
 await page.setViewportSize({width:390,height:844});await page.goto(root+'#home');
 await page.getByRole('heading',{name:'探索开源世界'}).waitFor();
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'mobile horizontal overflow');
 await page.screenshot({path:'verification/mobile.png',fullPage:true});
 assert.deepEqual(errors,[]);
 console.log('Light Atlas: file://, search, graph controls, sorting, detail, legacy maintenance, export and mobile passed.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
