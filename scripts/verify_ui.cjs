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
 const inbox=JSON.parse(fs.readFileSync('inbox.json','utf8'));
 const cat=data.categories.find(c=>c.id===p.category);
 const overflow=async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'horizontal overflow');
 await page.route(/^https?:\/\//,route=>route.abort());
 await page.goto(root);
 await page.getByRole('heading',{name:'探索开源世界'}).waitFor();
 await page.locator('#atlas').waitFor();
 await page.locator('#pause').click();await page.locator('#zoomin').click();await page.locator('#zoomout').click();await page.locator('#reset').click();
 assert.equal(await page.locator('#category-nav a').count(),data.categories.length+1);
 // Stars 展示仅格式化，排序与原始快照保持整数。
 const metric=JSON.parse(fs.readFileSync('updates.json','utf8')).resources;
 const expected=n=>Number.isInteger(n)&&n>=0?(n<1000?String(n):(n/1000).toFixed(1).replace(/\.0$/,'')+'K'):'未知';
 assert.deepEqual(await page.evaluate(()=>[0,999,1000,24681,41714,100000,null].map(compactStars)),['0','999','1K','24.7K','41.7K','100K','未知']);
 await page.locator('#home-sort').selectOption('stars');
 const visible=await page.locator('#home-results .stars').allTextContents();
 const sorted=data.resources.slice().sort((a,b)=>(metric.find(x=>x.id===b.id)?.stars??-1)-(metric.find(x=>x.id===a.id)?.stars??-1));
 assert.deepEqual(visible,sorted.map(p=>{const x=metric.find(m=>m.id===p.id);return '★ '+expected(x?.stars)+(x?.metrics_state==='stale'?' · 过期':'')}));
 const titles=await page.locator('#home-results .stars').evaluateAll(nodes=>nodes.map(n=>n.title));
 sorted.forEach((p,i)=>{const n=metric.find(x=>x.id===p.id)?.stars;if(Number.isInteger(n))assert(titles[i].includes(n.toLocaleString('en-US')))});
 await page.locator('#home-sort').selectOption('new');
 fs.mkdirSync('verification',{recursive:true});await page.screenshot({path:'verification/desktop.png',fullPage:true});
 await page.getByRole('textbox',{name:'全局搜索'}).fill(p.name);
 await page.getByRole('button',{name:'探索 →'}).click();
 await page.locator('#results .name').filter({hasText:p.name}).waitFor();
 await page.getByRole('textbox',{name:'关键词'}).fill('zzzz-no-result-123');
 await page.getByText('未找到符合条件的资源。',{exact:true}).waitFor();
 await page.locator('#clear').click();await page.locator('#sort').selectOption('stars');
 await page.locator('#category-nav a').filter({hasText:cat.name}).click();
 await page.getByRole('heading',{name:cat.name,exact:true,level:1}).waitFor();
 assert.equal(await page.locator('#results .resource').count(),data.resources.filter(x=>x.category===cat.id).length);
 await page.locator('#results .name').filter({hasText:p.name}).waitFor();
 await page.locator('#results .resource').filter({has:page.locator('.name').filter({hasText:p.name})}).locator('[data-tag]').filter({hasText:p.tags[0]}).first().click();
 await page.waitForFunction(v=>document.querySelector('#q')?.value===v,p.tags[0]);
 await page.locator('#results .name').filter({hasText:p.name}).waitFor();
 await page.screenshot({path:'verification/library.png',fullPage:true});
 await page.locator('#results .name').filter({hasText:p.name}).click();
 await page.getByRole('heading',{name:'完整项目档案',exact:true}).waitFor();
 assert(await page.getByRole('heading',{name:'使用场景',exact:true}).count()>0);
 if(p.download)assert(await page.locator('a[href="'+p.download+'"]').count()>0);
 await page.screenshot({path:'verification/detail.png',fullPage:true});
 for(const [hash,heading,level] of [['software','软件中心',1],['downloads','软件下载中心',1],['versions','上游版本追踪',2],['inbox','候选审核清单',2],['rules','管理规范',1]]){
   await page.goto(root+'#'+hash);
   const frame=page.frameLocator('iframe');
   await frame.getByRole('heading',{name:heading,exact:true,level}).waitFor();
   if(hash==='downloads'&&p.download)assert(await frame.locator('a[href="'+p.download+'"]').count()>0);
   if(hash==='inbox'){
     for(const [label,filename] of [['正式库 JSON','opensourcehub.json'],['正式库 CSV','opensourcehub.csv'],['正式库 Markdown','opensourcehub.md'],['候选 JSON','inbox.json']]){
       const pending=page.waitForEvent('download');
       await frame.getByRole('button',{name:label,exact:true}).click();
       const d=await pending;
       assert.equal(d.suggestedFilename(),filename);
       const body=fs.readFileSync(await d.path(),'utf8');
       if(filename==='opensourcehub.json')assert.deepEqual(JSON.parse(body),data);
       else if(filename==='inbox.json')assert.deepEqual(JSON.parse(body),inbox);
       else assert(body.includes(p.id)&&body.includes(p.name));
     }
   }
   if(hash==='rules'){await frame.getByRole('button',{name:'登记模板'}).click();await frame.locator('#rulebody').getByRole('heading',{name:'资源名称',exact:true}).waitFor()}
 }
 // 报告榜单同样显示 K 单位，真实数字仍保存在内嵌快照。
 await page.goto(root+'#reports');await page.getByRole('heading',{name:'发现报告',exact:true}).waitFor();
 const intel=await page.evaluate(()=>JSON.parse(document.getElementById('bundle').textContent).intelligence);
 if(intel?.latest?.sources?.['stars-top100']?.snapshot?.items?.length){
   await page.locator('.report-tabs [data-rtab="github"]').click();
   await page.locator('[data-rperiod="stars"]').click();
   const rows=intel.latest.sources['stars-top100'].snapshot.items;
   assert.equal(await page.locator('.report-entry .stars').first().textContent(),'★ '+expected(rows[0].stars));
   assert((await page.locator('.report-entry .stars').first().getAttribute('title')).includes(rows[0].stars.toLocaleString('en-US')));
   await page.screenshot({path:'verification/report-stars.png',fullPage:false});
 }
 await page.setViewportSize({width:390,height:844});await page.goto(root+'#home');
 await page.getByRole('heading',{name:'探索开源世界'}).waitFor();
 await overflow();
 await page.screenshot({path:'verification/mobile.png',fullPage:true});
 await page.locator('#category-nav a').filter({hasText:cat.name}).click();
 await page.getByRole('heading',{name:cat.name,exact:true,level:1}).waitFor();await overflow();
 await page.locator('#results .name').filter({hasText:p.name}).click();
 await page.getByRole('heading',{name:'完整项目档案',exact:true}).waitFor();await overflow();
 assert.deepEqual(errors,[]);
 console.log('Light Atlas: file://, search, graph controls, sorting, detail, legacy maintenance, export and mobile passed.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
