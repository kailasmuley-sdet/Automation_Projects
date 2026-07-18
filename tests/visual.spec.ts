import { test } from '@playwright/test';
import { Eyes, Target, ClassicRunner } from '@applitools/eyes-playwright';

// 1. Initialize a runner to manage the test lifecycle synchronously
const runner = new ClassicRunner();
let eyes: Eyes;

test.describe('Sauce Demo Visual Validation', () => {

  test.beforeEach(async ({ page }) => {
    // 2. Pass the runner into the Eyes constructor
    eyes = new Eyes(runner);
    
    // Configure batch details
    eyes.setBatch({ name: 'Sauce Demo Visual Batch' });

    // Open the visual session
    await eyes.open(page, 'Sauce Demo', test.info().title);
  });

  test.afterEach(async () => {
    // 3. CRUCIAL: Use close() instead of closeAsync() to force 
    // Playwright to wait until the cloud upload is 100% complete
    await eyes.close();
  });

  test('Login Page UI Check', async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');
    await eyes.check('Login Window', Target.window().fully());
  });

  test('Inventory Page UI Check', async ({ page }) => {
    await page.goto('https://www.saucedemo.com/');
    await page.fill('#user-name', 'standard_user');
    await page.fill('#password', 'secret_sauce');
    await page.click('#login-button');
    
    await eyes.check('Inventory Window', Target.window().fully());
  });
});

// 4. Optional: Clean up everything after all tests finish
test.afterAll(async () => {
  const allTestResults = await runner.getAllTestResults();
  console.log(allTestResults);
});