import { Page, Locator } from '@playwright/test';

// Create a CartPage class following our POM pattern.
// It needs a locator for the 'Checkout' button ('#checkout').
// Add a method to click the checkout button.
export class CartPage {
    readonly page: Page;
    private checkoutButton: Locator;

    constructor(page: Page) {
        this.page = page;
        this.checkoutButton = page.locator('#checkout');
    }

    async clickCheckoutButton() {
        await this.checkoutButton.click();
    }
}
