const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');

(async()=>{
 const catalog=JSON.parse(fs.readFileSync('registry.json','utf8')).resources;
 const resources=[...catalog].sort((a,b)=>b.registered_at.localeCompare(a.registered_at));
 const slug=p=>p.repository.split('github.com/')[1];
 const [first,zero,direct,fallback]=resources;
 assert(fallback,'需要至少四个公开资源用于模拟查询');
 const snapshot=JSON.parse(fs.readFileSync('updates.json','utf8')).resources.find(r=>r.id===fallback.id);
 const browser=await chromium.launch({headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1440,height:900}});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  const root=pathToFileURL(path.resolve('index.html')).href;
  const requests=[];
  await page.route('https://api.github.com/**',async route=>{
   const url=route.request().url();requests.push(url);
   if(url.includes('/starred?'))return route.fulfill({json:[
    {full_name:slug(first),stargazers_count:987654,forks_count:123},
    {full_name:slug(zero),stargazers_count:0,forks_count:0},
   ]});
   if(url.toLowerCase().endsWith('/repos/'+slug(direct).toLowerCase()))return route.fulfill({json:{full_name:slug(direct),stargazers_count:34567,forks_count:8}});
   return route.fulfill({status:403,json:{message:'rate limit'}});
  });
  await page.goto(root+'#library');
  const badge=p=>page.locator('#results .resource').filter({has:page.locator('.name').filter({hasText:p.name})}).locator('.stars');
  await badge(first).getByText('★ 987.7K',{exact:true}).waitFor({timeout:5000});
  await badge(zero).getByText('★ 0',{exact:true}).waitFor();
  await badge(direct).getByText('★ 34.6K',{exact:true}).waitFor();
  assert.deepEqual(await page.evaluate(()=>[0,1,999,1000,1520,1000000,null].map(formatStars)),['0','1','999','1K','1.5K','1000K','未知']);
  if(Number.isInteger(snapshot?.stars)){
   const expected=await page.evaluate(value=>formatStars(value),snapshot.stars);
   assert((await badge(fallback).innerText()).includes(expected));
   assert((await badge(fallback).innerText()).includes('过期'));
  }
  assert.equal(requests.length,3,'限流后应停止本轮请求');
  await page.locator('#sort').selectOption('stars');
  assert.equal(await page.locator('#results .name').first().innerText(),first.name);
  await page.goto(root+'#detail/'+first.id);
  await page.locator('.detailtop .stars').getByText('★ 987.7K',{exact:true}).waitFor();
  assert((await page.locator('.detailtop .meta').innerText()).includes('123 Forks'));
  await page.reload();
  await page.locator('.detailtop .stars').getByText('★ 987.7K',{exact:true}).waitFor();
  assert.equal(requests.length,3,'重新加载应使用缓存并遵守限流时间');
  await page.goto(root+'#library');
  if(Number.isInteger(snapshot?.stars))assert((await badge(fallback).innerText()).includes('过期'));
  assert.deepEqual(errors,[]);
  console.log('Live metrics browser pass: bulk, individual, zero, sort, detail, stale fallback, cache and rate-limit stop.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
