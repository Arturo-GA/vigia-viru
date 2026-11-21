const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { chromium } = require(path.join(process.argv[2], "playwright"));

(async () => {
  const browser = await chromium.launch({ executablePath: process.argv[3], headless: true });
  try {
    const page = await browser.newPage({viewport:{width:1440,height:1000}});
    const errors=[];
    page.on("pageerror",e=>errors.push(e.message));
    await page.goto(pathToFileURL(path.resolve("demo_viru/dist/index.html")).href);
    await page.locator("#queue .row").first().waitFor();
    assert.equal(await page.locator("#qcount").innerText(),"30 negocios");
    const comparison=await page.evaluate(()=>Object.fromEntries(Object.keys(names).map(m=>{
      const actual=replay(m,60),expected=D.reference[m];
      return [m,actual.urgent===expected.urgent&&actual.days===expected.days&&JSON.stringify(actual.served.map(v=>v.id))===JSON.stringify(expected.ids)];
    })));
    assert.ok(Object.values(comparison).every(Boolean));
    await page.screenshot({path:path.join(process.argv[4],"vigia-desktop.png")});
    await page.locator("#filter").selectOption("Virú");
    assert.equal(await page.locator("#qcount").innerText(),"10 negocios");
    await page.locator("#next").click();
    assert.match(await page.locator("#page").innerText(),/2 de 2/);
    await page.locator("#groupBtn").click();await page.locator("#noteGroup").click();
    await page.locator("#attend").click();await page.locator("#confirm").click();
    assert.equal(await page.locator("#timeleft").innerText(),"54");
    await page.reload();assert.equal(await page.locator("#managed").innerText(),"1");
    await page.locator("#logbtn").click();await page.locator("#reset").click();await page.locator("#yesreset").click();
    assert.equal(await page.locator("#managed").innerText(),"0");
    await page.locator('[data-tab="trial"]').click();
    assert.match(await page.locator("#trial .metrics").innerText(),/2 \/ 4/);
    await page.locator('[data-time="30"]').click();
    await page.locator('[data-schedule="stock"]').click();
    assert.equal(await page.locator("#trial tbody tr").count(),5);
    await page.locator('[data-time="60"]').click();
    await page.locator('[data-tab="impact"]').click();assert.match(await page.locator("#communitySum").innerText(),/70/);
    await page.locator("#val-points").fill("50");assert.match(await page.locator("#bankSum").innerText(),/^S\/ 0/);
    await page.locator("#val-coverage").fill("0");assert.match(await page.locator("#growthSum").innerText(),/^0 /);
    await page.locator('[data-tab="method"]').click();await page.locator("#method details summary").click();
    assert.equal(await page.locator("#method table tbody tr").count(),5);
    await page.setViewportSize({width:390,height:844});await page.locator('[data-tab="desk"]').click();
    for (const tab of ["desk","trial","impact","method"]) {
      await page.locator('[data-tab="'+tab+'"]').click();
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),tab+" desborda en móvil");
    }
    await page.locator('[data-tab="desk"]').click();
    await page.screenshot({path:path.join(process.argv[4],"vigia-mobile.png")});
    const html=fs.readFileSync("Demo_Viru.html","utf8");
    assert.ok(html.includes("window.VIRU_DATA="));
    await page.goto(pathToFileURL(path.resolve("Demo_Viru.html")).href+"#trial");
    assert.match(await page.locator("#trial .metrics").innerText(),/2 \/ 4/);
    assert.deepEqual(errors,[]);
    console.log("OK: 3 órdenes y reloj contrastados con Python; flujo, persistencia, impacto, móvil y versión sin conexión.");
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
