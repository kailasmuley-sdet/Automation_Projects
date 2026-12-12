# Playwright TypeScript & AI-Augmented Test Automation Suite

[![Playwright Tests](https://github.com/kailasmuley-sdet/Automation_Projects/actions/workflows/playwright.yml/badge.svg)](https://github.com/kailasmuley-sdet/Automation_Projects/actions/workflows/playwright.yml)

End-to-end, visual regression, and AI-agent-assisted browser automation framework built with **Playwright**, **TypeScript**, **Docker**, and **GitHub Actions**.

## Problem Statement

Modern web applications require fast, deterministic regression checks that validate both functional workflows and visual layout integrity without incurring heavy licensing costs or flaky CI runs. This framework demonstrates a production-ready test architecture that combines Page Object Model (POM) maintainability, zero-cost Linux-aligned visual regression, ad-network request interception, containerized execution, and automated CI reporting.

## Tech Stack & AI Tools

| Layer | Tools & Practices |
| :--- | :--- |
| **Core Framework** | Playwright Test, TypeScript, Node.js |
| **Architecture** | Page Object Model (`pages/`), resilient `data-test` & role locators, network route blocking |
| **Visual Regression** | Native Playwright `toHaveScreenshot()` with Linux CI baseline snapshots |
| **AI-Assisted Engineering** | GitHub Copilot (few-shot POM scaffolding), Playwright MCP Server (live agent-driven browser exploration & test generation) |
| **Containerization & CI/CD** | Docker (`mcr.microsoft.com/playwright`), GitHub Actions (`ubuntu-latest`), automated HTML report artifacts |

## Project Structure

```text
Automation_Projects/
├── .github/workflows/
│   └── playwright.yml            # CI pipeline running Chromium suite & uploading HTML reports
├── .vscode/
│   └── mcp.json                  # Playwright MCP server configuration for Copilot Agent mode
├── pages/                        # Page Object Model classes
│   ├── LoginPage.ts
│   ├── InventoryPage.ts
│   ├── CartPage.ts
│   └── CheckoutPage.ts
├── tests/
│   ├── login.spec.ts             # Sauce Demo valid & invalid authentication flows
│   ├── checkout.spec.ts          # End-to-end cart & checkout flow using POM
│   ├── visual.spec.ts            # Full-page visual regression checks (Login & Inventory)
│   ├── visual.spec.ts-snapshots/ # Linux baseline PNG snapshots for CI parity
│   ├── mcp-agent.spec.ts         # Price-sort & cart flow generated via Playwright MCP agent
│   └── demoqa-elements.spec.ts   # Dropdowns, dialogs, iframes, & date picker with ad blocking
├── Dockerfile                    # Containerized Linux test runner
├── .dockerignore
├── playwright.config.ts
└── package.json
```

## Test Coverage (10 Automated Checks)

* **Authentication (`login.spec.ts`):** Validates successful login and error handling for locked/invalid credentials on Sauce Demo.
* **E2E Checkout (`checkout.spec.ts`):** Executes full login-to-order-confirmation workflow via modular POM classes (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`).
* **Visual Regression (`visual.spec.ts`):** Compares full-page screenshots of Sauce Demo Login and Inventory screens against Linux baselines with `maxDiffPixelRatio: 0.02`.
* **AI-Agent Flow (`mcp-agent.spec.ts`):** Explored and generated using Playwright MCP in VS Code Agent mode—sorts products by price (low to high), verifies `Sauce Labs Onesie` (`$7.99`), and validates cart state.
* **Complex UI Controls (`demoqa-elements.spec.ts`):** Handles native HTML selects, custom React dropdowns, browser alert/confirm/prompt dialogs, iframes, and date pickers while blocking third-party ad networks via `page.route()`.

## How to Run

### Prerequisites
* Node.js (LTS)
* npm
* Docker Desktop *(optional, for containerized execution)*

### 1. Local Execution
```bash
# Clone the repository
git clone [https://github.com/kailasmuley-sdet/Automation_Projects.git](https://github.com/kailasmuley-sdet/Automation_Projects.git)
cd Automation_Projects

# Install dependencies and Chromium browser
npm ci
npx playwright install --with-deps chromium

# Run the full Chromium test suite
npx playwright test --project=chromium

# Open the interactive HTML report
npx playwright show-report
```

### 2. Docker Execution (Matches Linux CI Environment)
```bash
# Build the test image
docker build -t playwright-ai-suite .

# Run all tests inside the Linux container
docker run --rm --ipc=host playwright-ai-suite
```

### 3. Updating Visual Baselines
Because GitHub Actions runs on Ubuntu Linux, regenerate visual snapshots inside Docker so font rendering matches CI:
```bash
docker run --name pw-snap playwright-ai-suite npx playwright test tests/visual.spec.ts --project=chromium --update-snapshots
docker cp pw-snap:/app/tests/visual.spec.ts-snapshots ./tests/
docker rm pw-snap
```

## CI/CD Pipeline

Every push or pull request to `main` triggers `.github/workflows/playwright.yml`:
1. Installs Node.js dependencies via `npm ci` and Chromium with OS dependencies.
2. Executes all 10 Playwright tests against the committed Linux visual baselines.
3. Uploads the generated `playwright-report` directory as a downloadable GitHub Actions artifact (14-day retention).