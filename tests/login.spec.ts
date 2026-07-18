import { test, expect } from '@applitools/eyes-playwright/fixture';

// Playwright TypeScript tests for www.saucedemo.com
// Test 1: Successful login using credentials 'standard_user' and 'secret_sauce'. Verify the URL changes to '/inventory.html'.
test('Successful login with standard_user', async ({ page }) => {
  await page.goto('https://www.saucedemo.com/');
  await page.fill('#user-name', 'standard_user');
  await page.fill('#password', 'secret_sauce');
  await page.click('#login-button');
  await expect(page).toHaveURL(/.*inventory.html/);
});

// Test 2: Failed login using credentials 'locked_out_user' and 'secret_sauce'. Verify the error message contains 'Sorry, this user has been locked out'.
test('Failed login with locked_out_user', async ({ page }) => {
  await page.goto('https://www.saucedemo.com/');
  await page.fill('#user-name', 'locked_out_user');
  await page.fill('#password', 'secret_sauce');
  await page.click('#login-button');
  const errorMessage = await page.locator('[data-test="error"]');
  await expect(errorMessage).toContainText('Sorry, this user has been locked out');
});