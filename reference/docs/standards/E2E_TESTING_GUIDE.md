# E2E Testing Guide - Real User Simulation

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ MANDATORY - Prevents "tests pass but app is broken"

---

## ⚠️ CRITICAL PROBLEM: Tests Pass, But App is Broken

### The Problem

**Scenario**: 
- ✅ Unit tests: 100% pass
- ✅ Integration tests: 100% pass  
- ✅ SonarQube: Green
- ❌ **Real user tries app**: CRASHES, UI broken, features don't work

**Why This Happens**:
1. **Mocked dependencies**: Tests use mocks, not real services
2. **Isolated tests**: Don't test complete user flows
3. **No visual validation**: Tests check data, not UI appearance
4. **No real network**: Tests use local/mocked APIs
5. **No real state**: Tests don't persist state between actions
6. **Fast-forwarded time**: Tests skip animations, loading states
7. **No human errors**: Tests always click correct buttons, never typos

### The Solution: **Real User Simulation Tests**

**Automated E2E tests that**:
- ✅ Run against REAL backend (staging environment)
- ✅ Use REAL database (not mocked)
- ✅ Simulate REAL user interactions (clicks, typing, scrolling)
- ✅ Wait for REAL async operations (network, animations)
- ✅ Take SCREENSHOTS for visual regression
- ✅ Test CRITICAL user flows (signup → catch upload → feed view)
- ✅ Run AUTOMATICALLY in CI/CD (no human needed)

---

## 1. E2E Testing Strategy

### 1.1 What to Test E2E

**Focus on CRITICAL user journeys** (10% of tests, 90% of value):

| Flow | Priority | Why Critical |
|------|----------|--------------|
| **Auth Flow** | P0 | Can't use app without auth |
| **Catch Upload** | P0 | Core feature, revenue-driving |
| **Feed View** | P0 | Main screen, first impression |
| **Booking Flow** | P0 | Revenue-generating (51% of total revenue) |
| **Map Search** | P1 | High usage, complex (geospatial) |
| **Profile Edit** | P1 | User retention (personalization) |
| **Competition Entry** | P1 | Engagement driver |
| **Product Catalog** | P2 | Catalog-only in MVP (no purchase flow) |

**Don't E2E test**: Low-value, easy-to-unit-test logic (e.g., date formatting, validation)

### 1.2 E2E Tools

| Tool | Use Case | Cost |
|------|----------|------|
| **Playwright** (Backend Web) | Browser automation, API testing | Free |
| **Flutter Integration Tests** | Mobile E2E (iOS/Android simulators) | Free |
| **Maestro** | Mobile E2E (simple YAML, no code) | Free |
| **Appium** (Optional) | Cross-platform mobile (complex) | Free |
| **Flutter Goldens** (Visual Regression) | Screenshot diffs (mobile) | **Free** (**MANDATORY for bootstrap**) |
| **Playwright Screenshots** (Visual Regression) | Screenshot diffs (backend) | **Free** (**MANDATORY for bootstrap**) |
| **Percy** (Visual Regression) | Screenshot diffs (paid) | $99/month (**EVITAR em bootstrap**) |
| **Lighthouse CI** (Performance) | Performance, a11y, SEO audits | Free (**MANDATORY**) |
| **Pact** (Contract Testing) | API contract verification | Free (**MANDATORY**) |
| **BrowserStack** (Device Cloud) | Real devices (iOS/Android) | $39/month (optional) |

**Critical for LLM-Developed Code**:
- Backend: **Playwright** + **Playwright Screenshots (FREE)** + **Lighthouse CI** + **Pact** (all mandatory)
- Mobile: **Flutter Integration Tests** + **Maestro** + **Flutter Golden Tests (FREE)** (all mandatory)
- **WHY**: LLMs break UI/CSS/performance without noticing. Visual + performance + contract tests catch this.
- **Percy ($99/month)**: Optional paid tier (NOT NECESSARY for bootstrap - use FREE alternatives)

---

## 2. Backend E2E Tests (Playwright)

### 2.1 Setup Playwright

**Install**:

