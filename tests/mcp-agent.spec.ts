import { expect, test } from '@playwright/test';

test('sorts by price and adds the Sauce Labs Onesie to the cart', async ({ page }) => {
  await page.goto('https://www.saucedemo.com/');
  await page.getByRole('textbox', { name: 'Username' }).fill('standard_user');
  await page.getByRole('textbox', { name: 'Password' }).fill('secret_sauce');
  await page.getByRole('button', { name: 'Login' }).click();

  await expect(page).toHaveURL(/\/inventory\.html$/);
  await page.getByRole('combobox', { name: 'Sort products' }).selectOption({
    label: 'Price (low to high)',
  });

  const firstProduct = page.locator('.inventory_item').first();
  await expect(firstProduct.getByText('Sauce Labs Onesie', { exact: true })).toBeVisible();
  await expect(firstProduct.getByText('$7.99', { exact: true })).toBeVisible();

  await page.locator('[data-test="add-to-cart-sauce-labs-onesie"]').click();
  await page.locator('[data-test="shopping-cart-link"]').click();

  await expect(page).toHaveURL(/\/cart\.html$/);
  await expect(
    page.getByRole('button', { name: 'View details for Sauce Labs Onesie' }),
  ).toBeVisible();
  await expect(page.getByText('$7.99', { exact: true })).toBeVisible();
});
