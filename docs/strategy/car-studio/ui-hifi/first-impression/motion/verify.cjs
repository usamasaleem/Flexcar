const {chromium}=require('playwright'), assert=require('node:assert');
(async()=>{
const b=await chromium.launch({channel:'chrome'}),p=await b.newPage({viewport:{width:1152,height:910}})
const errors=[];p.on('pageerror',e=>errors.push(e.message))
try{
await p.goto('file://'+process.cwd()+'/../motion.html')
const wait=ms=>p.waitForTimeout(ms),step=async n=>{await p.waitForFunction(n=>state===n&&!busy,n,{timeout:10000});console.log('passed',n)}
await step(3);await p.click('#action');await step(4)
await p.hover('#plate');await p.mouse.down();await wait(350);assert(await p.evaluate(()=>comparing));await p.mouse.up();await step(4)
await p.click('#action');await wait(440);await p.screenshot({path:'/tmp/car-test-mid.png'});await step(6)
await p.click('#skip');await step(9)
await p.click('#return');await step(10);await p.locator('article').screenshot({path:'/tmp/car-test-10.png'})
await p.click('#play');await step(9)
await p.emulateMedia({reducedMotion:'reduce'});await p.click('#restart');await step(3);await p.click('#action');await step(4);await p.click('#action');await step(6);await p.click('#action');await step(9)
assert.deepStrictEqual(errors,[])
}finally{await b.close()}
})()
