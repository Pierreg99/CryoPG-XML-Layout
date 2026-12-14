const { test, expect } = require("@playwright/test");
test.beforeEach(async ({ page }) => {
  await page.goto("/apps/studio/");
});
test("palette, device profile and keyboard controls", async ({ page }) => {
  await expect(page.locator("#status")).toContainText("Well-formed");
  await page.getByRole("button", {name:"Add Card"}).focus();
  await page.keyboard.press("Enter");
  await expect(page.locator("#source")).toHaveValue(/<Card text="Card"\/>/);
  await page.locator("#device").selectOption("phone");
  await expect(page.locator("#preview")).toHaveClass("phone");
  const from = page.getByRole("button", {name:"Add Button"});
  const to = page.locator("#drop-zone");
  await from.scrollIntoViewIfNeeded();
  await to.scrollIntoViewIfNeeded();
  await from.hover();
  await page.mouse.down();
  try {
    await to.hover();
    await to.hover(); // Chromium requires a second move for dragover.
  } finally { await page.mouse.up(); }
  await expect(page.locator("#source")).toHaveValue(/<Button text="Button"\/>/);
});
test("malformed and DTD rejection, markup rendered inert", async ({ page }) => {
  const source = page.locator("#source");
  await source.fill("<x>");
  await expect(page.locator("#status")).toContainText("Invalid XML");
  await source.fill("<!DOCTYPE x><x/>");
  await expect(page.locator("#status")).toContainText("DOCTYPE");
  await source.fill('<Layout><script text="alert(1)"/><Card text="&lt;img src=x onerror=alert(1)&gt;"/></Layout>');
  await expect(page.locator("#preview")).toContainText("<img src=x onerror=alert(1)>");
  await expect(page.locator("#preview script, #preview img")).toHaveCount(0);
});
test("import and export", async ({ page }) => {
  await page.locator("#file").setInputFiles({name:"test.xml",mimeType:"application/xml",buffer:Buffer.from('<Layout title="Imported"/>')});
  await expect(page.locator("#source")).toHaveValue('<Layout title="Imported"/>');
  const download = page.waitForEvent("download");
  await page.getByRole("button", {name:"Export XML"}).click();
  expect((await download).suggestedFilename()).toBe("layout.xml");
});

test("drop handler rejects unsupported payloads and inserts allowed components", async ({page}) => {
  const target = page.locator("#drop-zone");
  const source = page.locator("#source");
  const before = await source.inputValue();
  const invalid = await page.evaluateHandle(() => {const t=new DataTransfer(); t.setData("text/plain","script"); return t;});
  await target.dispatchEvent("drop", {dataTransfer:invalid});
  await expect(source).toHaveValue(before);
  await expect(page.locator("#status")).toContainText("Unsupported component");
  const valid = await page.evaluateHandle(() => {const t=new DataTransfer(); t.setData("text/plain","Header"); return t;});
  await target.dispatchEvent("drop", {dataTransfer:valid});
  await expect(source).toHaveValue(/<Header text="Header"\/>/);
});
test("accessible names, keyboard navigation and 320px reflow", async ({page}) => {
  await page.setViewportSize({width:320,height:800});
  await page.keyboard.press("Tab");
  await expect(page.getByRole("link",{name:"Skip to XML editor"})).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.getByRole("textbox",{name:"XML source"})).toBeFocused();
  await expect(page.getByLabel("Open XML")).toBeAttached();
  await page.getByRole("button",{name:"Add Header"}).focus();
  await page.keyboard.press("Space");
  await expect(page.locator("#source")).toHaveValue(/<Header text="Header"\/>/);
  await page.getByLabel("Preview width").selectOption("desktop");
  expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(320);
  await expect(page.getByRole("region",{name:"Scrollable layout preview"})).toBeAttached();
});
test("automated WCAG A/AA scan", async ({page}) => {
  await page.evaluate(require("axe-core").source);
  // Playwright injects the local test library; the application CSP stays enabled.
  const result = await page.evaluate(async () => window.axe.run({runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa"]}}));
  expect(result.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)}))).toEqual([]);
});