```bash
cd backend
npm install -D @playwright/test
npx playwright install # Installs browsers (Chromium, Firefox, WebKit)
```

**Configure** (`backend/playwright.config.ts`):

```typescript
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './test/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: process.env.API_BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'Mobile Chrome',
      use: { ...devices['Pixel 5'] },
    },
  ],
  webServer: {
    command: 'npm run start:e2e', // Starts backend in test mode
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
  },
});
```

### 2.2 Critical Flow: Auth → Catch Upload → Feed

**File**: `backend/test/e2e/critical-user-flow.spec.ts`

```typescript
import { test, expect } from '@playwright/test';

test.describe('Critical User Flow: Signup → Upload Catch → View Feed', () => {
  test('should complete full user journey without errors', async ({ page }) => {
    // 1. SIGNUP
    await page.goto('/signup');
    await page.fill('[data-testid="signup-email"]', 'testuser@pescaria.app');
    await page.fill('[data-testid="signup-password"]', 'SecurePass123!');
    await page.fill('[data-testid="signup-name"]', 'João Silva');
    await page.click('[data-testid="signup-submit"]');
    
    // Wait for redirect to onboarding
    await expect(page).toHaveURL(/\/onboarding/);
    // Note: Playwright tests use actual rendered text after i18n translation
    await expect(page.locator('text=Bem-vindo')).toBeVisible();

    // 2. ONBOARDING (skip for speed)
    await page.click('[data-testid="onboarding-skip"]');

    // 3. HOME SCREEN (Feed)
    await expect(page).toHaveURL(/\/feed/);
    await expect(page.locator('[data-testid="feed-header"]')).toBeVisible();

    // 4. UPLOAD CATCH
    await page.click('[data-testid="upload-catch-fab"]');
    await expect(page).toHaveURL(/\/catches\/new/);

    // Fill catch form
    await page.fill('[data-testid="catch-species"]', 'Tucunaré');
    await page.click('[data-testid="species-suggestion-0"]'); // Select first suggestion
    await page.fill('[data-testid="catch-weight"]', '5.2'); // 5.2kg
    await page.fill('[data-testid="catch-length"]', '52'); // 52cm
    await page.fill('[data-testid="catch-caption"]', 'Meu primeiro tucunaré! 🎣');

    // Upload photo (use test image)
    const fileChooserPromise = page.waitForEvent('filechooser');
    await page.click('[data-testid="catch-photo-upload"]');
    const fileChooser = await fileChooserPromise;
    await fileChooser.setFiles('./test/fixtures/catch-photo.jpg');

    // Wait for photo preview
    await expect(page.locator('[data-testid="catch-photo-preview"]')).toBeVisible();

    // Submit catch
    await page.click('[data-testid="catch-submit"]');

    // Wait for upload (shows loading spinner)
    await expect(page.locator('[data-testid="upload-spinner"]')).toBeVisible();
    await expect(page.locator('[data-testid="upload-spinner"]')).not.toBeVisible({ timeout: 10000 });

    // 5. SUCCESS: Redirected to catch detail
    await expect(page).toHaveURL(/\/catches\/[a-z0-9-]+/);
    await expect(page.locator('text=Meu primeiro tucunaré!')).toBeVisible();
    await expect(page.locator('text=5.2 kg')).toBeVisible();
    await expect(page.locator('text=52 cm')).toBeVisible();

    // 6. NAVIGATE TO FEED: Verify catch appears
    await page.click('[data-testid="nav-feed"]');
    await expect(page).toHaveURL(/\/feed/);
    
    // Wait for feed to load
    await page.waitForSelector('[data-testid="catch-card"]', { timeout: 5000 });
    
    // Verify our catch is in feed (check caption)
    const catchCards = page.locator('[data-testid="catch-card"]');
    const ourCatch = catchCards.filter({ hasText: 'Meu primeiro tucunaré!' });
    await expect(ourCatch).toBeVisible();
    await expect(ourCatch.locator('text=5.2 kg')).toBeVisible();

    // 7. VISUAL VALIDATION: Take screenshot for regression
    await expect(page).toHaveScreenshot('feed-with-catch.png', {
      fullPage: true,
      mask: [page.locator('[data-testid="user-avatar"]')], // Mask dynamic content
    });
  });
});
```

