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
    await page.goto(new URL('prueba-chiclayo.html', url).href);
    await page.locator('#scenario').selectOption('verificada');
    assert.match(await page.locator('#decisions').innerText(), /José Balta/);
    assert.equal(await page.locator('#outcome').evaluate(el=>el.open),false);
    await page.getByRole('link',{name:'Abrir el simulador general'}).click();
    await page.locator('#plan [data-measure]').first().waitFor();
    const pick=async id=>page.locator('[data-case="'+id+'"]').click();
    const plan=page.locator('#plan');
    const active=async(name,beneficio,gasto)=>{
      const s=await plan.innerText();
      assert.match(s,name);
      assert.ok(s.includes(gasto+' a cargo'),s);
      assert.ok(s.includes(beneficio+' netos'),s);
    };
    await active(/Luis Alberto Sánchez/,'S/ 150','S/ 1,200');
    await page.locator('#edit summary').click();
    const precio = page.locator('#quote');
    await precio.fill('');
    assert.equal(await precio.getAttribute('aria-invalid'),'true');
    await active(/Luis Alberto Sánchez/,'S/ 150','S/ 1,200');
    await precio.blur();
    assert.equal(await precio.inputValue(),'1200');
    await precio.fill('1199.99');
    await active(/Luis Alberto Sánchez/,'S/ 150.01','S/ 1,199.99');
    await precio.fill('1200');
    await page.locator('#edit summary').click();
    await page.locator('#expediente summary').click();
    const expediente = page.locator('#planCarta');
    const cotejo = page.locator('#cotejo');
    await cotejo.check();
    assert.match(await expediente.innerText(), /Luis Alberto Sánchez.*S\/ 150/);
    await page.locator('#carta').selectOption('vigente');
    assert.equal(await cotejo.isChecked(), false);
    assert.match(await expediente.innerText(), /Luis Alberto Sánchez/);
    await cotejo.check();
    assert.match(await expediente.innerText(), /José Balta.*S\/ 300.*S\/ 480/);
    await page.locator('#hours').selectOption('12');
    assert.match(await expediente.innerText(), /Luis Alberto Sánchez/);
    await page.locator('#hours').selectOption('48');
    await page.locator('#carta').selectOption('vencida');
    await cotejo.check();
    assert.match(await expediente.innerText(), /Luis Alberto Sánchez/);
    assert.match(await page.locator('#revisionCarta').innerText(), /venció.*S\/ 0/);
    await page.locator('#reset').click();
    await page.locator('#expediente summary').click();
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
    await page.screenshot({path:process.env.VIGIA_QA_SCREENSHOT || 'docs/mesa.png',animations:'disabled'});
    await page.setViewportSize({width:390,height:844});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    await page.locator('#market').selectOption('balta');
    assert.equal(await page.locator('#map [data-client]').count(),7);
    await page.locator('#map [data-client="BALTA-01"]').focus();
    await page.keyboard.press('Enter');
    assert.match(await page.locator('#mapinfo').innerText(),/BALTA-01/);
    // The original single-cut task can still be replayed from its archived page.
    await page.goto(new URL('un-corte.html', url).href);
    await page.locator('#ver-decision').click();
    const primerGrupo = await page.locator('#prioridad').innerText();
    await page.locator('#camion-resultado').click();
    assert.notEqual(await page.locator('#prioridad').innerText(), primerGrupo);

    async function verificarDemoActual(root) {
      await root.locator('#plan-salida').getByText(/reserv/i).first().waitFor();
      await root.locator('#nav-prueba').click();
      await root.locator('#episodio').selectOption('2023');
      assert.equal(await root.locator('#grupos details').count(),8);
      await root.locator('#revelar').click();
      assert.match(await root.locator('#turno-salida').innerText(), /\b50\b/);
      await root.locator('#nav-prevencion').click();
      await root.locator('#prevencion').waitFor({state:'visible'});
    }
    for (const entrada of ['index.html','expediente.html']) {
      await page.goto(new URL(entrada, url).href);
      await page.waitForURL('**/multicorte.html');
      await verificarDemoActual(page);
    }
    if(fs.existsSync('Demo_Viru.html')){
      await page.goto(pathToFileURL(path.resolve('Demo_Viru.html')).href);
      await verificarDemoActual(page);
    }
    const cuaderno=JSON.parse(fs.readFileSync('Prevencion_Mercados.ipynb','utf8'));
    const salida=cuaderno.cells.find(cell=>cell.cell_type==='code').outputs[0].data['text/html'].join('');
    await page.setContent(salida);
    await verificarDemoActual(page.frameLocator('iframe[title="Vigía · Reservas de abastecimiento"]'));
    assert.deepEqual(errors,[]);
    console.log('4 scenarios, market selection, map, third-party investment, caps, short credit, budget, time, scale, desktop/mobile and offline packaging verified.');
  } finally { await browser.close(); }
})().catch(error=>{console.error(error);process.exitCode=1});
