const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)], screenAt=n=>$('#s'+n)
const stage=$('article'),plate=$('#plate'),action=$('#action'),slider=$('#angle'),skip=$('#skip')
let state=0,auto=false,busy=false,serial=0,timer,hold,drag=false,degree=0,scale
const reduce=matchMedia('(prefers-reduced-motion: reduce)')
function fit(){
 scale=Math.min(1,innerWidth/390,(innerHeight-(innerWidth<=740?46:32))/844)
 stage.style.transform='scale('+scale+')'
 Object.assign($('main').style,{width:390*scale+'px',height:844*scale+'px'})
}
onresize=fit;fit()
const labels={
 1:['Car Studio','Tap to skip the opening mark.'],
 3:['One photo','Tap Cut it out to lift the background.'],
 4:['Cutout','Hold the car to compare. Drag the ruler or tap Light it.'],
 5:['Key light','Slide to 34° or tap Light it to finish the move.'],
 6:['Calibration','Hold to compare with the original. Tap Your car to enter Studio.'],
 7:['Your car','Touch to pause the transition. Tap New entry to continue.'],
 9:['Studio','First launch complete. The next step would open the photo picker.'],
 10:['Welcome back','Returning users land directly on their open entry.']
}
function visible(n,on=true){screenAt(n).style.visibility=on?'visible':'hidden'}
function controls(){
 skip.hidden=![3,4,5,6].includes(state)
 action.hidden=busy||![3,4,5,6,7].includes(state)
 action.ariaLabel=({3:'Cut it out',4:'Light it',5:'Light it',6:'Your car',7:'New entry'})[state]||'Continue'
 plate.hidden=busy||![3,4,5,6].includes(state)
 slider.hidden=busy||![4,5,6].includes(state)
}
function show(n){
 state=n;stage.dataset.step=n
 for(const el of all('section')){el.style.visibility=el===screenAt(n)?'visible':'hidden';el.style.opacity=1}
 $('#title').textContent=labels[n][0];$('aside p').textContent=labels[n][1];controls()
}
function cancel(){comparing=false;clearTimeout(timer);clearTimeout(hold);serial++;busy=false;drag=false}
function ready(n){
 busy=false;show(n)
 if(n===7||auto&&n<7)timer=setTimeout(advance,n===7?600:1550)
}
function tween(ms,paint,done,linear=false){
 const id=serial;busy=true;controls()
 const start=performance.now()
 function frame(now){
  if(id!==serial)return
  const t=Math.min(1,Math.max(0,(now-start)/ms))
  paint(linear?t:1-(1-t)**3,t)
  if(t<1)requestAnimationFrame(frame);else done()
 }
 frame(start)
}
function fade(a,b,end){
 tween(180,(_,t)=>{
  visible(a,t<.5);visible(b,t>=.5)
  screenAt(a).style.opacity=Math.max(0,1-2*t)
  screenAt(b).style.opacity=Math.max(0,2*t-1)
 },end,true)
}
const ramp=(t,a,b)=>Math.min(1,Math.max(0,(t-a)/(b-a)))
function ink(n,value){
 for(const el of screenAt(n).querySelectorAll('.rail,.hl,.words,.ro,.tbw,:scope>svg,.top .sk'))el.style.opacity=value
}
const mark=$('#s1>svg'),originalMark=mark.innerHTML
function start(play=false,returning=false){
 stage.dataset.returning=String(returning)
 cancel();auto=play;degree=0;slider.value=0
 slider.setAttribute('aria-valuetext','0 degrees')
 mark.innerHTML=originalMark;show(1)
 if(returning){
   busy=true;controls()
   tween(90,p=>screenAt(1).style.opacity=1-p,()=>{
    show(10);tween(90,p=>screenAt(10).style.opacity=p,()=>ready(10),true)
   },true);return
 }
 {
  if(reduce.matches)return fade(1,3,()=>ready(3))
  Object.assign(mark.style,{left:0,top:0,width:'390px',height:'844px'})
  const rays=mark.querySelectorAll('line')
  // One exposure: the plate acquires the photo during the last 200 ms of travel.
  const welcome=screenAt(3),print=$('#s3 .print')
  visible(3)
  const clamp=x=>Math.min(1,Math.max(0,x))
  tween(640,(_,progress)=>{
    const ms=640*progress,t=clamp(ms/520)
    const p=1-(1-t)**3
    const exposure=clamp((ms-320)/320)
    const reveal=exposure*exposure*(3-2*exposure)
    welcome.style.opacity=reveal
    print.style.transform='translateY('+12*(1-exposure)**3+'px)'
    // Retire the construction lines before they can cross the exposed photograph.
    rays[0].style.opacity=1-clamp((ms-205)/115)
    mark.querySelector('g').style.opacity=1-clamp((ms-270)/180)
    const l=147*(1-p),r=390-l,u=374-262*p,b=470+26*p
    mark.querySelectorAll('path').forEach((e,i)=>e.setAttribute('d',[
      'M'+l+' '+(u+16)+'v-16h16','M'+(r-16)+' '+u+'h16v16',
      'M'+l+' '+(b-16)+'v16h16','M'+r+' '+(b-16)+'v16h-16'][i]))
    mark.querySelectorAll('rect').forEach((e,i)=>{e.setAttribute('x',i%2?r-14:l+10);e.setAttribute('y',i<2?u+10:b-14)})
    for(const [i,line] of rays.entries()){
      line.setAttribute('x1',l+20);line.setAttribute('x2',i?l+62:r-20)
      line.setAttribute('y1',434+p*8);line.setAttribute('y2',434+p*8-(i?28.3:0))
    }
    rays[1].style.opacity=Math.max(0,1-t*520/160);$('#s1>.m').style.opacity=1-p
  },()=>ready(3),true)
 }
}
function lift(){
 slider.setAttribute('aria-valuetext','0 degrees')

 const still=reduce.matches
 const photo=$('#s3 .print').cloneNode(true)
 photo.classList.add('extra');$('#s4 .pl').append(photo);photo.style.zIndex=10
 tween(still?200:640,(_,t)=>{
  const switchAt=still ? .45:.18
  const next=t>=switchAt
  visible(3,!next);visible(4,next)
  ink(3,1-ramp(t,0,switchAt))
  ink(4,ramp(t,still ? .5:.48,still?1:.85))
  const q=ramp(t,switchAt,still ? .85:.82)
  if(still)photo.style.opacity=1-q
  else photo.style.clipPath='inset(0 0 '+(100*q*q*(3-2*q))+'% 0)'
  $('#s4 .cap').style.opacity=ramp(t,.82,1)
 },()=>{photo.remove();ink(3,1);ready(4)},true)
}
// TEMP internal study. One fixed studio exposure retains its photographic contact shadows.
// Coordinates below are the 912 px wide reference, at two pixels per point.
const studio=new Image()
studio.src='__AMBIENT__'
function surface(){
 const c=document.createElement('canvas')
 c.width=912;c.height=706
 c.style.cssText='position:absolute;left:-36px;top:0;width:456px;height:353px;z-index:4;mask-image:linear-gradient(transparent,rgba(0,0,0,.22) 24%,#000 53%,#000 95%,transparent)'
 return c
}
const shots={}
for(const n of [4,5,6]){
 const plate=screenAt(n).querySelector('.pl')
 for(const node of plate.querySelectorAll(':scope>div:not(.fl),:scope>img'))node.remove()
 const c=surface();plate.append(c);shots[n]=c.getContext('2d')
}
const bounce=surface().getContext('2d')
const backdrop=surface().getContext('2d')
function prepareBackdrop(){
 backdrop.filter='blur(18px)'
 backdrop.drawImage(studio,0,0,studio.width,62,-50,-90,1012,470)
 backdrop.filter='none'
 backdrop.drawImage(studio,0,310,912,396)
}
function relight(a,n){
 const ctx=shots[n],h=a/90,k=Math.sin(h*Math.PI/2),power=Math.min(1,a/16)
 ctx.setTransform(1,0,0,1,0,0)
 ctx.drawImage(backdrop.canvas,0,0)
 ctx.translate(0,310)
 ctx.save()
 // Apply the key with a soft angular falloff, moving from the nose to the roof.
 ctx.globalCompositeOperation='screen'
 function pool(x,y,w,height,angle,alpha,tint='255,235,226'){
  ctx.save();ctx.translate(x,y);ctx.rotate(angle);ctx.scale(w,height)
  const g=ctx.createRadialGradient(0,0,0,0,0,1)
  for(const [r,m] of [[0,1],[.34,.56],[.75,.09],[1,0]])g.addColorStop(r,'rgba('+tint+','+alpha*m+')')
  ctx.fillStyle=g;ctx.fillRect(-1,-1,2,2);ctx.restore()
 }
 pool(120+365*h,208-179*k,415,188,-.23,.24*power,'237,238,255')
 pool(310+310*h,366,247,20,-.04,.09*power,'255,185,165')
 // Diffuse return from the paint, with the grille and tyres held in shadow.
 ctx.globalCompositeOperation='lighter'
 ctx.save()
 bounce.globalCompositeOperation='source-over'
 bounce.drawImage(studio,0,0,912,396)
 bounce.globalCompositeOperation='destination-in'
 bounce.save();bounce.translate(328+196*h,205-96*k);bounce.scale(322,155)
 const soft=bounce.createRadialGradient(0,0,0,0,0,1)
 soft.addColorStop(0,'white');soft.addColorStop(.42,'rgba(255,255,255,.76)');soft.addColorStop(1,'transparent')
 bounce.fillStyle=soft;bounce.fillRect(-5,-5,10,10);bounce.restore()
 const feather=bounce.createLinearGradient(0,0,0,55)
 feather.addColorStop(0,'transparent');feather.addColorStop(1,'white')
 bounce.fillStyle=feather;bounce.fillRect(0,0,912,396)
 ctx.globalAlpha=.42*power
 ctx.drawImage(bounce.canvas,0,0)
 ctx.restore()
 ctx.globalCompositeOperation='screen'
 function panel(path,paint){
  ctx.save();ctx.clip(new Path2D(path));paint();ctx.restore()
 }
 panel('M147 196 Q182 151 300 151 L516 146 L404 190 L299 209 L176 208 Z',()=>{
  pool(225+164*h,204-55*k,193,16,-.115,.66*power)
  pool(227+164*h,202-55*k,152,3,-.115,.39*power)
 })
 panel('M533 176 L784 158 L794 190 Q737 170 716 272 L545 304 Q548 214 533 176',()=>{
  pool(630+52*h,278-117*k,189,19,-.156,.36*power)
  pool(635+52*h,274-117*k,150,3,-.156,.24*power)
 })
 panel('M295 149 L381 87 Q441 64 569 71 L532 148Z',()=>{
  pool(334+185*h,105,26,125,.65,.18*power)
 })
 pool(426+91*h,85-13*k,87,4,-.06,.49*k)
 pool(396,248-24*k,75,8,-.16,.35*power*(1-h))
 ctx.restore()
}
studio.decode().then(()=>{prepareBackdrop();for(const n of [4,5,6])relight(n===4?0:degree,n)})
function light(a,active){
 degree=a;slider.value=a;slider.setAttribute('aria-valuetext',a+' degrees')
 const n=a===34&&!active?6:5
 if(state!==n)show(n)
 if(n===5)$('#s5 .rail>b:first-child').textContent=active?'Light':'Key set'
 const root=screenAt(n),pl=root.querySelector('.pl'),ray=pl.querySelector('svg'),ruler=root.querySelector(':scope>svg')

 const t=a*Math.PI/180,x=16+a*358/90,color=active?'#FF4F12':'#E6E7E9'

 // Shorten steep rays before they can intersect the nose.
 const ox=Math.min(25.75,12+13.75*Math.max(0,(65-a)/31))
 const len=Math.min(ox/Math.cos(t),30)
 ray.setAttribute('viewBox','0 0 390 384')
 ray.innerHTML='<g transform="translate('+ox+' 330)"><path d="M0 0H-'+ox+'" stroke="#8B8F96"/><path d="M0 0h-'+len+'" transform="rotate('+a+')" stroke="'+color+'"/><rect x="-2" y="-2" width="4" height="4" fill="#E6E7E9"/></g>'
 ray.style.opacity=a?1:0
 const ticks=ruler.children
 if(n===5){
  const txt=String(a).padStart(2,'0')
  root.querySelector('.ro>.n').firstChild.data=txt
  root.querySelector('.rail b:last-child').textContent=a+'°'
  root.querySelector('.d b').textContent=a+'°'
  ticks[47].style.opacity=ticks[48].style.opacity=a===34?0:1
  ticks[49].setAttribute('width',x-16);ticks[49].style.opacity=active?1:0
  for(const key of ['x1','x2'])ticks[50].setAttribute(key,x)
  ticks[50].setAttribute('stroke',color);ticks[51].setAttribute('fill',color);ticks[51].setAttribute('x',x-4)
  for(let i=0;i<46;i++)ticks[i].setAttribute('stroke',i%5===0||2*i<=a?'#8B8F96':'#2A2C30')
 }
 relight(a,n)
}
function illuminate(){
 const from=degree
 tween(900,p=>light(reduce.matches?(p<.33?from:p<.66?18:34):Math.round(from+(34-from)*p),!reduce.matches),()=>{light(34,false);ready(6)},true)
}
function leave(){
 const pl=$('#s6 .pl')
 // Composite the car, paint, ray and shadow together over an identical empty floor.
 const empty=$('#s7 .pl').cloneNode(true)
 empty.querySelector('.cap').remove();empty.classList.add('extra')
 pl.before(empty)
 tween(reduce.matches?200:420,(_,t)=>{
  const next=t>=.56
  visible(6,!next);visible(7,next)
  ink(6,1-ramp(t,0,.42))
  pl.style.opacity=1-ramp(t,.08,.56)
  ink(7,ramp(t,.56,1))
  $('#s7 .cap').style.opacity=ramp(t,.56,.94)
 },()=>{empty.remove();pl.style.opacity=1;ink(6,1);ready(7)},true)
}
function settle(){
 // Remove the outgoing headline before the entry number becomes visible, even in reduced motion.
 if(reduce.matches)$('#s7 .hl').style.opacity=0
 if(reduce.matches)return fade(7,9,()=>ready(9))
 visible(9)
 const lead=$('#s9 .lead'),mast=$('#s9 .mast'),headline=$('#s7 .hl')
 tween(560,(p,t)=>{
  const y=88+72*p,h=384-144*p
  $('#s7 .top').style.opacity=Math.max(0,1-t/.06);$('#s7 .rail').style.opacity=0;$('#s7 .pl').style.opacity=0
  all('#s7 .tq').forEach(e=>e.style.opacity=0)
  screenAt(9).style.background='transparent'
  // Uncover complete lines only. The moving rail never bisects a glyph.
  mast.style.visibility=y<104?'hidden':'inherit'
  for(const line of mast.querySelectorAll('h1 span,.c'))line.style.visibility=y<158?'hidden':'inherit'

  $('#s7 .tbw').style.opacity=0
  $('#s9 .rh').style.top=y+'px';lead.style.top=y+24+'px';lead.style.height=h+'px'
  lead.querySelector('.fl').style.top=330-124*p+'px'
  all('#s9 .tq').slice(2).forEach(e=>e.style.top=h-14+'px')
  headline.style.opacity=Math.max(0,1-t/.4);headline.style.transform='translateY('+Math.min(8,t*20)+'px)'
  $('#s9 .lm').style.top=y+24+h+'px'
  for(const el of all('#s9 .lm,#s9 .line'))el.style.opacity=Math.max(0,2*t-1)
  const index=$('#s9 .idx'),q=Math.max(0,(560*t-360)/200)
  index.style.opacity=q
 },()=>ready(9))
}
function advance(){
 if(busy)return
 clearTimeout(timer)
 if(state===1)ready(3)
 else if(state===3)lift()
 else if(state===4||state===5)illuminate()
 else if(state===6)leave()
 else if(state===7)settle()
}
function reset(){
 cancel();auto=false;all('.extra').forEach(el=>el.remove())
 for(const el of all('section,section *'))if(el.dataset.base!==undefined)el.style.cssText=el.dataset.base
}
for(const el of all('section,section *'))el.dataset.base=el.style.cssText
$('#restart').onclick=()=>{reset();start()}
$('#return').onclick=()=>{reset();start(false,true)}
$('#play').onclick=()=>{reset();start(true)}
action.onclick=advance
skip.onclick=()=>{reset();show(7);settle()}
stage.onpointerdown=e=>{
 if(state===1&&stage.dataset.returning==="true")return
 auto=false;clearTimeout(timer)
 if(state===1&&stage.dataset.returning==="false"){e.preventDefault();reset();ready(3)}
}
stage.oncontextmenu=e=>e.preventDefault()
let comparing=false
plate.onpointerdown=e=>{
 plate.setPointerCapture(e.pointerId)
 if(state>=4)hold=setTimeout(()=>{comparing=true;visible(3);screenAt(3).style.zIndex=20;screenAt(3).style.clipPath='inset(112px 0 348px)'},240)
}
function release(){clearTimeout(hold);if(comparing){visible(3,false);screenAt(3).style.zIndex='';screenAt(3).style.clipPath='';comparing=false;return true}}
plate.onpointerup=()=>{if(!release())advance()}
plate.onpointercancel=release;plate.onclick=e=>{if(!e.detail)advance()}
function scrub(e){
 const x=(e.clientX-slider.getBoundingClientRect().left)/scale
 light(Math.min(90,Math.max(0,Math.round((x-16)*90/358))),true)
}
slider.onpointerdown=e=>{e.preventDefault();slider.setPointerCapture(e.pointerId);drag=true;scrub(e)}
slider.onpointermove=e=>{if(drag)scrub(e)}
slider.onpointerup=slider.onpointercancel=()=>{
 drag=false
 if(!degree)show(4);else light(Math.abs(degree-34)<=3?34:degree,false)
}
slider.oninput=()=>{
 if(drag)return
 auto=false;clearTimeout(timer)
 if(+slider.value)light(+slider.value,false)
 else {degree=0;show(4);slider.setAttribute('aria-valuetext','0 degrees')}
}
onkeydown=e=>{
 if(e.key==='Escape'){const n=state;reset();degree=n>=7?34:0;slider.value=degree;show(n>=9?7:n>=7?6:n>=5?4:3);if(n>=7&&n<9)light(34,false)}
 if(e.key===' '&&e.target===document.body){e.preventDefault();auto=false;advance()}
}
// Show the native mark immediately. Only the first photo gates the transition.
show(1)
const initialRun=serial
$('#s3 .print img').decode().catch(()=>{}).then(()=>{
 if(serial===initialRun&&state===1)start()
})