### 2.3 Smoke Tests (Fast Checks)

**File**: `backend/test/e2e/smoke-tests.spec.ts`

```typescript
import { test, expect } from '@playwright/test';

test.describe('Smoke Tests (Run on Every Deploy)', () => {
  test('API health check returns 200', async ({ request }) => {
    const response = await request.get('/health');
    expect(response.ok()).toBeTruthy();
    expect(response.status()).toBe(200);
    
    const body = await response.json();
    expect(body.status).toBe('ok');
    expect(body.database).toBe('connected');
    expect(body.redis).toBe('connected');
  });

  test('Homepage loads without errors', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveTitle(/Pescaria/);
    await expect(page.locator('[data-testid="hero-section"]')).toBeVisible();
  });

  test('Feed loads 10 catches', async ({ page }) => {
    // Login first (use test user)
    await page.goto('/login');
    await page.fill('[data-testid="login-email"]', 'test@pescaria.app');
    await page.fill('[data-testid="login-password"]', 'password123');
    await page.click('[data-testid="login-submit"]');

    // Navigate to feed
    await expect(page).toHaveURL(/\/feed/);
    
    // Wait for catches to load
    await page.waitForSelector('[data-testid="catch-card"]');
    
    // Verify at least 10 catches visible
    const catchCards = page.locator('[data-testid="catch-card"]');
    const count = await catchCards.count();
    expect(count).toBeGreaterThanOrEqual(10);
  });

  test('Map renders with markers', async ({ page }) => {
    await page.goto('/map');
    
    // Wait for map to initialize
    await page.waitForSelector('.mapboxgl-map', { timeout: 10000 });
    
    // Verify markers are rendered
    const markers = page.locator('.mapboxgl-marker');
    const count = await markers.count();
    expect(count).toBeGreaterThan(0);
  });

  test('Search returns results', async ({ page }) => {
    await page.goto('/');
    
    // Type search query
    await page.fill('[data-testid="search-input"]', 'Tucunaré');
    await page.press('[data-testid="search-input"]', 'Enter');
    
    // Wait for results
    await page.waitForSelector('[data-testid="search-result"]');
    
    // Verify results shown
    const results = page.locator('[data-testid="search-result"]');
    const count = await results.count();
    expect(count).toBeGreaterThan(0);
  });
});
```

### 2.4 API Contract Tests

**File**: `backend/test/e2e/api-contracts.spec.ts`

```typescript
import { test, expect } from '@playwright/test';

test.describe('API Contract Tests (Schema Validation)', () => {
  test('GET /api/v1/catches returns correct schema', async ({ request }) => {
    const response = await request.get('/api/v1/catches?limit=1');
    expect(response.ok()).toBeTruthy();
    
    const body = await response.json();
    
    // Validate response structure
    expect(body).toHaveProperty('data');
    expect(body).toHaveProperty('meta');
    expect(body.data).toBeInstanceOf(Array);
    expect(body.data.length).toBeGreaterThan(0);
    
    // Validate catch schema
    const catch_ = body.data[0];
    expect(catch_).toMatchObject({
      catchId: expect.any(String),
      userId: expect.any(String),
      fishSpeciesId: expect.any(String),
      weightGrams: expect.any(Number),
      lengthCm: expect.any(Number),
      caption: expect.any(String),
      createdAt: expect.stringMatching(/^\d{4}-\d{2}-\d{2}T/), // ISO 8601
      photoUrls: expect.arrayContaining([expect.any(String)]),
    });
  });

  test('POST /api/v1/catches validates required fields', async ({ request }) => {
    const response = await request.post('/api/v1/catches', {
      data: {
        // Missing required fields (fishSpeciesId, weightGrams)
        caption: 'Test catch',
      },
      headers: {
        'Authorization': 'Bearer test-token',
      },
    });
    
    expect(response.status()).toBe(400);
    
    const body = await response.json();
    expect(body.message).toContain('fishSpeciesId');
    expect(body.message).toContain('weightGrams');
  });
});
```

---

