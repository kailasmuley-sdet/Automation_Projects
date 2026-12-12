# Replace 1.61.1 with your exact `npx playwright --version` output
FROM mcr.microsoft.com/playwright:v1.61.1-noble

WORKDIR /app

# Install dependencies using clean lockfile install
COPY package*.json ./
RUN npm ci

# Copy test suite, page objects, and config
COPY . .

# Run tests in headless Chromium by default
CMD ["npx", "playwright", "test", "--project=chromium"]