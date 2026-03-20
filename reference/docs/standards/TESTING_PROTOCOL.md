# Testing Protocol - Pescaria App

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ Active - MANDATORY for all code

---

## ⚠️ CRITICAL RULE: All Tests Must Pass Before Advancing Sprint

**NO sprint can be marked complete until ALL tests pass.**

### ⚠️ CRITICAL PROBLEM: "Tests Pass, But App is Broken"

**The Real Danger**:
- ✅ Unit tests: 100% pass
- ✅ Integration tests: 100% pass
- ✅ SonarQube: Green
- ❌ **Real user opens app**: CRASHES, features broken, UI buggy

**Root Cause**: Tests use mocks, not real services. Don't simulate actual user behavior.

**Solution**: **Automated E2E tests that simulate REAL users** (no human testing needed)
- ✅ Real backend (staging environment)
- ✅ Real database (seeded with 1000+ realistic records)
- ✅ Real user interactions (clicks, typing, scrolling, photos)
- ✅ Real async operations (network delays, loading states)
- ✅ Visual validation (screenshots for regression)
- ✅ Critical flows (signup → catch upload → feed view)
- ✅ **Runs automatically in CI/CD** (100% automated testing)

📖 **See [E2E_TESTING_GUIDE.md](E2E_TESTING_GUIDE.md) for complete implementation**

### Testing Checklist (Sprint Definition of Done)

- [ ] Unit tests pass (`npm test` or `flutter test`)
- [ ] Integration tests pass (`npm run test:e2e`)
- [ ] **E2E critical flows pass** (`npx playwright test critical-user-flow.spec.ts`) ⚠️ **MANDATORY**
- [ ] **E2E smoke tests pass** (health, homepage, feed, map, search) ⚠️ **MANDATORY**
- [ ] Code coverage ≥80% (measured by Jest/Flutter coverage tools)
- [ ] No critical SonarQube issues
- [ ] Tested on iOS simulator (if mobile changes)
- [ ] Tested on Android emulator (if mobile changes)
- [ ] Deployed to staging and **E2E tests run against staging** ⚠️ **MANDATORY**

**If ANY test fails**: Fix before proceeding. No exceptions.

**E2E tests prevent**:
- ❌ "Works on my machine" bugs
- ❌ Mocked dependencies hiding real integration issues
- ❌ UI regressions (screenshots catch visual changes)
- ❌ Slow network issues (not tested in unit tests)
- ❌ Auth token expiry mid-flow
- ❌ Race conditions in async operations

---

## 1. Testing Philosophy

### 1.1 Test Pyramid

**Target Distribution**:
- **60% Unit Tests**: Fast, isolated, test single functions/classes
- **30% Integration Tests**: Test interactions between modules (database, APIs)
- **10% E2E Tests**: Test complete user flows (slow, brittle, expensive)

**Why This Distribution?**:
- Unit tests are fast (milliseconds), run on every save
- Integration tests catch real-world issues (database queries, API calls)
- E2E tests ensure critical flows work (signup, catch upload, booking)
- Avoids "ice cream cone" anti-pattern (too many E2E, too few unit)

### 1.2 Test-Driven Development (TDD) - Recommended

**Red → Green → Refactor Cycle**:

1. **Red**: Write failing test first
2. **Green**: Write minimal code to make it pass
3. **Refactor**: Clean up code while keeping tests green

**Example**:

```typescript
// 1. RED: Write test first (it fails)
describe('CatchesService', () => {
  it('should create a catch with photos', async () => {
    const dto: CreateCatchDto = {
      fishSpeciesId: 'species-123',
      weightGrams: 5000,
      photos: ['photo1.jpg'],
    };
    
    const result = await service.create('user-123', dto);
    
    expect(result.catchId).toBeDefined();
    expect(result.weightGrams).toBe(5000);
  });
});

// 2. GREEN: Implement minimal code
async create(userId: string, dto: CreateCatchDto): Promise<Catch> {
  const catch_ = this.catchRepository.create({ ...dto, userId });
  return this.catchRepository.save(catch_);
}

// 3. REFACTOR: Add validation, error handling (tests still pass)
async create(userId: string, dto: CreateCatchDto): Promise<Catch> {
  // Validate species exists
  const species = await this.fishSpeciesRepository.findOne({
    where: { fishSpeciesId: dto.fishSpeciesId },
  });
  if (!species) throw new NotFoundException('Fish species not found');
  
  // Create catch
  const catch_ = this.catchRepository.create({ ...dto, userId });
  return this.catchRepository.save(catch_);
}
```

---

## 2. Backend Testing (NestJS)

### 2.1 Unit Tests

**What to Test**:
- Service methods (business logic)
- Utility functions (pure functions)
- Guards, pipes, interceptors
- DTOs validation

**What NOT to Test**:
- Framework code (NestJS internals)
- Third-party libraries (TypeORM, Axios)
- Trivial getters/setters

**Example: Service Unit Test**