## 3. Mobile E2E Tests (Flutter Integration Tests)

### 3.1 Setup Flutter Integration Tests

**Create test driver** (`mobile/test_driver/integration_test.dart`):

```dart
import 'package:integration_test/integration_test_driver.dart';

Future<void> main() => integrationDriver();
```

### 3.2 Critical Flow: Auth → Upload → Feed

**File**: `mobile/integration_test/critical_user_flow_test.dart`

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:pescaria_app/main.dart' as app;

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  group('Critical User Flow: Signup → Upload Catch → View Feed', () {
    testWidgets('should complete full user journey without errors', (WidgetTester tester) async {
      // Start app
      app.main();
      await tester.pumpAndSettle();

      // 1. SIGNUP
      await tester.tap(find.text('auth.signup_button'.tr())); // Finds "Criar Conta" button via i18n
      await tester.pumpAndSettle();

      await tester.enterText(find.byKey(const Key('signup-email')), 'testuser@pescaria.app');
      await tester.enterText(find.byKey(const Key('signup-password')), 'SecurePass123!');
      await tester.enterText(find.byKey(const Key('signup-name')), 'João Silva');
      
      await tester.tap(find.byKey(const Key('signup-submit')));
      await tester.pumpAndSettle(const Duration(seconds: 3)); // Wait for API

      // 2. ONBOARDING (skip)
      expect(find.text('onboarding.welcome'.tr()), findsOneWidget); // "Bem-vindo"
      await tester.tap(find.text('onboarding.skip'.tr())); // "Pular"
      await tester.pumpAndSettle();

      // 3. HOME SCREEN (Feed)
      expect(find.byKey(const Key('feed-screen')), findsOneWidget);

      // 4. UPLOAD CATCH
      await tester.tap(find.byKey(const Key('upload-catch-fab')));
      await tester.pumpAndSettle();

      // Fill catch form
      await tester.enterText(find.byKey(const Key('catch-species')), 'Tucunaré');
      await tester.pumpAndSettle(const Duration(milliseconds: 500)); // Wait for suggestions
      await tester.tap(find.text('Tucunaré-Açu').first);
      await tester.pumpAndSettle();

      await tester.enterText(find.byKey(const Key('catch-weight')), '5.2');
      await tester.enterText(find.byKey(const Key('catch-length')), '52');
      await tester.enterText(find.byKey(const Key('catch-caption')), 'Meu primeiro tucunaré! 🎣');

      // Upload photo (in real test, use image_picker_platform_interface mock)
      await tester.tap(find.byKey(const Key('catch-photo-upload')));
      await tester.pumpAndSettle();
      // Mock photo picker selects test image automatically

      // Wait for photo preview
      expect(find.byKey(const Key('catch-photo-preview')), findsOneWidget);

      // Submit catch
      await tester.tap(find.byKey(const Key('catch-submit')));
      
      // Wait for upload (shows loading)
      expect(find.byType(CircularProgressIndicator), findsOneWidget);
      await tester.pumpAndSettle(const Duration(seconds: 10)); // Wait for upload

      // 5. SUCCESS: Catch detail screen
      expect(find.text('Meu primeiro tucunaré! 🎣'), findsOneWidget);
      expect(find.text('5.2 kg'), findsOneWidget);
      expect(find.text('52 cm'), findsOneWidget);

      // 6. NAVIGATE TO FEED
      await tester.tap(find.byIcon(Icons.home));
      await tester.pumpAndSettle();

      // Wait for feed to load
      await tester.pumpAndSettle(const Duration(seconds: 2));

      // Verify our catch appears in feed
      expect(find.text('Meu primeiro tucunaré! 🎣'), findsAtLeastNWidgets(1));
      expect(find.text('5.2 kg'), findsAtLeastNWidgets(1));
    });
  });

  group('Smoke Tests (Fast Checks)', () {
    testWidgets('app launches without crashing', (WidgetTester tester) async {
      app.main();
      await tester.pumpAndSettle();
      
      // Verify splash screen or initial screen loads
      expect(find.byType(MaterialApp), findsOneWidget);
    });

    testWidgets('login screen renders correctly', (WidgetTester tester) async {
      app.main();
      await tester.pumpAndSettle();
      
      await tester.tap(find.text('auth.login_button'.tr())); // \"Entrar\"
      await tester.pumpAndSettle();
      
      expect(find.byKey(const Key('login-email')), findsOneWidget);
      expect(find.byKey(const Key('login-password')), findsOneWidget);
      expect(find.byKey(const Key('login-submit')), findsOneWidget);
    });

    testWidgets('feed loads and displays catches', (WidgetTester tester) async {
      // Login first (use test credentials)
      app.main();
      await tester.pumpAndSettle();
      
      await tester.tap(find.text('auth.login_button'.tr())); // \"Entrar\"
      await tester.pumpAndSettle();
      
      await tester.enterText(find.byKey(const Key('login-email')), 'test@pescaria.app');
      await tester.enterText(find.byKey(const Key('login-password')), 'password123');
      await tester.tap(find.byKey(const Key('login-submit')));
      await tester.pumpAndSettle(const Duration(seconds: 3));
      
      // Verify feed screen
      expect(find.byKey(const Key('feed-screen')), findsOneWidget);
      
      // Verify at least one catch card
      expect(find.byKey(const Key('catch-card')), findsAtLeastNWidgets(1));
    });
  });
}
```

**Run Integration Tests**:

```bash
# Run on iOS Simulator
flutter test integration_test/critical_user_flow_test.dart -d iPhone

