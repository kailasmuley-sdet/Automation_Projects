import { test, expect } from '@playwright/test';

test.describe('Sauce Demo Visual Validation', () => {
  test('Login Page UI Check', async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');
    await expect(page).toHaveScreenshot('login-page.png', {
      fullPage: true,
      maxDiffPixelRatio: 0.02,
    });
  });

  test('Inventory Page UI Check', async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    await expect(page).toHaveURL(/.*inventory.html/);

    await expect(page).toHaveScreenshot('inventory-page.png', {
      fullPage: true,
      maxDiffPixelRatio: 0.02,
    });
  });
});