**File**: `backend/src/catches/catches.service.spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { getRepositoryToken } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { NotFoundException } from '@nestjs/common';
import { CatchesService } from './catches.service';
import { Catch } from './entities/catch.entity';
import { FishSpecies } from '../especies/entities/fish-species.entity';
import { CreateCatchDto } from './dto/create-catch.dto';

describe('CatchesService', () => {
  let service: CatchesService;
  let catchRepository: Repository<Catch>;
  let speciesRepository: Repository<FishSpecies>;

  // Mock data
  const mockCatch: Catch = {
    catchId: 'catch-123',
    userId: 'user-456',
    fishSpeciesId: 'species-789',
    weightGrams: 5000,
    lengthCm: 50,
    photos: [{ url: 'photo1.jpg', order: 1 }],
    createdAt: new Date(),
    updatedAt: new Date(),
  };

  const mockSpecies: FishSpecies = {
    fishSpeciesId: 'species-789',
    commonName: 'Tucunaré',
    scientificName: 'Cichla ocellaris',
  };

  beforeEach(async () => {
    // Create testing module with mocked dependencies
    const module: TestingModule = await Test.createTestingModule({
      providers: [
        CatchesService,
        {
          provide: getRepositoryToken(Catch),
          useValue: {
            create: jest.fn(),
            save: jest.fn(),
            findOne: jest.fn(),
            find: jest.fn(),
          },
        },
        {
          provide: getRepositoryToken(FishSpecies),
          useValue: {
            findOne: jest.fn(),
          },
        },
      ],
    }).compile();

    service = module.get<CatchesService>(CatchesService);
    catchRepository = module.get<Repository<Catch>>(getRepositoryToken(Catch));
    speciesRepository = module.get<Repository<FishSpecies>>(getRepositoryToken(FishSpecies));
  });

  afterEach(() => {
    jest.clearAllMocks();
  });

  describe('create', () => {
    it('should create a catch successfully', async () => {
      // Arrange
      const userId = 'user-456';
      const dto: CreateCatchDto = {
        fishSpeciesId: 'species-789',
        weightGrams: 5000,
        lengthCm: 50,
        photos: [{ url: 'photo1.jpg', order: 1 }],
      };

      jest.spyOn(speciesRepository, 'findOne').mockResolvedValue(mockSpecies);
      jest.spyOn(catchRepository, 'create').mockReturnValue(mockCatch);
      jest.spyOn(catchRepository, 'save').mockResolvedValue(mockCatch);

      // Act
      const result = await service.create(userId, dto);

      // Assert
      expect(result).toEqual(mockCatch);
      expect(speciesRepository.findOne).toHaveBeenCalledWith({
        where: { fishSpeciesId: dto.fishSpeciesId },
      });
      expect(catchRepository.create).toHaveBeenCalledWith({ ...dto, userId });
      expect(catchRepository.save).toHaveBeenCalledWith(mockCatch);
    });

    it('should throw NotFoundException when species not found', async () => {
      // Arrange
      const userId = 'user-456';
      const dto: CreateCatchDto = {
        fishSpeciesId: 'invalid-species',
        weightGrams: 5000,
      };

      jest.spyOn(speciesRepository, 'findOne').mockResolvedValue(null);

      // Act & Assert
      await expect(service.create(userId, dto)).rejects.toThrow(NotFoundException);
      await expect(service.create(userId, dto)).rejects.toThrow('Fish species not found');
      expect(catchRepository.save).not.toHaveBeenCalled();
    });

    it('should handle database errors gracefully', async () => {
      // Arrange
      const userId = 'user-456';
      const dto: CreateCatchDto = {
        fishSpeciesId: 'species-789',
        weightGrams: 5000,
      };

      jest.spyOn(speciesRepository, 'findOne').mockResolvedValue(mockSpecies);
      jest.spyOn(catchRepository, 'save').mockRejectedValue(new Error('Database connection lost'));

      // Act & Assert
      await expect(service.create(userId, dto)).rejects.toThrow('Database connection lost');
    });
  });

  describe('findOne', () => {
    it('should return a catch by ID', async () => {
      // Arrange
      const catchId = 'catch-123';
      jest.spyOn(catchRepository, 'findOne').mockResolvedValue(mockCatch);

      // Act
      const result = await service.findOne(catchId);

      // Assert
      expect(result).toEqual(mockCatch);
      expect(catchRepository.findOne).toHaveBeenCalledWith({
        where: { catchId },
        relations: ['fishSpecies', 'user'],
      });
    });

    it('should throw NotFoundException when catch not found', async () => {
      // Arrange
      const catchId = 'non-existent';
      jest.spyOn(catchRepository, 'findOne').mockResolvedValue(null);

      // Act & Assert
      await expect(service.findOne(catchId)).rejects.toThrow(NotFoundException);
    });
  });
});
```

**Running Unit Tests**:

```bash
# Run all tests
npm test

# Run specific test file
npm test catches.service.spec.ts

# Run tests in watch mode (re-run on file changes)
npm test -- --watch

# Run tests with coverage
npm test -- --coverage

# Run tests matching pattern
npm test -- --testNamePattern="should create a catch"
```

### 2.2 Integration Tests (E2E)

**What to Test**:
- Full request/response cycle
- Database interactions (real queries)
- Authentication/authorization
- External API calls (mocked with tools like nock)

**Example: E2E Test**

**File**: `backend/test/catches.e2e-spec.ts`

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { INestApplication, ValidationPipe } from '@nestjs/common';
import * as request from 'supertest';
import { AppModule } from '../src/app.module';
import { getRepositoryToken } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { User } from '../src/users/entities/user.entity';
import { FishSpecies } from '../src/especies/entities/fish-species.entity';

