// node herramientas/probar_reserva.cjs [carpeta de capturas] [URL]
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const {pathToFileURL} = require('node:url');
const {evaluarReserva} = require('../demo_viru/dist/reserva.js');

async function main() {
  for (const extra of [0,20]) for (const cupo of [12,24]) for (const camion of ['disponible','solo','salio']) {
    const r = evaluarReserva(extra,cupo,camion);
    const esperadas = extra === 20 && cupo === 24 && camion === 'disponible' ? 24 : 0;
    assert.equal(r.jabas,esperadas);
    assert.equal(r.puestos,esperadas / 3);
    assert.equal(r.brecha,Math.max(0,240 - cupo / 3 * 20 - extra - 60));
  }
  if (!process.argv[2]) return;
  const {chromium} = require('playwright');
  const browser = await chromium.launch({channel:process.env.VIGIA_BROWSER || 'chrome'});
  try {
    const dest = path.resolve(process.argv[2]);
    fs.mkdirSync(dest,{recursive:true});
    const page = await browser.newPage({viewport:{width:1160,height:960},deviceScaleFactor:1});
    const errors = [];
    page.on('pageerror',e=>errors.push(e.message));
    const url=process.argv[3] || pathToFileURL(path.resolve(__dirname,'../demo_viru/dist/index.html')).href;
    await page.goto(url);
    await page.waitForSelector('#estado');
    await page.evaluate(()=>document.fonts.ready);
    assert.equal(await page.locator('#estado').innerText(),'Faltan S/20');
    await page.screenshot({path:path.join(dest,'mesa-inicio.png'),fullPage:true});
    await page.selectOption('#aporte','20');
    assert.equal(await page.locator('#jabas').innerText(),'24');
    await page.locator('main').screenshot({path:path.join(dest,'mesa-confirmada.png')});
    await page.selectOption('#cupo','12');
    assert.equal(await page.locator('#estado').innerText(),'Faltan S/80');
    for(const [value,state] of [['salio','El camión ya salió'],['solo','Falta confirmar la entrega']]) {
      await page.selectOption('#camion',value);
      assert.equal(await page.locator('#estado').innerText(),state);
    }
    await page.click('#reiniciar');
    await page.click('a[href="#evidencia"]');
    assert.equal(await page.locator('#evidencia').isVisible(),true);
    await page.click('a[href="#prueba"]');
    assert.equal(await page.locator('#prueba').isVisible(),true);
    await page.setViewportSize({width:390,height:844});
    await page.getByRole('link',{name:'Mesa del comité'}).click();
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
    await page.screenshot({path:path.join(dest,'mesa-movil.png'),fullPage:true});
    assert.deepEqual(errors,[]);
  } finally {await browser.close();}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
