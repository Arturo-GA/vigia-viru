const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require(path.join(process.argv[2], 'playwright'));

(async () => {
  const browser = await chromium.launch({executablePath:process.argv[3],headless:true});
  try {
    const page = await browser.newPage({viewport:{width:1440,height:1050}});
    const errors=[];
    page.on('pageerror',err=>errors.push(err.message));
    const url=process.argv[4] || pathToFileURL(path.resolve('demo_viru/dist/index.html')).href;
    await page.goto(url);
    const pick=async id=>page.locator('[data-case="'+id+'"]').click();
    const plan=page.locator('#plan');
    const active=async(name,beneficio,gasto)=>{
      const s=await plan.innerText();
      assert.match(s,name);
      assert.ok(s.includes(gasto+' a cargo'),s);
      assert.ok(s.includes(beneficio+' netos'),s);
    };
    await active(/Luis Alberto Sánchez/,'S/ 150','S/ 1,200');
    assert.ok((await page.locator('#scaleOut').innerText()).includes('10,500'));
    const counts=await page.evaluate(()=>VIGIA_DATA.mercados.map(m=>[m.clientes.length,m.clientes.reduce((v,b)=>v+b.saldo,0),m.puestos]));
    assert.deepEqual(counts,[[15,180000,107],[8,150000,910],[7,130000,524]]);
    assert.equal(await page.locator('#map [data-market]').count(),3);
    await page.locator('#zoom').click();
    assert.equal(await page.locator('#map [data-client]').count(),15);
    await page.locator('#map [data-client="LAS-01"]').click();
    assert.match(await page.locator('#mapinfo').innerText(),/LAS-01/);
    await page.locator('#reset').click();
    await pick('compras');await active(/Modelo de Chiclayo/,'S/ 525','S/ 900');
    await page.locator('#edit summary').click();
    await page.locator('#meses').fill('3');await active(/Luis Alberto/,'S/ 150','S/ 1,200');
    assert.ok((await page.locator('#results').innerText()).includes('S/ 75'));
    await page.locator('#financiado').fill('0');
    assert.ok((await page.locator('#results').innerText()).includes('S/ -75'));
    await page.locator('#reset').click();await pick('proveedor');
    await active(/José Balta/,'S/ 480','S/ 300');
    await page.locator('#aporte').fill('0');await page.locator('#inversion').fill('1100');
    await active(/Luis Alberto/,'S/ 150','S/ 1,200');
    assert.ok((await page.locator('#results').innerText()).includes('S/ 1,100 de inversión externa'));
    await page.locator('#aporte').fill('1500');await active(/José Balta/,'S/ 930','S/ 1,200');
    assert.ok((await page.locator('#results').innerText()).includes('S/ 1,400 aplicados'));
    await page.locator('#reset').click();await pick('ambos');
    await active(/Modelo de Chiclayo[\s\S]*José Balta/,'S/ 1,005','S/ 1,200');
    assert.match(await plan.innerText(),/70 participantes/);
    await page.locator('#hours').selectOption('6');await active(/Modelo de Chiclayo/,'S/ 525','S/ 900');
    await page.locator('#budget').fill('0');await active(/Reservar presupuesto/,'S/ 0','S/ 0');
    await page.locator('#reset').click();await pick('ambos');
    await page.locator('#edit summary').click();
    await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
    assert.ok(await page.locator('#photo').evaluate(el=>el.complete&&el.naturalWidth>0));
    await page.screenshot({path:'docs/mesa.png',animations:'disabled'});
    await page.setViewportSize({width:390,height:844});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await page.locator('#market').selectOption('balta');
    assert.equal(await page.locator('#map [data-client]').count(),7);
    await page.locator('#map [data-client="BALTA-01"]').focus();
    await page.keyboard.press('Enter');
    assert.match(await page.locator('#mapinfo').innerText(),/BALTA-01/);
    if(fs.existsSync('Demo_Viru.html')){
      await page.goto(pathToFileURL(path.resolve('Demo_Viru.html')).href);await pick('ambos');
      await active(/Modelo de Chiclayo[\s\S]*José Balta/,'S/ 1,005','S/ 1,200');
      assert.ok(await page.locator('#photo').evaluate(el=>el.complete&&el.naturalWidth>0));
    }
    assert.deepEqual(errors,[]);
    console.log('4 scenarios, market selection, map, third-party investment, caps, short credit, budget, time, scale, desktop/mobile and offline packaging verified.');
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exitCode=1});
