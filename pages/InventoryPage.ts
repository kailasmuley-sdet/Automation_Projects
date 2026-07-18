import { Page, Locator } from '@playwright/test';

// Using the same structural pattern as LoginPage, create an InventoryPage class.
// It needs a locator for the 'Sauce Labs Backpack' add-to-cart button ('#add-to-cart-sauce-labs-backpack')
// and a locator for the shopping cart badge/link ('.shopping_cart_link').
// Add a method to add the backpack to the cart and another method to click the cart link.
export class InventoryPage {
    private page: Page;
    private addToCartButton: Locator;
    private cartLink: Locator;
    constructor(page: Page) {
        this.page = page;
        this.addToCartButton = page.locator('#add-to-cart-sauce-labs-backpack');
        this.cartLink = page.locator('.shopping_cart_link');
    }

    async addBackpackToCart() {
        await this.addToCartButton.click();
    }

    async clickCartLink() {
        await this.cartLink.click();
    }
}
