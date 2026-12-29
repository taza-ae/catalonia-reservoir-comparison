// All analytical values, source classifications and daily observations are local.
;(()=>{
'use strict'
const {months,sites,records}=@@payload@@
const $=id=>document.getElementById(id)
const put=(id,txt)=>{$(id).textContent=txt}
const fmt=n=>Number(n).toLocaleString('en-US')
const longMonth=i=>$('month').options[i].textContent
const names={sau:'Sau',susqueda:'Susqueda'}
function unpack(encoded){
 const bytes=atob(encoded),data=new Uint8Array(36*153600)
 let offset=0,value=0,bits=0
 for(let j=0;j<bytes.length;j++){
  const b=bytes.charCodeAt(j)
  value|=(b&127)<<bits
  if(b&128){bits+=7;continue}
  const end=offset+(value>>>2)
  data.fill(value&3,offset,end)
  offset=end;value=bits=0
 }
 if(offset!==data.length||bits)throw Error('Invalid map data')
 return data
}
const cells=sites.map(unpack)
function draw(row,index,s,key){
 const c=$('canvas'+s),ctx=c.getContext('2d'),frame=ctx.createImageData(480,320)
 const colors=[[169,180,188],[223,236,229],[29,95,163]]
 const counts=[0,0,0]
 for(let p=0;p<153600;p++){
  const v=cells[s][index*153600+p],rgb=colors[v]
  counts[v]++
  frame.data[4*p]=rgb[0];frame.data[4*p+1]=rgb[1];frame.data[4*p+2]=rgb[2];frame.data[4*p+3]=255
 }
 if(counts[0]!==row[key+'_missing']||counts[2]!==row[key+'_water'])throw Error('Window mismatch')
 ctx.putImageData(frame,0,0)
 const seen=row[key+'_observed']
 const count=seen?fmt(counts[2]):'—'
 const coverage=seen===153600?'100%':seen===0?'0%':(seen/1536).toFixed(1)==='100.0'?'>99.9%':seen/1536<.1?'<0.1%':(seen/1536).toFixed(1)+'%'
 $('none'+s).hidden=!!seen
 put('water'+s,count)
 put('observed'+s,coverage)
 put('missing'+s,fmt(counts[0]))
 put('mean'+s,row[key+'_mean_hm3'].toFixed(1)+' hm³')
 const cap=seen?count+' water cells. '+fmt(counts[0])+' missing cells.':'No observations.'
 c.setAttribute('aria-label',names[key]+', '+longMonth(index)+'. '+cap)
}
function day(){
 const i=+$('month').value,d=+$('day').value
 const [a,b,x,y]=records[i][d-1]
 put('date',d+' '+longMonth(i))
 $('day').setAttribute('aria-valuetext',$('date').textContent)
 put('dailyA',(a/100).toFixed(2));put('dailyB',(b/100).toFixed(2))
 put('percentA',(x/10).toFixed(1)+'%');put('percentB',(y/10).toFixed(1)+'%')
 const text=x===y?'The published percentages were equal.':(x>y?'Sau':'Susqueda')+' was fuller as a share of capacity.'
 put('one',text+' Susqueda stored '+((b-a)/100).toFixed(2)+' million cubic metres more water.')
}
function display(index){
 const i=Number(index),r=months[i]
 $('month').value=i
 $('prev').disabled=i===0
 $('next').disabled=i===35
 document.querySelectorAll('button[data-month]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.month)===i)))
 draw(r,i,0,'sau');draw(r,i,1,'susqueda')
 const lead=r.monthly_map_leader
 const title=longMonth(i)+' · '
 if(lead==='unknown'){
  const noData=r.sau_observed===0&&r.susqueda_observed===0
  put('lead',title+(noData?'No satellite observations in either window.':'Missing cells could change the order.'))
  put('reason',noData?'The storage records remain available. Blank maps do not mean the reservoirs were empty.':
   'Possible water counts run from '+fmt(r.sau_water)+' to '+fmt(r.sau_upper)+' around Sau and '+fmt(r.susqueda_water)+' to '+fmt(r.susqueda_upper)+' around Susqueda. The ranges overlap.')
 }else{
  const other=lead==='sau'?'susqueda':'sau'
  put('lead',title+(lead==='sau'?'More water pixels around Sau. Higher storage at Susqueda.':'Susqueda leads on both measures.'))
  const lower=fmt(r[lead+'_water'])
  put('reason',r.coverage==='complete'?'Both windows have complete coverage. '+names[lead]+' has '+fmt(r[lead+'_water']-r[other+'_water'])+' more cells marked as water.':
   names[lead]+' has '+lower+' observed water cells. Even if every missing cell around '+names[other]+' were water, its count would only reach '+fmt(r[other+'_upper'])+'.')
 }
 const delta=(records[i].reduce((sum,pair)=>sum+pair[1]-pair[0],0)/(100*r.days)).toFixed(2)
 put('volume','On average, Susqueda held '+delta+' million cubic metres more. It led on all '+r.days+' dates.')
 $('day').max=r.days
 day()
}
for(const b of document.querySelectorAll('button[data-month]')){
 b.onclick=()=>{
  display(b.dataset.month)
  if(b.closest('#calendar-table')){
   $('month').focus({preventScroll:true})
   $('lab').scrollIntoView({block:'start'})
  }
 }
}
$('month').onchange=()=>display($('month').value)
$('day').oninput=day
$('prev').onclick=()=>display(+$('month').value-1)
$('next').onclick=()=>display(+$('month').value+1)
$('jump').hidden=false
display(30)
$('lab').hidden=false
})()
