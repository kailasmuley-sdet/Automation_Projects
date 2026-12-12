import { test, expect } from '@playwright/test';

test.describe('DemoQA Element Handling Showcase', () => {
  test.beforeEach(async ({ page }) => {
    // Block ad networks so DemoQA loads reliably without timeouts
    await page.route('**/*{googlesyndication,doubleclick,adservice,adnxs}*', (route) =>
      route.abort()
    );
  });

  test('Handle native and custom React dropdowns', async ({ page }) => {
    await page.goto('https://demoqa.com/select-menu', { waitUntil: 'domcontentloaded' });

    // 1. Native HTML select dropdown
    const oldSelect = page.locator('#oldSelectMenu');
    await oldSelect.selectOption({ label: 'Purple' });
    await expect(oldSelect).toHaveValue('4');

    // 2. Custom React dropdown
    await page.locator('#withOptGroup').click();
    await page.getByText('Group 1, option 2', { exact: true }).click();
    await expect(page.locator('#withOptGroup')).toContainText('Group 1, option 2');
  });

  test('Handle alert, confirm, and prompt dialogs', async ({ page }) => {
    await page.goto('https://demoqa.com/alerts', { waitUntil: 'domcontentloaded' });

    // Simple alert
    page.once('dialog', async (dialog) => {
      expect(dialog.message()).toBe('You clicked a button');
      await dialog.accept();
    });
    await page.locator('#alertButton').click();

    // Confirm dialog (dismiss)
    page.once('dialog', async (dialog) => {
      await dialog.dismiss();
    });
    await page.locator('#confirmButton').click();
    await expect(page.locator('#confirmResult')).toContainText('Cancel');

    // Prompt dialog (note DemoQA's intentional typo in #promtButton)
    page.once('dialog', async (dialog) => {
      await dialog.accept('Playwright SDET');
    });
    await page.locator('#promtButton').click();
    await expect(page.locator('#promptResult')).toContainText('Playwright SDET');
  });

  test('Interact with elements inside an iframe', async ({ page }) => {
    await page.goto('https://demoqa.com/frames', { waitUntil: 'domcontentloaded' });

    const frame1 = page.frameLocator('#frame1');
    await expect(frame1.locator('#sampleHeading')).toHaveText('This is a sample page');
  });

  test('Select and verify a date in the date picker', async ({ page }) => {
    await page.goto('https://demoqa.com/date-picker', { waitUntil: 'domcontentloaded' });

    const dateInput = page.locator('#datePickerMonthYearInput');
    await dateInput.click();
    await dateInput.fill('08/15/2026');
    await dateInput.press('Enter');

    await expect(dateInput).toHaveValue('08/15/2026');
  });
});