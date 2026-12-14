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
  await page.getByRole("button", {name:"Add Button"}).dragTo(page.locator("#preview"));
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