describe('CatchesController (e2e)', () => {
  let app: INestApplication;
  let userRepository: Repository<User>;
  let speciesRepository: Repository<FishSpecies>;
  let authToken: string;
  let testUser: User;
  let testSpecies: FishSpecies;

  beforeAll(async () => {
    // Create testing module
    const moduleFixture: TestingModule = await Test.createTestingModule({
      imports: [AppModule],
    }).compile();

    app = moduleFixture.createNestApplication();
    
    // Apply global pipes (same as production)
    app.useGlobalPipes(new ValidationPipe({ whitelist: true, transform: true }));
    
    await app.init();

    // Get repositories
    userRepository = moduleFixture.get<Repository<User>>(getRepositoryToken(User));
    speciesRepository = moduleFixture.get<Repository<FishSpecies>>(getRepositoryToken(FishSpecies));

    // Seed test data
    testUser = await userRepository.save({
      email: 'test@pescaria.app',
      name: 'Test User',
      passwordHash: 'hashed-password',
    });

    testSpecies = await speciesRepository.save({
      commonName: 'Tucunaré',
      scientificName: 'Cichla ocellaris',
    });

    // Get auth token
    const loginResponse = await request(app.getHttpServer())
      .post('/api/v1/auth/login')
      .send({ email: 'test@pescaria.app', password: 'password' })
      .expect(200);

    authToken = loginResponse.body.accessToken;
  });

  afterAll(async () => {
    // Cleanup test data
    await userRepository.delete({ userId: testUser.userId });
    await speciesRepository.delete({ fishSpeciesId: testSpecies.fishSpeciesId });
    
    await app.close();
  });

  describe('POST /api/v1/catches', () => {
    it('should create a catch with valid data', async () => {
      // Arrange
      const createCatchDto = {
        fishSpeciesId: testSpecies.fishSpeciesId,
        weightGrams: 5000,
        lengthCm: 50,
        caption: 'Meu primeiro tucunaré!',
        photos: [{ url: 'https://s3.amazonaws.com/photo1.jpg', order: 1 }],
      };

      // Act
      const response = await request(app.getHttpServer())
        .post('/api/v1/catches')
        .set('Authorization', `Bearer ${authToken}`)
        .send(createCatchDto)
        .expect(201);

      // Assert
      expect(response.body).toMatchObject({
        catchId: expect.any(String),
        userId: testUser.userId,
        fishSpeciesId: testSpecies.fishSpeciesId,
        weightGrams: 5000,
        lengthCm: 50,
        caption: 'Meu primeiro tucunaré!',
      });
      expect(response.body.createdAt).toBeDefined();
    });

    it('should return 401 when not authenticated', async () => {
      // Arrange
      const createCatchDto = {
        fishSpeciesId: testSpecies.fishSpeciesId,
        weightGrams: 5000,
      };

      // Act & Assert
      await request(app.getHttpServer())
        .post('/api/v1/catches')
        .send(createCatchDto)
        .expect(401);
    });

    it('should return 400 with invalid weight (negative)', async () => {
      // Arrange
      const createCatchDto = {
        fishSpeciesId: testSpecies.fishSpeciesId,
        weightGrams: -100, // Invalid
      };

      // Act
      const response = await request(app.getHttpServer())
        .post('/api/v1/catches')
        .set('Authorization', `Bearer ${authToken}`)
        .send(createCatchDto)
        .expect(400);

      // Assert
      expect(response.body.message).toContain('weightGrams must be a positive number');
    });

    it('should return 404 when fish species not found', async () => {
      // Arrange
      const createCatchDto = {
        fishSpeciesId: 'non-existent-species',
        weightGrams: 5000,
      };

      // Act & Assert
      await request(app.getHttpServer())
        .post('/api/v1/catches')
        .set('Authorization', `Bearer ${authToken}`)
        .send(createCatchDto)
        .expect(404);
    });
  });

  describe('GET /api/v1/catches/:catchId', () => {
    let testCatch: any;

    beforeEach(async () => {
      // Create test catch
      const response = await request(app.getHttpServer())
        .post('/api/v1/catches')
        .set('Authorization', `Bearer ${authToken}`)
        .send({
          fishSpeciesId: testSpecies.fishSpeciesId,
          weightGrams: 3000,
        });
      
      testCatch = response.body;
    });

    it('should return catch by ID', async () => {
      // Act
      const response = await request(app.getHttpServer())
        .get(`/api/v1/catches/${testCatch.catchId}`)
        .expect(200);

      // Assert
      expect(response.body).toMatchObject({
        catchId: testCatch.catchId,
        weightGrams: 3000,
      });
    });

    it('should return 404 for non-existent catch', async () => {
      // Act & Assert
      await request(app.getHttpServer())
        .get('/api/v1/catches/non-existent-id')
        .expect(404);
    });
  });
});
```

**Running E2E Tests**:

```bash
# Run all E2E tests
npm run test:e2e

# Run specific E2E test file
npm run test:e2e -- catches.e2e-spec.ts

# Run with coverage
npm run test:e2e -- --coverage

# Run in watch mode
npm run test:e2e -- --watch
```

### 2.3 Code Coverage

**Target**: ≥80% coverage

```bash
# Generate coverage report
npm test -- --coverage

# Coverage summary output:
# ----------------------|---------|----------|---------|---------|-------------------
# File                  | % Stmts | % Branch | % Funcs | % Lines | Uncovered Line #s
# ----------------------|---------|----------|---------|---------|-------------------
# All files             |   85.23 |    78.45 |   88.12 |   85.67 |
#  catches              |   92.15 |    85.32 |   95.00 |   93.21 |
#   catches.service.ts  |   90.12 |    82.45 |   93.75 |   91.34 | 45,67,89
# ----------------------|---------|----------|---------|---------|-------------------

# Open HTML coverage report in browser
open coverage/lcov-report/index.html
```

**Coverage Thresholds** (package.json):

```json
{
  "jest": {
    "coverageThreshold": {
      "global": {
        "branches": 80,
        "functions": 80,
        "lines": 80,
        "statements": 80
      }
    }
  }
}
```

---

## 3. Frontend Testing (Flutter)

### 3.1 Unit Tests

**What to Test**:
- Bloc/Cubit logic (state management)
- Repository implementations
- Utility functions
- Models (serialization/deserialization)

**Example: Bloc Unit Test**

**File**: `mobile/test/features/catches/presentation/bloc/catch_bloc_test.dart`

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:dartz/dartz.dart';
import 'package:pescaria_app/features/catches/domain/entities/catch.dart';
import 'package:pescaria_app/features/catches/domain/usecases/fetch_user_catches.dart';
import 'package:pescaria_app/features/catches/presentation/bloc/catch_bloc.dart';
import 'package:pescaria_app/core/errors/failures.dart';

// Mock dependencies
class MockFetchUserCatches extends Mock implements FetchUserCatches {}

void main() {
  late CatchBloc bloc;
  late MockFetchUserCatches mockFetchUserCatches;

  setUp(() {
    mockFetchUserCatches = MockFetchUserCatches();
    bloc = CatchBloc(fetchUserCatchesUseCase: mockFetchUserCatches);
  });

  tearDown(() {
    bloc.close();
  });

  // Mock data
  const tUserId = 'user-123';
  final tCatches = [
    const Catch(
      catchId: 'catch-1',
      userId: tUserId,
      fishSpeciesId: 'species-1',
      weightGrams: 5000,
      createdAt: '2026-02-01T10:00:00Z',
      photoUrls: ['photo1.jpg'],
    ),
    const Catch(
      catchId: 'catch-2',
      userId: tUserId,
      fishSpeciesId: 'species-2',
      weightGrams: 3000,
      createdAt: '2026-02-01T11:00:00Z',
      photoUrls: ['photo2.jpg'],
    ),
  ];

  group('FetchUserCatches', () {
    test('initial state should be CatchInitial', () {
      // Assert
      expect(bloc.state, equals(CatchInitial()));
    });

    test('should emit [CatchLoading, CatchLoaded] when data is fetched successfully', () async {
      // Arrange
      when(() => mockFetchUserCatches(tUserId))
          .thenAnswer((_) async => Right(tCatches));

      // Assert later (order matters)
      final expected = [
        CatchLoading(),
        CatchLoaded(tCatches),
      ];
      expectLater(bloc.stream, emitsInOrder(expected));

      // Act
      bloc.add(FetchUserCatches(tUserId));
    });

    test('should emit [CatchLoading, CatchError] when fetching fails', () async {
      // Arrange
      when(() => mockFetchUserCatches(tUserId))
          .thenAnswer((_) async => Left(ServerFailure('Server error')));

      // Assert later
      final expected = [
        CatchLoading(),
        const CatchError('Server error'),
      ];
      expectLater(bloc.stream, emitsInOrder(expected));

      // Act
      bloc.add(FetchUserCatches(tUserId));
    });

    test('should emit [CatchLoading, CatchError] when network fails', () async {
      // Arrange
      when(() => mockFetchUserCatches(tUserId))
          .thenAnswer((_) async => Left(NetworkFailure('No internet connection')));

      // Assert later
      final expected = [
        CatchLoading(),
        const CatchError('No internet connection'),
      ];
      expectLater(bloc.stream, emitsInOrder(expected));

      // Act
      bloc.add(FetchUserCatches(tUserId));
    });
  });
}
```

