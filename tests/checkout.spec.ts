import { test, expect } from '@applitools/eyes-playwright/fixture';
import { LoginPage } from '../pages/LoginPage';
import { InventoryPage } from '../pages/InventoryPage';
import { CartPage } from '../pages/CartPage';
import { CheckoutPage } from '../pages/CheckoutPage';

test('Complete the Sauce Demo checkout flow using POM', async ({ page }) => {
    const loginPage = new LoginPage(page);
    const inventoryPage = new InventoryPage(page);
    const cartPage = new CartPage(page);
    const checkoutPage = new CheckoutPage(page);

    // 1. Login
    await loginPage.navigateTo();
    await loginPage.login('standard_user', 'secret_sauce');

    // 2. Add Item & Go to Cart
    await inventoryPage.addBackpackToCart();
    await page.click('.shopping_cart_link');

    // 3. Cart Checkout
    await page.click('#checkout');

    // 4. Fill Info & Finish
    await checkoutPage.fillInformation('John', 'Doe', '12345');
    await checkoutPage.finishCheckout();

    // 5. Assert
    await expect(page.locator('.complete-header')).toHaveText('Thank you for your order!');
});