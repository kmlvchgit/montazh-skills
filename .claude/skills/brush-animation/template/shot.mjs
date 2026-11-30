import puppeteer from 'puppeteer-core'; import path from 'path';
const f=process.argv[2]||'kem.html', out=process.argv[3]||'kem.jpg';
const b=await puppeteer.launch({headless:true,executablePath:'/usr/bin/google-chrome',args:['--allow-file-access-from-files','--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage();await p.setViewport({width:1080,height:1920});p.on('pageerror',e=>console.error('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.error('C',m.text())});
await p.goto('file://'+path.resolve(f),{waitUntil:'load'});await p.waitForFunction(()=>window.READY,{timeout:120000});await new Promise(r=>setTimeout(r,800));
await p.screenshot({path:out,type:'jpeg',quality:88});await b.close();