**Running Unit Tests**:

```bash
# Run all tests
flutter test

# Run specific test file
flutter test test/features/catches/presentation/bloc/catch_bloc_test.dart

# Run tests with coverage
flutter test --coverage

# View coverage report (requires lcov)
genhtml coverage/lcov.info -o coverage/html
open coverage/html/index.html
```

### 3.2 Widget Tests

**What to Test**:
- UI rendering
- User interactions (taps, swipes)
- Widget state changes
- Navigation

**Example: Widget Test**

**File**: `mobile/test/features/catches/presentation/widgets/catch_card_test.dart`

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:pescaria_app/features/catches/domain/entities/catch.dart';
import 'package:pescaria_app/features/catches/presentation/widgets/catch_card_widget.dart';

void main() {
  const tCatch = Catch(
    catchId: 'catch-123',
    userId: 'user-456',
    fishSpeciesId: 'species-789',
    weightGrams: 5000,
    lengthCm: 50,
    caption: 'Meu primeiro tucunaré!',
    createdAt: '2026-02-01T10:00:00Z',
    photoUrls: ['https://example.com/photo1.jpg'],
  );

  testWidgets('CatchCard displays catch information correctly', (WidgetTester tester) async {
    // Arrange
    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: CatchCardWidget(catch_: tCatch),
        ),
      ),
    );

    // Assert - Check weight is displayed
    expect(find.text('5.0 kg'), findsOneWidget);
    
    // Assert - Check length is displayed
    expect(find.text('50.0 cm'), findsOneWidget);
    
    // Assert - Check caption is displayed
    expect(find.text('Meu primeiro tucunaré!'), findsOneWidget);
    
    // Assert - Check photo is displayed
    expect(find.byType(Image), findsOneWidget);
  });

  testWidgets('CatchCard like button updates on tap', (WidgetTester tester) async {
    // Arrange
    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: CatchCardWidget(catch_: tCatch),
        ),
      ),
    );

    // Find like button (outlined heart icon initially)
    final likeButton = find.byIcon(Icons.favorite_border);
    expect(likeButton, findsOneWidget);

    // Act - Tap like button
    await tester.tap(likeButton);
    await tester.pump(); // Rebuild widget

    // Assert - Like button now shows filled heart
    expect(find.byIcon(Icons.favorite), findsOneWidget);
    expect(find.byIcon(Icons.favorite_border), findsNothing);
  });

  testWidgets('CatchCard navigates to detail screen on tap', (WidgetTester tester) async {
    // Arrange
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: CatchCardWidget(catch_: tCatch),
        ),
        routes: {
          '/catch-detail': (context) => const Scaffold(body: Text('Detail Screen')),
        },
      ),
    );

    // Act - Tap on card
    await tester.tap(find.byType(CatchCardWidget));
    await tester.pumpAndSettle(); // Wait for navigation animation

    // Assert - Detail screen is displayed
    expect(find.text('Detail Screen'), findsOneWidget);
  });
}
```

### 3.3 Integration Tests

**What to Test**:
- Complete user flows (signup → login → create catch → view feed)
- Real device interactions (camera, GPS, network)

**Example: Integration Test**

**File**: `mobile/integration_test/create_catch_flow_test.dart`

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:pescaria_app/main.dart' as app;

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  group('Create Catch Flow', () {
    testWidgets('User can create a catch from end to end', (WidgetTester tester) async {
      // 1. Launch app
      app.main();
      await tester.pumpAndSettle();

      // 2. Login (assuming already on login screen)
      await tester.enterText(find.byKey(const Key('email_field')), 'test@pescaria.app');
      await tester.enterText(find.byKey(const Key('password_field')), 'password123');
      await tester.tap(find.byKey(const Key('login_button')));
      await tester.pumpAndSettle(const Duration(seconds: 2)); // Wait for API call

      // 3. Verify home screen loaded
      expect(find.byKey(const Key('home_screen')), findsOneWidget);

      // 4. Tap create catch button
      await tester.tap(find.byKey(const Key('create_catch_fab')));
      await tester.pumpAndSettle();

      // 5. Fill catch form
      await tester.tap(find.byKey(const Key('species_dropdown')));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Tucunaré').last);
      await tester.pumpAndSettle();

      await tester.enterText(find.byKey(const Key('weight_field')), '5000');
      await tester.enterText(find.byKey(const Key('length_field')), '50');
      await tester.enterText(find.byKey(const Key('caption_field')), 'Meu primeiro tucunaré!');

      // 6. Mock photo selection (integration with image_picker)
      // Note: In real test, this would trigger camera/gallery
      await tester.tap(find.byKey(const Key('add_photo_button')));
      await tester.pumpAndSettle();
      // ... select photo from gallery

      // 7. Submit catch
      await tester.tap(find.byKey(const Key('submit_catch_button')));
      await tester.pumpAndSettle(const Duration(seconds: 3)); // Wait for upload

      // 8. Verify catch appears in feed
      expect(find.text('Meu primeiro tucunaré!'), findsOneWidget);
      expect(find.text('5.0 kg'), findsOneWidget);

      // 9. Verify success message
      expect(find.text('Captura criada com sucesso!'), findsOneWidget);
    });
  });
}
```

**Running Integration Tests**:

```bash
# Run on connected device/emulator
flutter test integration_test/create_catch_flow_test.dart

# Run on specific device
flutter test integration_test/create_catch_flow_test.dart -d iPhone

# Run all integration tests
flutter test integration_test/
```

---

## 4. Automated Integration Testing

### 4.1 Automated Test Plan Template

**Feature**: Catch Upload  
**Sprint**: Sprint 2  
**Date**: 2026-02-01  
**Executed By**: Automated CI/CD Pipeline (GitHub Actions)