# Run on Android Emulator
flutter test integration_test/critical_user_flow_test.dart -d emulator-5554

# Run with video recording (requires flutter_driver)
flutter drive \
  --driver=test_driver/integration_test.dart \
  --target=integration_test/critical_user_flow_test.dart
```

---

## 4. Maestro Tests (Simple YAML, No Code)

### 4.1 Setup Maestro

```bash
# Install Maestro CLI
curl -Ls "https://get.maestro.mobile.dev" | bash

# Verify installation
maestro --version
```

### 4.2 Critical Flow (YAML)

**File**: `mobile/.maestro/critical-user-flow.yaml`

```yaml
appId: br.app.pescaria
---
# Critical User Flow: Signup → Upload Catch → View Feed

- launchApp
# Note: Maestro tests use actual UI text, so Portuguese strings are correct here
# The app translates via i18n at runtime
- assertVisible: "Criar Conta"

# 1. SIGNUP
- tapOn: "Criar Conta"
- inputText: "testuser@pescaria.app"
- tapOn:
    id: "signup-email"
- inputText: "SecurePass123!"
- tapOn:
    id: "signup-password"
- inputText: "João Silva"
- tapOn:
    id: "signup-name"
- tapOn: "Enviar"

# Wait for API response
- waitForAnimationToEnd:
    timeout: 5000

# 2. ONBOARDING
# Note: Maestro uses actual UI text after i18n translation
- assertVisible: "Bem-vindo"
- tapOn: "Pular"

# 3. HOME SCREEN
- assertVisible:
    id: "feed-screen"

# 4. UPLOAD CATCH
- tapOn:
    id: "upload-catch-fab"
- assertVisible: "Nova Captura"

# Fill form
- inputText: "Tucunaré"
- tapOn:
    id: "catch-species"
- tapOn: "Tucunaré-Açu"

- inputText: "5.2"
- tapOn:
    id: "catch-weight"

- inputText: "52"
- tapOn:
    id: "catch-length"

- inputText: "Meu primeiro tucunaré! 🎣"
- tapOn:
    id: "catch-caption"

# Upload photo (mock)
- tapOn:
    id: "catch-photo-upload"
- waitForAnimationToEnd:
    timeout: 2000

# Submit
- tapOn: "Publicar"
- waitForAnimationToEnd:
    timeout: 10000

# 5. VERIFY SUCCESS
- assertVisible: "Meu primeiro tucunaré! 🎣"
- assertVisible: "5.2 kg"

# 6. GO TO FEED
- tapOn:
    id: "nav-feed"
- waitForAnimationToEnd:
    timeout: 3000

# Verify catch in feed
- assertVisible: "Meu primeiro tucunaré! 🎣"

