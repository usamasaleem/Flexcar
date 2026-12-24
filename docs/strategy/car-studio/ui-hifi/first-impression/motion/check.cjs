const {chromium}=require('playwright');
(async()=>{
const b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:390,height:890},hasTouch:true,isMobile:true})
p.on('pageerror',e=>console.log('ERROR',e.message))
try{
await p.goto('file://'+process.cwd()+'/../motion.html')
const wait=ms=>p.waitForTimeout(ms),shot=async n=>{console.log(n,await p.evaluate(()=>[state,degree,busy]));await p.screenshot({path:'/tmp/car-test-'+n+'.png'})}
await wait(1200);await shot(3);await p.touchscreen.tap(300,720);await wait(710);await shot(4)
const session=await p.context().newCDPSession(p)
const touch=(type,x)=>session.send('Input.dispatchTouchEvent',{type,touchPoints:x?[{x,y:654}]:[]})
await touch('touchStart',88);await wait(100);await shot(5);await touch('touchMove',150);await touch('touchEnd');await shot(6)
await p.touchscreen.tap(300,720);await wait(1190);await shot(8);await wait(400);await shot(9)
await p.click('#return');await wait(650);await shot(10)
}finally{await b.close()}
})()