| Test Case | Steps | Expected Result | Actual Result | Status | Notes |
|-----------|-------|-----------------|---------------|--------|-------|
| TC-001: Create catch with photo | 1. Tap FAB<br>2. Select species<br>3. Enter weight<br>4. Add photo<br>5. Submit | Catch created, appears in feed | As expected | ✅ Pass | - |
| TC-002: Create catch without photo | 1. Tap FAB<br>2. Select species<br>3. Enter weight<br>4. Submit | Error: "At least 1 photo required" | As expected | ✅ Pass | - |
| TC-003: Create catch with invalid weight | 1. Tap FAB<br>2. Select species<br>3. Enter "-100"<br>4. Submit | Error: "Weight must be positive" | As expected | ✅ Pass | - |
| TC-004: Create catch offline | 1. Disable WiFi/cellular<br>2. Attempt to create catch | Error: "No internet connection" | App crashed | ❌ Fail | Bug #142: Handle offline gracefully |

### 4.2 Device Testing Matrix

**Mandatory Devices** (minimum):

| Device | OS Version | Screen Size | Testing Focus |
|--------|-----------|-------------|---------------|
| **iPhone SE (2020)** | iOS 14 | 4.7" (375x667) | Smallest screen, older iOS |
| **iPhone 14 Pro** | iOS 17 | 6.1" (393x852) | Latest iOS, Dynamic Island |
| **Samsung Galaxy A54** | Android 13 | 6.4" (1080x2340) | Mid-range Android |
| **Xiaomi Redmi Note 11** | Android 12 | 6.43" (1080x2400) | Popular in Brazil |

**Extended Testing** (before production release):

