const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:Number(process.argv[2]||1)});
for(const l of ['en','pt']){await p.goto('file://'+process.cwd()+'/out/'+l+'.html');await p.screenshot({path:'out/'+l+'.jpg',type:'jpeg',quality:88});
const o=await p.evaluate(()=>document.body.scrollHeight);console.log(l,o)}await b.close()})();