# Take screenshot
- screenshot: critical-flow-complete.png
```

**Run Maestro Test**:

```bash
# iOS
maestro test mobile/.maestro/critical-user-flow.yaml --device "iPhone 14"

# Android
maestro test mobile/.maestro/critical-user-flow.yaml --device emulator-5554
```

---

## 5. Visual Regression Testing

### 5.1 Percy (Screenshot Diffing)

**Install**:

```bash
npm install -D @percy/playwright
```

**Add to Playwright test**:

```typescript
import percySnapshot from '@percy/playwright';

test('feed visual regression', async ({ page }) => {
  await page.goto('/feed');
  await page.waitForSelector('[data-testid="catch-card"]');
  
  // Take Percy snapshot (compares with baseline)
  await percySnapshot(page, 'Feed Page');
});
```

**Run with Percy**:

```bash
export PERCY_TOKEN=<your-token>
npx percy exec -- npx playwright test
```

### 5.2 Flutter Golden Tests

**File**: `mobile/test/features/catches/presentation/widgets/catch_card_golden_test.dart`

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_toolkit/golden_toolkit.dart';
import 'package:pescaria_app/features/catches/presentation/widgets/catch_card_widget.dart';

void main() {
  testGoldens('CatchCard golden test', (WidgetTester tester) async {
    final builder = DeviceBuilder()
      ..overrideDevicesForAllScenarios(devices: [
        Device.phone,
        Device.iphone11,
        Device.tabletPortrait,
      ])
      ..addScenario(
        widget: CatchCardWidget(catch_: mockCatch),
        name: 'default state',
      )
      ..addScenario(
        widget: CatchCardWidget(catch_: mockValidatedCatch),
        name: 'validated badge',
      );

    await tester.pumpDeviceBuilder(builder);

    await screenMatchesGolden(tester, 'catch_card');
  });
}
```

**Generate goldens**:

```bash
flutter test --update-goldens
```

---

## 6. Lighthouse CI (Performance & Accessibility) - MANDATORY

### 6.1 Setup Lighthouse CI

**Install**:

```bash
npm install -D @lhci/cli
```

**Configure** (`.lighthouserc.js`):

```javascript
module.exports = {
  ci: {
    collect: {
      url: ['http://localhost:3000/', 'http://localhost:3000/feed', 'http://localhost:3000/map'],
      numberOfRuns: 3,
    },
    assert: {
      preset: 'lighthouse:recommended',
      assertions: {
        'categories:performance': ['error', { minScore: 0.9 }],
        'categories:accessibility': ['error', { minScore: 0.95 }],
        'categories:best-practices': ['error', { minScore: 0.9 }],
        'categories:seo': ['error', { minScore: 0.9 }],
        
        // Performance budgets
        'first-contentful-paint': ['error', { maxNumericValue: 1800 }],
        'interactive': ['error', { maxNumericValue: 3800 }],
        'largest-contentful-paint': ['error', { maxNumericValue: 2500 }],
        'cumulative-layout-shift': ['error', { maxNumericValue: 0.1 }],
        'total-blocking-time': ['error', { maxNumericValue: 300 }],
      },
    },
    upload: {
      target: 'temporary-public-storage', // or lhci server
    },
  },
};
```

**Add to GitHub Actions**:

```yaml
- name: Run Lighthouse CI
  run: |
    npm run build
    npm run start &
    sleep 5
    npx lhci autorun
  env:
    LHCI_GITHUB_APP_TOKEN: ${{ secrets.LHCI_GITHUB_APP_TOKEN }}
```

**Why This is Critical for LLMs**:
- LLMs may add heavy libraries without noticing bundle size impact
- LLMs may forget alt text, ARIA labels, color contrast
- LLMs may cause layout shifts, slow renders

---

## 7. Contract Testing (API Compatibility) - MANDATORY

### 7.1 Pact Setup

**Install**:

```bash
npm install -D @pact-foundation/pact
```

**Consumer test** (Frontend expects specific API response):