- iPad (10.2") - Tablet layout
- Samsung Galaxy S23 Ultra - Flagship Android
- Moto G72 - Budget Android (popular in Brazil)

### 4.3 Exploratory Testing Checklist

**Session**: 30 minutes unscripted testing

- [ ] Try to break the app (rapid taps, unexpected inputs)
- [ ] Test with poor network (throttle to 2G)
- [ ] Test with phone in low battery mode
- [ ] Test with phone in airplane mode
- [ ] Rotate device during critical operations
- [ ] Navigate using device back button (Android)
- [ ] Test with accessibility features enabled (VoiceOver, TalkBack)
- [ ] Test with different language settings (Portuguese, English)
- [ ] Test with different date/time formats
- [ ] Take photos with flash, low light, unusual angles
- [ ] Enter max length text (500 chars in caption)
- [ ] Upload max size photo (10MB)

---

## 5. Performance Testing

### 5.1 Backend Load Testing

**Tool**: Artillery (https://www.artillery.io/)

**Test Scenario**: Feed endpoint under load

**File**: `backend/test/load/feed-load-test.yml`

```yaml
config:
  target: 'http://localhost:3000'
  phases:
    - duration: 60  # 1 minute ramp-up
      arrivalRate: 10  # 10 users/second
      name: "Warm up"
    - duration: 300  # 5 minutes sustained load
      arrivalRate: 100  # 100 users/second
      name: "Sustained load"
    - duration: 60  # 1 minute spike
      arrivalRate: 500  # 500 users/second
      name: "Spike"
  defaults:
    headers:
      Authorization: 'Bearer ${AUTH_TOKEN}'

scenarios:
  - name: "Fetch user feed"
    flow:
      - get:
          url: "/api/v1/feed"
          qs:
            page: 1
            pageSize: 50
      - think: 3  # Wait 3 seconds (simulate reading)
      - get:
          url: "/api/v1/feed"
          qs:
            page: 2
            pageSize: 50
```

**Running Load Tests**:

```bash
# Install Artillery
npm install -g artillery@latest

# Run load test
artillery run backend/test/load/feed-load-test.yml

# Output:
# Summary report @ 10:15:23(+0000)
#   Scenarios launched:  36000
#   Scenarios completed: 36000
#   Requests completed:  72000
#   Mean response/sec: 200
#   Response time (msec):
#     min: 45
#     max: 1850
#     median: 180
#     p95: 450
#     p99: 780
#   Scenario counts:
#     Fetch user feed: 36000 (100%)
#   Codes:
#     200: 72000
```

**Performance Targets**:
- **p50 (median)**: <200ms
- **p95**: <500ms
- **p99**: <1000ms
- **Error rate**: <1%

### 5.2 Frontend Performance

**Metrics to Track**:

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Cold Start** | <3s | Time from app launch to first frame |
| **Feed Load** | <2s | Time to display first 10 feed items |
| **Image Load** | <1s | Time to display catch photo (3G network) |
| **Navigation** | <300ms | Time to transition between screens |
| **Frame Rate** | 60 FPS | Smooth scrolling (no jank) |
| **Memory Usage** | <150MB | Peak memory during normal use |

**Measuring Performance** (Flutter DevTools):

```bash
# 1. Run app in profile mode
flutter run --profile

# 2. Open DevTools
flutter pub global activate devtools
flutter pub global run devtools

# 3. Analyze performance
# - Timeline: Check for janky frames (>16ms)
# - Memory: Check for memory leaks
# - Network: Check API response times
```

---

## 6. Security Testing

### 6.1 Authentication Tests

**Test Cases**:
- [ ] Cannot access protected endpoints without JWT token
- [ ] Expired JWT token returns 401
- [ ] Tampered JWT token returns 401
- [ ] Rate limiting blocks brute force (>100 requests/minute)
- [ ] Password reset token expires after 1 hour
- [ ] Account lockout after 5 failed login attempts

**Example Test**:

```typescript
describe('Authentication Security', () => {
  it('should reject expired JWT token', async () => {
    // Arrange - Generate expired token
    const expiredToken = jwt.sign(
      { userId: 'user-123' },
      process.env.JWT_SECRET,
      { expiresIn: '-1h' } // Expired 1 hour ago
    );

    // Act
    const response = await request(app.getHttpServer())
      .get('/api/v1/catches')
      .set('Authorization', `Bearer ${expiredToken}`)
      .expect(401);

    // Assert
    expect(response.body.message).toContain('Token expired');
  });

  it('should reject tampered JWT token', async () => {
    // Arrange - Valid token with modified payload
    const validToken = jwt.sign({ userId: 'user-123' }, process.env.JWT_SECRET);
    const tamperedToken = validToken.slice(0, -5) + 'XXXXX'; // Tamper with signature

    // Act & Assert
    await request(app.getHttpServer())
      .get('/api/v1/catches')
      .set('Authorization', `Bearer ${tamperedToken}`)
      .expect(401);
  });
});
```

### 6.2 SQL Injection Tests

**Test Cases**:
- [ ] SQL injection in search query blocked
- [ ] SQL injection in catch caption blocked
- [ ] SQL injection in user profile fields blocked

**Example Test**:

```typescript
it('should prevent SQL injection in search query', async () => {
  // Arrange - SQL injection attempt
  const maliciousQuery = "'; DROP TABLE users; --";

  // Act
  const response = await request(app.getHttpServer())
    .get('/api/v1/search')
    .query({ q: maliciousQuery })
    .expect(200);

  // Assert - Query should be sanitized, no data returned
  expect(response.body.results).toEqual([]);

  // Verify users table still exists
  const users = await userRepository.find();
  expect(users.length).toBeGreaterThan(0);
});
```

### 6.3 XSS (Cross-Site Scripting) Tests

**Test Cases**:
- [ ] Script tags in catch caption are sanitized
- [ ] HTML entities in user bio are escaped
- [ ] Malicious links in comments are blocked
- [ ] Image URLs with javascript: protocol are rejected

**Example Test**:

```typescript
it('should sanitize XSS attempt in catch caption', async () => {
  // Arrange - XSS payload
  const xssPayload = '<script>alert("XSS")</script><img src=x onerror="alert(1)">';
  const dto: CreateCatchDto = {
    fishSpeciesId: 'species-123',
    weightGrams: 5000,
    caption: xssPayload,
  };

  // Act
  const response = await request(app.getHttpServer())
    .post('/api/v1/catches')
    .set('Authorization', `Bearer ${validToken}`)
    .send(dto)
    .expect(201);

  // Assert - Caption should be sanitized
  expect(response.body.caption).not.toContain('<script>');
  expect(response.body.caption).not.toContain('onerror');
  // Should be escaped to plain text
  expect(response.body.caption).toBe('&lt;script&gt;alert("XSS")&lt;/script&gt;&lt;img src=x onerror="alert(1)"&gt;');
});
```

### 6.4 CSRF (Cross-Site Request Forgery) Tests

**Test Cases**:
- [ ] POST/PUT/DELETE requests require CSRF token
- [ ] CSRF token validated on sensitive operations
- [ ] CSRF token expires after 1 hour
- [ ] Same-site cookie policy enforced

**Example Test**:

```typescript
it('should reject POST request without CSRF token', async () => {
  // Arrange
  const dto: CreateCatchDto = {
    fishSpeciesId: 'species-123',
    weightGrams: 5000,
  };

  // Act & Assert - Request without CSRF token should fail
  await request(app.getHttpServer())
    .post('/api/v1/catches')
    .set('Authorization', `Bearer ${validToken}`)
    // Missing: .set('X-CSRF-Token', csrfToken)
    .send(dto)
    .expect(403);
});
```

### 6.5 Authorization Tests

**Test Cases**:
- [ ] User cannot access other users' private data
- [ ] User cannot edit other users' catches
- [ ] User cannot delete other users' comments
- [ ] Admin role required for fraud validation approval
- [ ] Pesqueiro owner can only edit their own listing

**Example Test**:

```typescript
it('should prevent user from editing another user\'s catch', async () => {
  // Arrange
  const userA = await createUser({ username: 'userA' });
  const userB = await createUser({ username: 'userB' });
  const catchByUserA = await createCatch({ userId: userA.userId });
  const tokenUserB = generateToken(userB.userId);

  // Act & Assert - UserB tries to edit UserA's catch
  await request(app.getHttpServer())
    .patch(`/api/v1/catches/${catchByUserA.catchId}`)
    .set('Authorization', `Bearer ${tokenUserB}`)
    .send({ caption: 'Hacked!' })
    .expect(403); // Forbidden
});
```

### 6.6 Rate Limiting Tests

**Test Cases**:
- [ ] Login endpoint limited to 10 requests/minute per IP
- [ ] Catch upload limited to 50 uploads/hour per user
- [ ] Search endpoint limited to 100 requests/minute per user
- [ ] Rate limit headers present (X-RateLimit-Limit, X-RateLimit-Remaining)

**Example Test**:

```typescript
it('should enforce rate limit on login endpoint', async () => {
  const loginDto = { email: 'test@example.com', password: 'password123' };

  // Act - Make 11 requests (limit is 10)
  for (let i = 0; i < 11; i++) {
    const response = await request(app.getHttpServer())
      .post('/api/v1/auth/login')
      .send(loginDto);

    if (i < 10) {
      expect(response.status).toBe(200);
      expect(response.headers['x-ratelimit-remaining']).toBe(String(9 - i));
    } else {
      // 11th request should be rate limited
      expect(response.status).toBe(429); // Too Many Requests
      expect(response.body.message).toContain('Too many requests');
    }
  }
});
```

### 6.7 Data Validation Tests

**Test Cases**:
- [ ] Email format validated
- [ ] Phone number format validated (BR format: +55 11 99999-9999)
- [ ] CNPJ format validated (BR company ID: 14 digits)
- [ ] Weight/length must be positive numbers
- [ ] Catch date cannot be in the future
- [ ] Max file size enforced (10MB for photos, 100MB for videos)

**Example Test**:

```typescript
it('should reject invalid email format', async () => {
  // Arrange - Invalid email
  const dto: CreateUserDto = {
    email: 'invalid-email',
    password: 'SecurePass123!',
    username: 'testuser',
  };

  // Act & Assert
  const response = await request(app.getHttpServer())
    .post('/api/v1/auth/signup')
    .send(dto)
    .expect(400);

  expect(response.body.message).toContain('email must be a valid email');
});

it('should reject catch with future date', async () => {
  // Arrange - Catch date in future
  const futureDate = new Date();
  futureDate.setDate(futureDate.getDate() + 1);

  const dto: CreateCatchDto = {
    fishSpeciesId: 'species-123',
    weightGrams: 5000,
    caughtAt: futureDate.toISOString(),
  };

  // Act & Assert
  await request(app.getHttpServer())
    .post('/api/v1/catches')
    .set('Authorization', `Bearer ${validToken}`)
    .send(dto)
    .expect(400);
});
```

### 6.8 Penetration Testing (Manual, Pre-Production)

**Recommended Tools**:
- **OWASP ZAP** (https://www.zaproxy.org/): Automated security scanner
- **Burp Suite** (https://portswigger.net/burp): Manual penetration testing
- **Nuclei** (https://github.com/projectdiscovery/nuclei): Vulnerability scanner

**Test Checklist** (run before production launch):
- [ ] OWASP Top 10 vulnerabilities tested
- [ ] SSL/TLS configuration validated (A+ rating on SSL Labs)
- [ ] Security headers present (CSP, HSTS, X-Frame-Options)
- [ ] Secrets not exposed in error messages
- [ ] No sensitive data in logs (passwords, tokens)
- [ ] File upload restrictions enforced (only images/videos, max size)
- [ ] CORS policy correctly configured (only trusted origins)

**Running OWASP ZAP**:

```bash
# 1. Start app on staging
npm run start:staging

# 2. Run ZAP baseline scan
docker run -t owasp/zap2docker-stable zap-baseline.py \
  -t https://staging.pescaria.app \
  -r zap-report.html

# 3. Review report for vulnerabilities
open zap-report.html
```

---

## 7. Load and Stress Testing

### 7.1 Backend Load Testing (Artillery)

**Already documented above in Section 5.1**

### 7.2 Database Load Testing

**Test Scenario**: Concurrent feed queries

**File**: `backend/test/load/database-load-test.ts`

```typescript
import { performance } from 'perf_hooks';
import { DataSource } from 'typeorm';

const dataSource = new DataSource({
  type: 'postgres',
  host: 'localhost',
  port: 5432,
  username: 'pescaria',
  password: 'pescaria_test',
  database: 'pescaria_load_test',
});

async function loadTestFeedQuery() {
  await dataSource.initialize();

  const numQueries = 1000;
  const startTime = performance.now();

  // Simulate 1000 concurrent feed queries
  const promises = [];
  for (let i = 0; i < numQueries; i++) {
    promises.push(
      dataSource.query(`
        SELECT c.*, u.username, u.profile_photo_url, fs.common_name
        FROM catches c
        LEFT JOIN users u ON c.user_id = u.id
        LEFT JOIN fish_species fs ON c.fish_species_id = fs.id
        WHERE c.visibility = 'public'
        ORDER BY c.created_at DESC
        LIMIT 50
      `)
    );
  }

  await Promise.all(promises);

  const endTime = performance.now();
  const totalTime = endTime - startTime;
  const avgTime = totalTime / numQueries;

  console.log(`Total time: ${totalTime.toFixed(2)}ms`);
  console.log(`Average query time: ${avgTime.toFixed(2)}ms`);
  console.log(`Queries per second: ${(numQueries / (totalTime / 1000)).toFixed(0)}`);

  await dataSource.destroy();
}

loadTestFeedQuery();
```

**Performance Targets**:
- **Average query time**: <100ms
- **Queries per second**: >500
- **Database CPU**: <70%
- **Database memory**: <80%

### 7.3 Stress Testing (Breaking Point)

**Goal**: Find the breaking point (max load before errors)

**Test Scenario**: Gradually increase load until errors occur

```yaml
config:
  target: 'https://staging.pescaria.app'
  phases:
    - duration: 60
      arrivalRate: 10
    - duration: 60
      arrivalRate: 50
    - duration: 60
      arrivalRate: 100
    - duration: 60
      arrivalRate: 200
    - duration: 60
      arrivalRate: 500  # Breaking point?
    - duration: 60
      arrivalRate: 1000  # Definitely break

scenarios:
  - name: "Fetch feed"
    flow:
      - get:
          url: "/api/v1/feed"
```

**Expected Results**:
- System handles 200 req/sec with <500ms p99 latency
- System degrades gracefully at 500 req/sec (slower, but no errors)
- System returns 503 (Service Unavailable) at 1000 req/sec (overload protection)

---

## 8. Accessibility Testing

### 8.1 Mobile Accessibility (Flutter)

**Test Cases**:
- [ ] All buttons have semantic labels
- [ ] Images have alt text descriptions
- [ ] Form fields have labels and hints
- [ ] Color contrast ratio ≥4.5:1 (WCAG AA)
- [ ] Touch targets ≥48x48dp (minimum)
- [ ] VoiceOver/TalkBack navigation works

**Example Test**:

```dart
testWidgets('Catch card should be accessible', (WidgetTester tester) async {
  // Arrange
  final catch_ = Catch(
    catchId: 'catch-123',
    fishSpeciesName: 'Tucunaré',
    weightGrams: 5000,
    photoUrl: 'https://example.com/photo.jpg',
  );

  // Act
  await tester.pumpWidget(
    MaterialApp(
      home: Scaffold(
        body: CatchCard(catch: catch_),
      ),
    ),
  );

  // Assert - Check semantic labels
  expect(
    find.bySemanticsLabel('Captura de Tucunaré, 5.0 kg'),
    findsOneWidget,
  );

  // Assert - Image has Semantics
  final image = tester.widget<Image>(find.byType(Image));
  expect(image.semanticLabel, 'Foto de captura de Tucunaré');
});
```

**Running Accessibility Audit**:

```bash
# Flutter accessibility scanner
flutter test --coverage integration_test/accessibility_test.dart
```

### 8.2 Web Accessibility (Backend API Docs)

**Swagger/OpenAPI docs should be accessible**:
- [ ] Keyboard navigation works
- [ ] Screen reader compatible
- [ ] Color contrast compliant
- [ ] Alt text for all images

**Tool**: Lighthouse Accessibility Audit

```bash
# Install Lighthouse CLI
npm install -g lighthouse

# Run accessibility audit on API docs
lighthouse https://api.pescaria.app/docs --only-categories=accessibility --output=html --output-path=./lighthouse-report.html

# Target score: 90+
```

---

## 9. Contract Testing (API Contracts)

### 9.1 Pact Contract Tests (Consumer-Driven)

**Goal**: Ensure mobile app (consumer) and backend (provider) API contracts match

**Tool**: Pact (https://pact.io/)

**Example: Mobile defines expected API contract**

```dart
// mobile/test/contracts/catches_api_pact_test.dart
import 'package:pact/pact.dart';

void main() {
  final pact = Pact(
    consumer: Consumer('mobile-app'),
    provider: Provider('backend-api'),
  );

  test('GET /api/v1/catches/:id returns catch details', () async {
    // Arrange - Define expected contract
    await pact
        .given('a catch exists with ID catch-123')
        .uponReceiving('a request for catch details')
        .withRequest(
          method: 'GET',
          path: '/api/v1/catches/catch-123',
          headers: {'Authorization': 'Bearer validToken'},
        )
        .willRespondWith(
          status: 200,
          headers: {'Content-Type': 'application/json'},
          body: {
            'catchId': 'catch-123',
            'userId': 'user-456',
            'fishSpeciesId': 'species-789',
            'fishSpeciesName': 'Tucunaré',
            'weightGrams': 5000,
            'lengthCm': 50.5,
            'photos': [
              {'url': 'https://example.com/photo.jpg', 'order': 1}
            ],
            'createdAt': '2026-02-01T10:00:00Z',
          },
        );

    // Act - Mobile app makes request
    final api = CatchesApi(baseUrl: pact.mockService.baseUrl);
    final catch_ = await api.getCatch('catch-123');

    // Assert - Response matches contract
    expect(catch_.catchId, 'catch-123');
    expect(catch_.weightGrams, 5000);

    // Verify contract satisfied
    await pact.verify();
  });

  tearDownAll(() async {
    // Generate pact file for backend verification
    await pact.writePactFile();
  });
}
```

**Backend verifies contract** (pact file generated by mobile):

```typescript
// backend/test/contracts/pact-verification.spec.ts
import { Verifier } from '@pact-foundation/pact';

describe('Pact Verification', () => {
  it('should validate backend against mobile app contract', async () => {
    const opts = {
      provider: 'backend-api',
      providerBaseUrl: 'http://localhost:3000',
      pactUrls: ['../mobile/pacts/mobile-app-backend-api.json'],
      stateHandlers: {
        'a catch exists with ID catch-123': async () => {
          // Setup test data
          await setupCatch({ catchId: 'catch-123' });
        },
      },
    };

    await new Verifier(opts).verifyProvider();
  });
});
```

**Benefits**:
- ✅ Mobile knows exactly what API returns (no surprises)
- ✅ Backend can't break mobile app (contract violations caught in CI)
- ✅ Living documentation of API contracts

---

## 10. CI/CD Testing Pipeline

### 7.1 GitHub Actions Workflow

**File**: `.github/workflows/test.yml`

```yaml
name: Test Suite

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgis/postgis:15-3.3
        env:
          POSTGRES_USER: pescaria
          POSTGRES_PASSWORD: pescaria_test
          POSTGRES_DB: pescaria_test
        ports:
          - 5432:5432
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
      
      redis:
        image: redis:7-alpine
        ports:
          - 6379:6379
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
      
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '20'
          cache: 'npm'
          cache-dependency-path: backend/package-lock.json
      
      - name: Install dependencies
        working-directory: backend
        run: npm ci
      
      - name: Run linter
        working-directory: backend
        run: npm run lint
      
      - name: Run unit tests
        working-directory: backend
        run: npm test -- --coverage
      
      - name: Run E2E tests
        working-directory: backend
        env:
          DATABASE_URL: postgresql://pescaria:pescaria_test@localhost:5432/pescaria_test
          REDIS_HOST: localhost
          REDIS_PORT: 6379
          JWT_SECRET: test-secret
        run: npm run test:e2e
      
      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          files: backend/coverage/lcov.info
          flags: backend
      
      - name: SonarQube Scan
        uses: sonarsource/sonarcloud-github-action@master
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}

  mobile-tests:
    runs-on: ubuntu-latest
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v3
      
      - name: Setup Flutter
        uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.16.0'
          channel: 'stable'
      
      - name: Install dependencies
        working-directory: mobile
        run: flutter pub get
      
      - name: Run analyzer
        working-directory: mobile
        run: flutter analyze
      
      - name: Run tests with coverage
        working-directory: mobile
        run: flutter test --coverage
      
      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          files: mobile/coverage/lcov.info
          flags: mobile
```

---

## 8. Test Reporting

### 8.1 Test Results Dashboard

**Tools**:
- **Jest HTML Reporter**: HTML reports for backend tests
- **Codecov**: Code coverage tracking over time
- **SonarQube**: Code quality and security issues
- **TestRail** (optional): Manual test case management

**Example Report**:

```
Test Suites: 45 passed, 45 total
Tests:       324 passed, 324 total
Snapshots:   12 passed, 12 total
Time:        45.23s
Coverage:    85.67% (target: 80%)

Slowest Tests:
  1. CatchesService.create with fraud validation - 2.3s
  2. FeedService.getUserFeed with pagination - 1.8s
  3. AuthService.login with OAuth - 1.5s
```

---

## 9. Testing Checklist (Sprint Definition of Done)

Before marking sprint complete:

### Unit Tests
- [ ] All unit tests pass (`npm test`, `flutter test`)
- [ ] Code coverage ≥80% (lines, branches, functions)
- [ ] No skipped tests (`it.skip`, `test.skip`)
- [ ] All edge cases covered (null, empty, large inputs)
- [ ] All error paths tested

### Integration Tests
- [ ] All E2E tests pass (`npm run test:e2e`)
- [ ] Database interactions tested (create, read, update, delete)
- [ ] Authentication/authorization tested
- [ ] API error responses tested (400, 401, 404, 500)

### Code Quality
- [ ] No linter errors (`npm run lint`, `flutter analyze`)
- [ ] No critical SonarQube issues
- [ ] No security vulnerabilities (`npm audit`)
- [ ] All TODO comments addressed or ticketed

### Automated Device Testing
- [ ] Tested on iOS (iPhone SE minimum)
- [ ] Tested on Android (Samsung Galaxy A54 minimum)
- [ ] Tested with poor network (2G throttle)
- [ ] Tested offline behavior
- [ ] Accessibility tested (VoiceOver/TalkBack)
- [ ] Portuguese language correct (no English strings in UI)

### Performance
- [ ] API responses <500ms (p99)
- [ ] Mobile screen load <2s
- [ ] No memory leaks (Flutter DevTools check)
- [ ] Images optimized (<500KB each)

### Deployment
- [ ] Deployed to staging environment
- [ ] Smoke tests passed on staging
- [ ] Database migrations run successfully
- [ ] No breaking changes to API contracts

---

## 10. Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-01 | 2.0 | Initial TESTING_PROTOCOL.md for Planning v2.0 |

---

**MANDATORY FOR ALL DEVELOPMENT**  
**Last Updated**: February 13, 2026  
**Questions?** Ask QA Lead or check [MAIN.md](MAIN.md)
