// Browser checks using only local files and the release's own source series.
const {chromium}=require('playwright')
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict')
const base=path.resolve(__dirname,'public')
const read=file=>fs.readFileSync(path.join(base,file),'utf8').trim().split(/\r?\n/).slice(1)
const months=read('months.csv').map(line=>line.split(',').slice(0,21))
const aca=read('../src/aca.csv').map(line=>line.split('","').map(x=>x.replace(/"/g,'')))
assert.ok(months.length===36&&aca.length===2192)
;(async()=>{
 const browser=await chromium.launch(process.env.BROWSER_BIN?{executablePath:process.env.BROWSER_BIN}:{})
 try{
  for(const width of [320,375,390,600,650,760,980,1280]){
   const page=await browser.newPage({viewport:{width,height:1024}})
   const errs=[]
   page.on('pageerror',e=>errs.push(e.message))
   page.on('request',r=>{if(!r.url().startsWith('file:'))errs.push(r.url())})
   await page.goto('file://'+path.join(base,'index.html'))
   const txt=id=>page.locator('#'+id).textContent()
   const fit=async()=>assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
   assert.deepEqual(errs,[])
   await fit()
   assert.equal(await txt('water0'),'5,329')
   assert.equal(await txt('water1'),'4,562')
   await page.click('#oneday summary')
   assert.equal(await txt('dailyB'),'83.46')
   assert.equal(await txt('percentA'),'42.4%')
   await fit()
   if(process.env.SNAPSHOT&&[320,390,650,1280].includes(width)){
    for(const id of ['lab','year'])await page.locator('#'+id).screenshot({path:path.join(process.env.SNAPSHOT,id+width+'.png')})
   }
   await page.click('#next')
   assert.equal(await txt('water1'),'4,750')
   await page.click('#steps button[data-month="7"]')
   assert.ok((await txt('reason')).includes('5,652'))
   await page.click('#calendar-table button[data-month="0"]')
   assert.equal(await txt('water1'),'—')
   assert.ok(await page.locator('#none0').isVisible())
   await page.selectOption('#month','35')
   assert.ok(await page.locator('#next').isDisabled())
   await fit()
   if(width===1280){
    const total=await page.evaluate(({months,aca})=>{
     const el=id=>document.getElementById(id)
     const text=id=>el(id).textContent
     const num=id=>+text(id).replace(/,/g,'')
     const set=(id,v,event='change')=>{el(id).value=String(v);el(id).dispatchEvent(new Event(event))}
     const check=(x,expected,id)=>{if(x!==expected)throw Error([id,x,expected])}
     let at=0
     for(const [i,m] of months.entries()){
      set('month',i)
      check(+el('day').max,+m[15],'days')
      for(const [s,j] of [[0,3],[1,8]]){
       check(num('missing'+s),+m[j+1],'missing')
       if(+m[j])check(num('water'+s),+m[j+2],'water')
       else check(text('water'+s),'—','no data')
       check(text('mean'+s),Number(m[j+4]).toFixed(1)+' hm³','mean')
      }
      for(let d=1;d<=+m[15];d++){
       set('day',d,'input')
       for(const site of ['A','B']){
        const row=aca[at++]
        check(row[0].slice(0,10),m[0]+'-'+String(d).padStart(2,'0'),'date')
        check(text('daily'+site),Number(row[2]).toFixed(2),'volume')
        check(text('percent'+site),Number(row[3]).toFixed(1)+'%','percentage')
       }
      }
     }
     return at
    },{months,aca})
    assert.equal(total,2192)
   }
   assert.deepEqual(errs,[])
   await page.close()
   console.log('Passed at '+width+' px')
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
