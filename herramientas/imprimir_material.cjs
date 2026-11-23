// Ejecutar después de docs/generar_guia.py con su misma carpeta temporal.
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({channel:process.env.VIGIA_BROWSER || 'chrome'});
 try {
  const page=await browser.newPage();
  for (const name of ['Guia_Vigia_Viru','Defensa_Vigia']){
   await page.goto(pathToFileURL(path.resolve(process.argv[2],name+'.html')).href);
   await page.evaluate(()=>document.fonts.ready);
   await page.emulateMedia({media:'print'});
   const problemas=await page.locator('section').evaluateAll(secs=>secs.filter(s=>s.querySelector('footer').previousElementSibling.getBoundingClientRect().bottom>s.querySelector('footer').getBoundingClientRect().top-2).map(s=>s.querySelector('h1').textContent));
   if(problemas.length) throw Error('Revisar el contenido de '+problemas.join(', '));
   await page.pdf({path:path.join(__dirname,'../docs',name+'.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true});
  }
 } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
