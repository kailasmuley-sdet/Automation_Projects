import { Page, Locator } from '@playwright/test';

// Create a CheckoutPage class following our POM pattern.
// It needs locators for: First Name input ('#first-name'), Last Name input ('#last-name'), Postal Code input ('#postal-code'), 'Continue' button ('#continue'), 'Finish' button ('#finish'), and the complete header text ('.complete-header').
// Add a method 'fillInformation(firstName, lastName, zipCode)' to fill the form and click continue.
// Add a method 'finishCheckout()' to click the finish button.
export class CheckoutPage {
    private page: Page;
    private firstNameInput: Locator;
    private lastNameInput: Locator;
    private postalCodeInput: Locator;
    private continueButton: Locator;
    private finishButton: Locator;
    private completeHeader: Locator;

    constructor(page: Page) {
        this.page = page;
        this.firstNameInput = page.locator('#first-name');
        this.lastNameInput = page.locator('#last-name');
        this.postalCodeInput = page.locator('#postal-code');
        this.continueButton = page.locator('#continue');
        this.finishButton = page.locator('#finish');
        this.completeHeader = page.locator('.complete-header');
    }

    async fillInformation(firstName: string, lastName: string, zipCode: string) {
        await this.firstNameInput.fill(firstName);
        await this.lastNameInput.fill(lastName);
        await this.postalCodeInput.fill(zipCode);
        await this.continueButton.click();
    }

    async finishCheckout() {
        await this.finishButton.click();
    }
}