```typescript
import { Pact } from '@pact-foundation/pact';

const provider = new Pact({
  consumer: 'Mobile App',
  provider: 'Backend API',
  port: 3456,
});

describe('GET /catches/:id', () => {
  beforeAll(() => provider.setup());
  afterAll(() => provider.finalize());

  it('returns catch details', async () => {
    await provider.addInteraction({
      state: 'catch 123 exists',
      uponReceiving: 'a request for catch 123',
      withRequest: {
        method: 'GET',
        path: '/catches/123',
        headers: { Accept: 'application/json' },
      },
      willRespondWith: {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
        body: {
          catchId: '123',
          species: somethingLike('Tucunaré'),
          weightKg: somethingLike(5.2),
          photos: eachLike('https://...'),
        },
      },
    });

    const response = await fetch('http://localhost:3456/catches/123');
    expect(response.status).toBe(200);
  });
});
```

**Provider verification** (Backend must honor contract):

```typescript
import { Verifier } from '@pact-foundation/pact';

describe('Pact Verification', () => {
  it('validates the expectations of Mobile App', () => {
    return new Verifier({
      providerBaseUrl: 'http://localhost:3000',
      pactUrls: ['./pacts/mobile-app-backend-api.json'],
    }).verifyProvider();
  });
});
```

**Why This is Critical for LLMs**:
- LLMs may rename API fields without updating frontend
- LLMs may change response structure breaking mobile app
- Contract tests catch this BEFORE deployment

---

## 8. CI/CD Integration

### 6.1 GitHub Actions (Full E2E Suite)

**File**: `.github/workflows/e2e-tests.yml`

```yaml
name: E2E Tests

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 2 * * *' # Run daily at 2 AM

jobs:
  backend-e2e:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgis/postgis:15-3.3
        env:
          POSTGRES_USER: pescaria
          POSTGRES_PASSWORD: pescaria_test
          POSTGRES_DB: pescaria_e2e
        ports:
          - 5432:5432
      
      redis:
        image: redis:7-alpine
        ports:
          - 6379:6379
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: '20'
      
      - name: Install dependencies
        working-directory: backend
        run: npm ci
      
      - name: Seed E2E database
        working-directory: backend
        run: npm run db:seed:e2e
        env:
          DATABASE_URL: postgresql://pescaria:pescaria_test@localhost:5432/pescaria_e2e
      
      - name: Install Playwright browsers
        working-directory: backend
        run: npx playwright install --with-deps
      
      - name: Run E2E tests
        working-directory: backend
        run: npx playwright test
        env:
          API_BASE_URL: http://localhost:3000
          DATABASE_URL: postgresql://pescaria:pescaria_test@localhost:5432/pescaria_e2e
      
      - name: Upload Playwright report
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: playwright-report
          path: backend/playwright-report/
      
      - name: Upload screenshots on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: playwright-screenshots
          path: backend/test-results/

  mobile-e2e-ios:
    runs-on: macos-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
      
      - name: Install dependencies
        working-directory: mobile
        run: flutter pub get
      
      - name: Start iOS Simulator
        run: |
          xcrun simctl boot "iPhone 14" || true
          xcrun simctl list devices
      
      - name: Run integration tests
        working-directory: mobile
        run: flutter test integration_test/critical_user_flow_test.dart -d iPhone
      
      - name: Upload screenshots on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: mobile-ios-screenshots
          path: mobile/screenshots/

  mobile-e2e-android:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
      
      - name: Install dependencies
        working-directory: mobile
        run: flutter pub get
      
      - name: Enable KVM (for Android emulator)
        run: |
          echo 'KERNEL=="kvm", GROUP="kvm", MODE="0666", OPTIONS+="static_node=kvm"' | sudo tee /etc/udev/rules.d/99-kvm4all.rules
          sudo udevadm control --reload-rules
          sudo udevadm trigger --name-match=kvm
      
      - name: AVD Cache
        uses: actions/cache@v3
        id: avd-cache
        with:
          path: |
            ~/.android/avd/*
            ~/.android/adb*
          key: avd-29
      
      - name: Create AVD and run tests
        uses: reactivecircus/android-emulator-runner@v2
        with:
          api-level: 29
          arch: x86_64
          profile: pixel_5
          script: cd mobile && flutter test integration_test/critical_user_flow_test.dart
      
      - name: Upload screenshots on failure
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: mobile-android-screenshots
          path: mobile/screenshots/

  smoke-tests:
    runs-on: ubuntu-latest
    needs: [backend-e2e, mobile-e2e-ios, mobile-e2e-android]
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Run smoke tests (Maestro)
        run: |
          curl -Ls "https://get.maestro.mobile.dev" | bash
          maestro test mobile/.maestro/smoke-tests.yaml
      
      - name: Notify on failure
        if: failure()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'E2E tests failed! Check GitHub Actions for details.'
          webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

---

## 7. Sprint 0 E2E Setup Checklist

Before completing Sprint 0:

- [ ] **Playwright installed** (backend E2E) - MANDATORY
- [ ] **Integration tests setup** (Flutter mobile) - MANDATORY
- [ ] **Maestro installed** (for quick smoke tests) - RECOMENDADO
- [ ] **Visual regression setup** (Flutter Goldens for mobile + Playwright screenshots for backend) - **MANDATORY**
  - [ ] **Bootstrap projects (NOSSO CASO)**: Use FREE alternatives ONLY (Flutter Goldens + Playwright)
  - [ ] **Optional paid tier**: Percy ($99/month) - NOT NECESSARY, free tools are sufficient
- [ ] **Lighthouse CI configured** (performance + a11y) - **MANDATORY**
- [ ] **Contract testing setup** (Pact) - **OBRIGATÓRIO**
- [ ] **CI/CD workflow created** (`.github/workflows/e2e-tests.yml`)
- [ ] **Test database seeded** (100 users, 1000 catches, 50 spots)
- [ ] **Critical flow test written** (signup → upload → feed)
- [ ] **Smoke tests written** (health, homepage, feed, map, search)
- [ ] **E2E tests run successfully** in CI/CD (all green)
- [ ] **Failure notifications configured** (webhook alerts)

---

## 8. Daily Developer Workflow

### Before Pushing Code

```bash
# 1. Run unit tests (fast)
npm test
flutter test

