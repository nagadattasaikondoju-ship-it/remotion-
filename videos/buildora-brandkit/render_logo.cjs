const {chromium}=require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:2600}});
await p.goto('file://'+path.join(__dirname,'logo.html')); await p.evaluate(()=>document.fonts.ready);
await p.waitForTimeout(300);
for (const [id,f] of [['badge','buildora_badge.png'],['lockL','buildora_lockup_light.png'],['word','buildora_wordmark_dark.png']]){
 await p.locator('#'+id).screenshot({path:path.join(__dirname,'out',f),omitBackground:true});}
await b.close();})();