# 2. Run integration tests (medium)
npm run test:e2e
flutter test integration_test/

# 3. Run critical flow E2E (slow, but critical)
npx playwright test critical-user-flow.spec.ts

# 4. If all pass: push code
git push
```

### CI/CD Auto-Runs E2E

- GitHub Actions triggers on push
- Runs full E2E suite (30 minutes)
- If FAILS: PR blocked, fix before merging
- If PASSES: PR can be merged

---

## 9. FAQ

**Q: E2E tests are slow (30 min). Can we skip them?**  
A: NO. Run critical flow only (5 min) locally, full suite in CI/CD.

**Q: E2E test failed in CI but passes locally. Why?**  
A: Timing issue (CI slower), network flakiness, or race condition. Add `await tester.pumpAndSettle()` or increase timeouts.

**Q: Should we test on real devices or simulators?**  
A: MVP: Simulators (free, fast). Post-MVP: BrowserStack real devices ($39/month).

**Q: Visual regression is expensive ($99/month Percy). Can we skip it?**  
A: **NO**. For LLM-developed code, visual regression is MANDATORY. LLMs frequently break UI layouts without noticing. **For bootstrap projects without funding, use FREE alternatives**: Flutter Goldens (mobile) + Playwright screenshot comparison (backend). Percy is optional paid tier ($99/month), but FREE tools are sufficient for our needs.

**Q: Tests pass but app still broken. What's missing?**  
A: **This is the #1 problem with LLM-generated code**. Add these mandatory layers:
1. **Visual regression tests** (catch UI/CSS breakage)
2. **Lighthouse CI** (catch performance/a11y regressions)
3. **Contract tests** (catch API breaking changes)
4. **Realistic data** (test with 1000+ catches, real photos, slow network)
5. **Auth expiry testing** (test mid-flow token expiration)
6. **Error state testing** (test offline mode, API failures)

---

**MANDATORY FOR ALL RELEASES**  
**Last Updated**: February 13, 2026  
**Questions?** Check [TESTING_PROTOCOL.md](TESTING_PROTOCOL.md) or ask QA Lead
