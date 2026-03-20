# Coding Standards - Pescaria App

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ Active - MANDATORY for all contributors

---

## ⚠️ CRITICAL RULE: English-Only Code

**ALL code, database names, API endpoints, and technical identifiers MUST be in English.**

### ✅ Correct

```typescript
// Backend
export class UserService {
  async createCatch(userId: string, catchData: CreateCatchDto) {
    const fishingTrip = await this.findFishingTrip(catchData.tripId);
    // ...
  }
}

// Database
CREATE TABLE fishing_trips (
  trip_id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(user_id),
  location_geo GEOGRAPHY(Point, 4326)
);

// API Endpoints
POST /api/v1/catches
GET /api/v1/fishing-spots/:id
```

### ❌ Incorrect

```typescript
// NEVER use Portuguese in code
export class UsuarioService {
  async criarCaptura(idUsuario: string, dadosCaptura: CriarCapturaDto) {
    const pescaria = await this.buscarPescaria(dadosCaptura.idPescaria);
    // ...
  }
}

// NEVER use Portuguese in database
CREATE TABLE pescarias (
  id_pescaria UUID PRIMARY KEY,
  id_usuario UUID REFERENCES usuarios(id_usuario),
  localizacao_geo GEOGRAPHY(Point, 4326)
);
```

**Portuguese ONLY in**:
- User-facing strings (via i18n files: `pt-BR.json`, `en-US.json`)
- Comments explaining complex business logic (optional, but English preferred)
- Documentation for Brazilian-specific regulations (e.g., LGPD, Law 5.768/1971)

---

## 1. Naming Conventions

### 1.1 Backend (NestJS/TypeScript)

#### Classes & Interfaces

```typescript
// Classes: PascalCase
export class FishingSpotService { }
export class CatchValidationService { }

// Interfaces: PascalCase with "I" prefix (optional) or without
export interface ICreateCatchDto { }
export interface FraudValidationResult { }

// Enums: PascalCase
export enum UserType {
  ANGLER = 'angler',
  FISHING_SPOT = 'fishing_spot',
  TACKLE_SHOP = 'tackle_shop',
  INFLUENCER = 'influencer'
}

export enum ValidationStatus {
  PENDING = 'pending',
  VALIDATED = 'validated',
  VERIFIED = 'verified',
  REJECTED = 'rejected'
}
```

#### Functions & Methods

```typescript
// Functions: camelCase, verb + noun
export class UserService {
  // CRUD operations
  async createUser(dto: CreateUserDto): Promise<User> { }
  async findUserById(userId: string): Promise<User> { }
  async updateUserProfile(userId: string, dto: UpdateUserDto): Promise<User> { }
  async deleteUser(userId: string): Promise<void> { }
  
  // Business logic
  async validateCatchData(catchId: string): Promise<ValidationResult> { }
  async calculateFraudScore(catchData: CatchData): Promise<number> { }
  async sendNotification(userId: string, message: string): Promise<void> { }
}
```

#### Variables

```typescript
// Variables: camelCase
const userId = '123e4567-e89b-12d3-a456-426614174000';
const fishingTripData: CreateFishingTripDto = { /* ... */ };
const fraudScore = 0.25;
let isValidated = false;

// Constants: SCREAMING_SNAKE_CASE
const MAX_PHOTO_SIZE_MB = 10;
const DEFAULT_PAGE_SIZE = 50;
const FRAUD_THRESHOLD_SCORE = 0.7;
const JWT_ACCESS_TOKEN_EXPIRY = '15m';
const JWT_REFRESH_TOKEN_EXPIRY = '7d';

// Configuration constants
export const CONFIG = {
  DATABASE: {
    MAX_CONNECTIONS: 100,
    TIMEOUT_MS: 30000,
  },
  REDIS: {
    TTL_SECONDS: 3600,
    MAX_RETRIES: 3,
  },
} as const;
```

#### Files & Folders

```typescript
// Files: kebab-case (lowercase with hyphens)
user.service.ts
fishing-spot.controller.ts
catch-validation.module.ts
fraud-detection.service.spec.ts

// Folders: kebab-case
src/
  auth/
  users/
  fishing-spots/
  catches/
  fraud-validation/
  marketplace/
  notifications/
```

### 1.2 Frontend (Flutter/Dart)

#### Classes & Widgets

```dart
// Classes: PascalCase
class FishingSpotRepository { }
class CatchService { }
class UserProfile { }

// Widgets: PascalCase
class CatchListScreen extends StatelessWidget { }
class FishingMapWidget extends StatefulWidget { }
class CustomButton extends StatelessWidget { }

// Abstract classes: PascalCase (same as regular classes)
abstract class AuthenticationState { }
```

#### Functions & Methods

```dart
// Functions: camelCase
class CatchService {
  Future<Catch> createCatch(CreateCatchRequest request) async { }
  Future<List<Catch>> fetchUserCatches(String userId) async { }
  Future<void> deleteCatch(String catchId) async { }
  
  // Private methods: camelCase with underscore prefix
  Future<void> _uploadPhotosToS3(List<File> photos) async { }
  bool _isValidCatchData(CatchData data) { }
}
```

#### Variables

```dart
// Variables: camelCase
final String userId = 'user-123';
final Catch currentCatch = Catch(...);
bool isLoading = false;
List<FishingSpot> nearbySpots = [];

// Constants: lowerCamelCase (Dart convention, NOT SCREAMING_SNAKE_CASE)
const int maxPhotoSizeMB = 10;
const String defaultMapZoom = '12';
const Duration requestTimeout = Duration(seconds: 30);

// Private variables: camelCase with underscore prefix
String _authToken = '';
List<Catch> _cachedCatches = [];
```

#### Files & Folders

```dart
// Files: snake_case (lowercase with underscores - Dart convention)
user_service.dart
fishing_spot_repository.dart
catch_list_screen.dart
custom_button_widget.dart

// Folders: snake_case
lib/
  features/
    auth/
    catches/
    fishing_spots/
    marketplace/
  core/
    services/
    repositories/
    utils/
  shared/
    widgets/
    constants/
```

### 1.3 Database (PostgreSQL)

#### Tables & Columns

```sql
-- Tables: snake_case, plural
CREATE TABLE users (...);
CREATE TABLE fishing_trips (...);
CREATE TABLE catches (...);
CREATE TABLE fish_species (...);

-- Columns: snake_case
user_id UUID PRIMARY KEY,
created_at TIMESTAMPTZ DEFAULT NOW(),
location_geo GEOGRAPHY(Point, 4326),
is_premium BOOLEAN DEFAULT FALSE,
reputation_score DECIMAL(5,2) DEFAULT 0.0

-- Foreign keys: table_name_singular + _id
user_id UUID REFERENCES users(user_id),
fishing_spot_id UUID REFERENCES fishing_spots(fishing_spot_id),
fish_species_id UUID REFERENCES fish_species(fish_species_id)

-- Junction tables: table1_table2 (alphabetical order)
CREATE TABLE fishing_spot_species (
  fishing_spot_id UUID REFERENCES fishing_spots(fishing_spot_id),
  fish_species_id UUID REFERENCES fish_species(fish_species_id),
  PRIMARY KEY (fishing_spot_id, fish_species_id)
);
```

#### Indexes & Constraints

```sql
-- Indexes: idx_table_column(s)
CREATE INDEX idx_catches_user_id ON catches(user_id);
CREATE INDEX idx_catches_created_at ON catches(created_at DESC);
CREATE INDEX idx_fishing_spots_location ON fishing_spots USING GIST(location_geo);

-- Unique constraints: uq_table_column(s)
ALTER TABLE users ADD CONSTRAINT uq_users_email UNIQUE(email);
ALTER TABLE fishing_spots ADD CONSTRAINT uq_fishing_spots_slug UNIQUE(slug);

-- Check constraints: ck_table_condition
ALTER TABLE catches ADD CONSTRAINT ck_catches_weight_positive CHECK(weight_grams > 0);
ALTER TABLE bookings ADD CONSTRAINT ck_bookings_price_positive CHECK(total_price_brl >= 0);
```

### 1.4 API Endpoints

```typescript
// REST API: kebab-case, nouns, plurals
GET    /api/v1/users/:userId
POST   /api/v1/users
PATCH  /api/v1/users/:userId
DELETE /api/v1/users/:userId

GET    /api/v1/catches
POST   /api/v1/catches
GET    /api/v1/catches/:catchId
PATCH  /api/v1/catches/:catchId
DELETE /api/v1/catches/:catchId

GET    /api/v1/fishing-spots
GET    /api/v1/fishing-spots/:spotId
POST   /api/v1/fishing-spots/:spotId/bookings

// Query parameters: camelCase
GET /api/v1/catches?userId=123&startDate=2026-01-01&includePhotos=true
GET /api/v1/fishing-spots?lat=-23.550520&lng=-46.633308&radiusKm=10

// Avoid verbs in URLs (use HTTP methods)
❌ POST /api/v1/create-catch
✅ POST /api/v1/catches

❌ GET /api/v1/get-user/:userId
✅ GET /api/v1/users/:userId
```

---

## 2. Code Structure

### 2.1 Backend Module Structure (NestJS)

```
src/
  catches/
    dto/
      create-catch.dto.ts       # Request DTOs
      update-catch.dto.ts
      catch-response.dto.ts     # Response DTOs
    entities/
      catch.entity.ts           # TypeORM entity
    catches.controller.ts       # HTTP endpoints
    catches.service.ts          # Business logic
    catches.repository.ts       # Database access (optional)
    catches.module.ts           # Module definition
    catches.controller.spec.ts  # Controller tests
    catches.service.spec.ts     # Service tests
    index.ts                    # Barrel exports
```

**Controller Example** (catches.controller.ts):

```typescript
import { Controller, Get, Post, Body, Param, UseGuards } from '@nestjs/common';
import { ApiBearerAuth, ApiTags, ApiOperation } from '@nestjs/swagger';
import { CatchesService } from './catches.service';
import { CreateCatchDto } from './dto/create-catch.dto';
import { JwtAuthGuard } from '../auth/guards/jwt-auth.guard';
import { CurrentUser } from '../common/decorators/current-user.decorator';

@ApiTags('catches')
@Controller('api/v1/catches')
export class CatchesController {
  constructor(private readonly catchesService: CatchesService) {}

  @Post()
  @UseGuards(JwtAuthGuard)
  @ApiBearerAuth()
  @ApiOperation({ summary: 'Create a new catch' })
  async create(
    @CurrentUser() user: User,
    @Body() createCatchDto: CreateCatchDto,
  ) {
    return this.catchesService.create(user.userId, createCatchDto);
  }

  @Get(':catchId')
  @ApiOperation({ summary: 'Get catch by ID' })
  async findOne(@Param('catchId') catchId: string) {
    return this.catchesService.findOne(catchId);
  }
}
```

**Service Example** (catches.service.ts):

```typescript
import { Injectable, NotFoundException } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Catch } from './entities/catch.entity';
import { CreateCatchDto } from './dto/create-catch.dto';

@Injectable()
export class CatchesService {
  constructor(
    @InjectRepository(Catch)
    private readonly catchRepository: Repository<Catch>,
  ) {}

  async create(userId: string, dto: CreateCatchDto): Promise<Catch> {
    const catch_ = this.catchRepository.create({
      ...dto,
      userId,
    });
    return this.catchRepository.save(catch_);
  }

  async findOne(catchId: string): Promise<Catch> {
    const catch_ = await this.catchRepository.findOne({
      where: { catchId },
      relations: ['user', 'fishSpecies'],
    });
    
    if (!catch_) {
      throw new NotFoundException(`Catch with ID ${catchId} not found`);
    }
    
    return catch_;
  }
}
```

### 2.2 Frontend Feature Structure (Flutter Clean Architecture)

```
lib/
  features/
    catches/
      data/
        models/
          catch_model.dart          # JSON serialization
        repositories/
          catch_repository_impl.dart # Repository implementation
        datasources/
          catch_remote_datasource.dart # API calls
      domain/
        entities/
          catch.dart                # Domain entity (pure Dart)
        repositories/
          catch_repository.dart     # Abstract repository
        usecases/
          create_catch.dart         # Use case
          fetch_user_catches.dart
      presentation/
        screens/
          catch_list_screen.dart    # Screen widget
          catch_detail_screen.dart
          create_catch_screen.dart
        widgets/
          catch_card_widget.dart    # Reusable widgets
          catch_photo_viewer.dart
        bloc/                       # or cubit/
          catch_bloc.dart           # State management
          catch_event.dart
          catch_state.dart
```

**Entity Example** (domain/entities/catch.dart):

```dart
import 'package:equatable/equatable.dart';

class Catch extends Equatable {
  final String catchId;
  final String userId;
  final String fishSpeciesId;
  final double weightGrams;
  final double? lengthCm;
  final DateTime createdAt;
  final List<String> photoUrls;
  
  const Catch({
    required this.catchId,
    required this.userId,
    required this.fishSpeciesId,
    required this.weightGrams,
    this.lengthCm,
    required this.createdAt,
    required this.photoUrls,
  });
  
  @override
  List<Object?> get props => [
    catchId,
    userId,
    fishSpeciesId,
    weightGrams,
    lengthCm,
    createdAt,
    photoUrls,
  ];
}
```

**BLoC Example** (presentation/bloc/catch_bloc.dart):

```dart
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:equatable/equatable.dart';
import '../../domain/usecases/fetch_user_catches.dart';

// Events
abstract class CatchEvent extends Equatable {
  @override
  List<Object?> get props => [];
}

class FetchUserCatches extends CatchEvent {
  final String userId;
  FetchUserCatches(this.userId);
  
  @override
  List<Object?> get props => [userId];
}

// States
abstract class CatchState extends Equatable {
  @override
  List<Object?> get props => [];
}

class CatchInitial extends CatchState {}
class CatchLoading extends CatchState {}
class CatchLoaded extends CatchState {
  final List<Catch> catches;
  CatchLoaded(this.catches);
  
  @override
  List<Object?> get props => [catches];
}
class CatchError extends CatchState {
  final String message;
  CatchError(this.message);
  
  @override
  List<Object?> get props => [message];
}

// BLoC
class CatchBloc extends Bloc<CatchEvent, CatchState> {
  final FetchUserCatches fetchUserCatchesUseCase;
  
  CatchBloc({required this.fetchUserCatchesUseCase}) : super(CatchInitial()) {
    on<FetchUserCatches>(_onFetchUserCatches);
  }
  
  Future<void> _onFetchUserCatches(
    FetchUserCatches event,
    Emitter<CatchState> emit,
  ) async {
    emit(CatchLoading());
    
    final result = await fetchUserCatchesUseCase(event.userId);
    
    result.fold(
      (failure) => emit(CatchError(failure.message)),
      (catches) => emit(CatchLoaded(catches)),
    );
  }
}
```

---

## 3. Documentation Standards

### 3.1 JSDoc Comments (Backend)

**MANDATORY for all public APIs**:

```typescript
/**
 * Creates a new catch record with fraud validation.
 * 
 * @param userId - The ID of the user creating the catch
 * @param dto - The catch data including photos, species, weight, and location
 * @returns The created catch with validation status
 * @throws {BadRequestException} If photo size exceeds 10MB or location is invalid
 * @throws {NotFoundException} If fish species not found in database
 * 
 * @example
 * const catch = await catchesService.create(
 *   'user-123',
 *   { fishSpeciesId: 'species-456', weightGrams: 5000, ... }
 * );
 */
async create(userId: string, dto: CreateCatchDto): Promise<Catch> {
  // Implementation
}
```

### 3.2 Dart Comments (Frontend)

```dart
/// Creates a new catch and uploads photos to S3.
///
/// The catch will be validated through a 7-layer fraud detection system.
/// Photos are uploaded directly to S3 using presigned URLs.
///
/// **Parameters:**
/// - [request]: The catch data including photos, species, and location
///
/// **Returns:** The created [Catch] with validation status
///
/// **Throws:**
/// - [NetworkException] if upload fails
/// - [ValidationException] if data is invalid
///
/// **Example:**
/// ```dart
/// final catch = await catchService.createCatch(
///   CreateCatchRequest(
///     fishSpeciesId: 'species-123',
///     weightGrams: 5000,
///     photos: [File('photo1.jpg')],
///   ),
/// );
/// ```
Future<Catch> createCatch(CreateCatchRequest request) async {
  // Implementation
}
```

### 3.3 Inline Comments

```typescript
// Use comments to explain WHY, not WHAT
// ❌ BAD: Obvious comments
const userId = request.user.userId; // Get user ID

// ✅ GOOD: Explain business logic
// Calculate fraud score using weighted average of 7 validation layers
// EXIF (20%) + AI (30%) + Consistency (15%) + Behavioral (15%) + Community (10%)
const fraudScore = this.calculateWeightedFraudScore(validationResults);

// ✅ GOOD: Explain non-obvious decisions
// Use Math.ceil to ensure minimum 1 page even for 0 results
// (prevents division by zero in pagination component)
const totalPages = Math.ceil(totalCount / pageSize);

// ✅ GOOD: Document workarounds
// HACK: PostGIS ST_DWithin requires meters for GEOGRAPHY type,
// but our API accepts kilometers. Convert here.
const radiusMeters = radiusKm * 1000;
```

### 3.4 README Files

**Every module/feature MUST have a README.md**:

```markdown
# Catches Module

## Overview
Handles catch creation, validation, and retrieval with 7-layer fraud detection.

## Features
- Create catch with photos (max 10MB each)
- 7-layer fraud validation (EXIF, AI, consistency, behavioral, community, video, automated AI)
- Fetch user catches with pagination
- Update catch (caption only, within 24 hours)
- Delete catch

## API Endpoints
- `POST /api/v1/catches` - Create catch
- `GET /api/v1/catches` - List catches (paginated)
- `GET /api/v1/catches/:catchId` - Get catch details
- `PATCH /api/v1/catches/:catchId` - Update catch
- `DELETE /api/v1/catches/:catchId` - Delete catch

## Database Tables
- `catches` - Main catch data
- `fraud_validations` - Validation results for each catch

## External Dependencies
- AWS S3 (photo storage via presigned URLs)
- Cloudinary (AI fish detection)
- AWS Rekognition (image validation)

## Testing
```bash
npm run test catches
npm run test:e2e catches
```

## Related Modules
- `fraud-validation` - Fraud detection logic
- `fish-species` - Fish species data
- `uploads` - S3 presigned URL generation
```

---

## 4. Error Handling

### 4.1 Standardized Error Codes

**All errors must use standardized error codes** for easier troubleshooting, logging, and LLM debugging.

**Format**: `DOMAIN_XXX` where DOMAIN is the module and XXX is a 3-digit number.

**Error Code Registry**:

```typescript
// src/common/errors/error-codes.ts
export const ErrorCodes = {
  // Authentication (AUTH_xxx)
  AUTH_001: 'Invalid credentials',
  AUTH_002: 'Token expired',
  AUTH_003: 'Insufficient permissions',
  AUTH_004: 'Account suspended',
  AUTH_005: 'Rate limit exceeded',
  
  // Database (DB_xxx)
  DB_001: 'Entity not found',
  DB_002: 'Duplicate entry',
  DB_003: 'Foreign key constraint violation',
  DB_004: 'Connection timeout',
  
  // Fraud Detection (FRAUD_xxx)
  FRAUD_001: 'EXIF data missing or tampered',
  FRAUD_002: 'AI validation failed (species mismatch)',
  FRAUD_003: 'Suspicious behavioral pattern detected',
  FRAUD_004: 'Duplicate photo hash',
  
  // File Upload (FILE_xxx)
  FILE_001: 'File size exceeds limit',
  FILE_002: 'Invalid file type',
  FILE_003: 'Upload failed (S3 error)',
  
  // Payment (PAY_xxx)
  PAY_001: 'Payment authorization failed',
  PAY_002: 'Refund not allowed',
  PAY_003: 'Insufficient balance',
  
  // External APIs (EXT_xxx)
  EXT_001: 'Mapbox API error',
  EXT_002: 'Google Maps geocoding failed',
  EXT_003: 'Cloudinary processing timeout',
  EXT_004: 'PagBank API unavailable',
} as const;

export type ErrorCode = keyof typeof ErrorCodes;
```

### 4.2 Backend Error Handling (NestJS)

```typescript
import { HttpException, HttpStatus, Injectable } from '@nestjs/common';
import { ErrorCodes } from '../common/errors/error-codes';

@Injectable()
export class CatchesService {
  async create(userId: string, dto: CreateCatchDto): Promise<Catch> {
    // Validate species exists
    const species = await this.fishSpeciesRepository.findOne({
      where: { fishSpeciesId: dto.fishSpeciesId },
    });
    
    if (!species) {
      throw new HttpException(
        {
          statusCode: HttpStatus.NOT_FOUND,
          message: 'Fish species not found',
          error: 'DB_001', // ✅ Standardized error code
          errorMessage: ErrorCodes.DB_001,
          details: { fishSpeciesId: dto.fishSpeciesId },
        },
        HttpStatus.NOT_FOUND,
      );
    }
    
    // Validate photo sizes
    if (dto.photos.some(p => p.sizeBytes > 10 * 1024 * 1024)) {
      throw new HttpException(
        {
          statusCode: HttpStatus.BAD_REQUEST,
          message: 'Photo size exceeds 10MB limit',
          error: 'FILE_001', // ✅ Standardized error code
          errorMessage: ErrorCodes.FILE_001,
        },
        HttpStatus.BAD_REQUEST,
      );
    }
    
    try {
      // Business logic
      const catch_ = await this.catchRepository.save({...});
      return catch_;
    } catch (error) {
      // Log error with context
      this.logger.error(
        `Failed to create catch for user ${userId}`,
        error.stack,
        'CatchesService',
      );
      
      throw new HttpException(
        {
          statusCode: HttpStatus.INTERNAL_SERVER_ERROR,
          message: 'Failed to create catch',
          error: 'INTERNAL_SERVER_ERROR',
        },
        HttpStatus.INTERNAL_SERVER_ERROR,
      );
    }
  }
}
```

### 4.2 Frontend (Flutter)

```dart
import 'package:dartz/dartz.dart';

// Define custom exceptions
class NetworkException implements Exception {
  final String message;
  NetworkException(this.message);
}

class ValidationException implements Exception {
  final String message;
  ValidationException(this.message);
}

// Use Either for error handling
class CatchRepository {
  Future<Either<Failure, Catch>> createCatch(CreateCatchRequest request) async {
    try {
      final response = await _apiClient.post(
        '/api/v1/catches',
        data: request.toJson(),
      );
      
      if (response.statusCode == 201) {
        return Right(Catch.fromJson(response.data));
      } else {
        return Left(ServerFailure(
          message: response.data['message'] ?? 'Unknown error',
          statusCode: response.statusCode,
        ));
      }
    } on DioException catch (e) {
      if (e.type == DioExceptionType.connectionTimeout) {
        return Left(NetworkFailure('Connection timeout'));
      } else if (e.type == DioExceptionType.receiveTimeout) {
        return Left(NetworkFailure('Receive timeout'));
      } else {
        return Left(NetworkFailure('Network error: ${e.message}'));
      }
    } catch (e) {
      return Left(UnknownFailure(e.toString()));
    }
  }
}

// Failure classes
abstract class Failure {
  final String message;
  Failure(this.message);
}

class ServerFailure extends Failure {
  final int? statusCode;
  ServerFailure({required String message, this.statusCode}) : super(message);
}

class NetworkFailure extends Failure {
  NetworkFailure(String message) : super(message);
}

class ValidationFailure extends Failure {
  ValidationFailure(String message) : super(message);
}
```

---

## 5. Testing Standards

### 5.1 Backend Unit Tests

```typescript
import { Test, TestingModule } from '@nestjs/testing';
import { CatchesService } from './catches.service';
import { getRepositoryToken } from '@nestjs/typeorm';
import { Catch } from './entities/catch.entity';

describe('CatchesService', () => {
  let service: CatchesService;
  let mockRepository: any;

  beforeEach(async () => {
    mockRepository = {
      create: jest.fn(),
      save: jest.fn(),
      findOne: jest.fn(),
    };

    const module: TestingModule = await Test.createTestingModule({
      providers: [
        CatchesService,
        {
          provide: getRepositoryToken(Catch),
          useValue: mockRepository,
        },
      ],
    }).compile();

    service = module.get<CatchesService>(CatchesService);
  });

  describe('create', () => {
    it('should create a catch successfully', async () => {
      // Arrange
      const userId = 'user-123';
      const dto: CreateCatchDto = {
        fishSpeciesId: 'species-456',
        weightGrams: 5000,
        photos: [],
      };
      const expectedCatch: Catch = { catchId: 'catch-789', ...dto };
      
      mockRepository.create.mockReturnValue(expectedCatch);
      mockRepository.save.mockResolvedValue(expectedCatch);

      // Act
      const result = await service.create(userId, dto);

      // Assert
      expect(result).toEqual(expectedCatch);
      expect(mockRepository.create).toHaveBeenCalledWith({ ...dto, userId });
      expect(mockRepository.save).toHaveBeenCalledWith(expectedCatch);
    });

    it('should throw NotFoundException when species not found', async () => {
      // Arrange
      const userId = 'user-123';
      const dto: CreateCatchDto = { fishSpeciesId: 'invalid', weightGrams: 5000 };
      
      mockRepository.findOne.mockResolvedValue(null);

      // Act & Assert
      await expect(service.create(userId, dto)).rejects.toThrow(NotFoundException);
    });
  });
});
```

### 5.2 Frontend Widget Tests

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:mocktail/mocktail.dart';
import 'package:pescaria_app/features/catches/presentation/screens/catch_list_screen.dart';

class MockCatchBloc extends Mock implements CatchBloc {}

void main() {
  late MockCatchBloc mockBloc;

  setUp(() {
    mockBloc = MockCatchBloc();
  });

  testWidgets('CatchListScreen shows loading indicator when loading',
      (WidgetTester tester) async {
    // Arrange
    when(() => mockBloc.state).thenReturn(CatchLoading());

    // Act
    await tester.pumpWidget(
      MaterialApp(
        home: BlocProvider<CatchBloc>.value(
          value: mockBloc,
          child: CatchListScreen(),
        ),
      ),
    );

    // Assert
    expect(find.byType(CircularProgressIndicator), findsOneWidget);
  });

  testWidgets('CatchListScreen shows catches when loaded',
      (WidgetTester tester) async {
    // Arrange
    final catches = [
      Catch(catchId: '1', fishSpeciesId: 'species-1', weightGrams: 5000, ...),
      Catch(catchId: '2', fishSpeciesId: 'species-2', weightGrams: 3000, ...),
    ];
    when(() => mockBloc.state).thenReturn(CatchLoaded(catches));

    // Act
    await tester.pumpWidget(
      MaterialApp(
        home: BlocProvider<CatchBloc>.value(
          value: mockBloc,
          child: CatchListScreen(),
        ),
      ),
    );

    // Assert
    expect(find.byType(CatchCardWidget), findsNWidgets(2));
  });
}
```

---

## 6. Git Standards

### 6.1 Commit Messages (Semantic Commits)

**Format**: `<type>(<scope>): <subject>`

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Adding/updating tests
- `refactor`: Code refactoring (no functional changes)
- `perf`: Performance improvements
- `style`: Code style changes (formatting, missing semicolons)
- `chore`: Build process, dependencies, tooling
- `ci`: CI/CD pipeline changes

**Examples**:

```bash
# Feature
feat(catches): add video proof upload for competitions
feat(auth): implement Instagram OAuth login

# Bug fix
fix(catches): prevent duplicate photo upload on retry
fix(map): correct marker clustering at zoom level 12

# Documentation
docs(api): update catches endpoint with new validation fields
docs(readme): add Docker setup instructions

# Tests
test(catches): add unit tests for fraud validation service
test(auth): add E2E tests for login flow

# Refactoring
refactor(catches): extract fraud validation into separate service
refactor(map): replace deprecated MapBox SDK methods

# Performance
perf(feed): implement Redis caching for user feed queries
perf(database): add composite index on catches(user_id, created_at)
```

**Commit Body (optional but recommended)**:

```bash
git commit -m "feat(catches): add 7-layer fraud validation system

- Layer 1: EXIF location/timestamp validation (20% weight)
- Layer 2: AI fish detection via Cloudinary (30% weight)
- Layer 3: Weight/length consistency check (15% weight)
- Layer 4: User behavioral patterns (15% weight)
- Layer 5: Community reports (10% weight)
- Layer 6: Video proof (required for competitions)
- Layer 7: Automated AI review for flagged catches

Catches with fraud score >70 are flagged for automated AI review (escalate to admin only if AI confidence <80%).
Competition catches require video proof and score <30.

Closes #42"
```

### 6.2 Branch Naming

```bash
# Feature branches
feature/add-video-proof-validation
feature/implement-booking-system
feature/marketplace-product-listings

# Bug fix branches
bugfix/fix-photo-upload-retry-logic
bugfix/correct-map-marker-positions
bugfix/fix-jwt-token-expiry

# Hotfix branches (critical production bugs)
hotfix/fix-payment-webhook-failure
hotfix/patch-sql-injection-vulnerability

# Chore branches
chore/upgrade-nestjs-to-v10
chore/update-flutter-dependencies
chore/add-sonarqube-integration
```

### 6.3 Pull Request Template

```markdown
## Description
Brief description of changes.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Related Issues
Closes #<issue_number>

## Checklist
- [ ] Code follows project coding standards (CODING_STANDARDS.md)
- [ ] Self-review of code completed
- [ ] Code commented where necessary (complex logic explained)
- [ ] Documentation updated (README, API docs, MAIN.md)
- [ ] Unit tests added/updated (>80% coverage maintained)
- [ ] Integration tests added/updated (if applicable)
- [ ] E2E tests added/updated (if applicable)
- [ ] All tests pass (`npm test` or `flutter test`)
- [ ] SonarQube quality gate passed (no critical issues)
- [ ] No new linter warnings (`npm run lint` or `flutter analyze`)
- [ ] Database migrations created (if schema changed)
- [ ] API documentation updated (Swagger/OpenAPI)
- [ ] Tested on iOS (if mobile change)
- [ ] Tested on Android (if mobile change)
- [ ] Deployed to staging environment
- [ ] QA testing completed

## Screenshots (if applicable)
Attach screenshots or GIFs demonstrating the change.

## Performance Impact
Describe any performance implications (positive or negative).

## Security Considerations
Describe any security implications and mitigations.
```

---

## 7. Automated Quality Gates Checklist

**ALL checks automated via GitHub Actions (no human review)**

### Git Hooks (Pre-commit - Runs Locally)

**Auto-formatting**:
- [x] ESLint auto-fix applied
- [x] Prettier formatting applied
- [x] Imports sorted and organized

**Type Safety**:
- [ ] TypeScript type check passes (tsc --noEmit)
- [ ] Dart analyzer passes (no warnings)

**Tests**:
- [ ] Unit tests for changed files pass

**Commit Message**:
- [ ] Follows conventional commits (feat:, fix:, docs:, etc.)
- [ ] No TODO/FIXME in staged files

### GitHub Actions (PR - Runs on Every Push)

**Functionality**:
- [ ] All unit tests pass (>80% coverage for new code)
- [ ] All integration tests pass
- [ ] All E2E tests pass (critical user flows)

**Code Quality**:
- [ ] SonarQube quality gate PASS (≥80% coverage, 0 critical issues)
- [ ] ESLint/Prettier passes (no warnings)
- [ ] No code smells (SonarQube analysis)
- [ ] No security vulnerabilities (Snyk scan)

**Visual & Performance**:
- [ ] Visual regression tests PASS (Percy or Flutter Goldens)
- [ ] Lighthouse CI scores ≥90 (performance, a11y, SEO)
- [ ] Bundle size within budget (<200KB gzipped)

**API Compatibility**:
- [ ] Contract tests PASS (Pact - frontend/backend compatibility)
- [ ] API documentation updated (Swagger/OpenAPI)
- [ ] Comments explain WHY, not WHAT

**Testing**:
- [ ] Unit tests added/updated (>80% coverage)
- [ ] Integration tests added (if applicable)
- [ ] All tests pass
- [ ] Tests cover edge cases

**Security**:
- [ ] No sensitive data in logs (passwords, tokens, PII)
- [ ] SQL injection prevented (parameterized queries)
- [ ] XSS prevented (input sanitized)
- [ ] Authentication/authorization checked
- [ ] Rate limiting applied (if public endpoint)

**Performance**:
- [ ] No N+1 queries (use eager loading)
- [ ] Indexes added for queries (if database change)
- [ ] API response cached (if applicable)
- [ ] Large data paginated

**Documentation**:
- [ ] JSDoc/Dartdoc comments added for public APIs
- [ ] README updated (if module behavior changed)
- [ ] API documentation updated (Swagger)
- [ ] Database schema diagram updated (if schema changed)

---

## 8. Linting & Formatting

### 8.1 Backend (.eslintrc.js)

```javascript
module.exports = {
  parser: '@typescript-eslint/parser',
  parserOptions: {
    project: 'tsconfig.json',
    tsconfigRootDir: __dirname,
    sourceType: 'module',
  },
  plugins: ['@typescript-eslint/eslint-plugin'],
  extends: [
    'plugin:@typescript-eslint/recommended',
    'plugin:prettier/recommended',
  ],
  root: true,
  env: {
    node: true,
    jest: true,
  },
  ignorePatterns: ['.eslintrc.js'],
  rules: {
    '@typescript-eslint/interface-name-prefix': 'off',
    '@typescript-eslint/explicit-function-return-type': 'warn',
    '@typescript-eslint/explicit-module-boundary-types': 'off',
    '@typescript-eslint/no-explicit-any': 'error',
    '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
    'no-console': 'warn',
  },
};
```

### 8.2 Backend (.prettierrc)

```json
{
  "singleQuote": true,
  "trailingComma": "all",
  "printWidth": 100,
  "tabWidth": 2,
  "semi": true
}
```

### 8.3 Frontend (analysis_options.yaml)

```yaml
include: package:flutter_lints/flutter.yaml

linter:
  rules:
    # Style rules
    - always_declare_return_types
    - always_put_required_named_parameters_first
    - always_use_package_imports
    - avoid_print
    - avoid_unnecessary_containers
    - prefer_const_constructors
    - prefer_const_declarations
    - prefer_const_literals_to_create_immutables
    - prefer_single_quotes
    - sort_child_properties_last
    - use_key_in_widget_constructors
    
    # Error rules
    - avoid_types_as_parameter_names
    - no_duplicate_case_values
    - valid_regexps
    
analyzer:
  exclude:
    - "**/*.g.dart"
    - "**/*.freezed.dart"
  errors:
    invalid_annotation_target: ignore
  language:
    strict-casts: true
    strict-inference: true
    strict-raw-types: true
```

### 8.4 Running Linters

```bash
# Backend
npm run lint              # Check for issues
npm run lint:fix          # Auto-fix issues
npm run format            # Format with Prettier

# Frontend
flutter analyze           # Check for issues
dart fix --apply          # Auto-fix issues
dart format lib/ test/    # Format code
```

---

## 9. Performance Standards

### 9.1 Backend

```typescript
// ❌ BAD: N+1 query problem
async getUserCatches(userId: string): Promise<Catch[]> {
  const catches = await this.catchRepository.find({ where: { userId } });
  
  // N queries (one per catch)
  for (const catch_ of catches) {
    catch_.fishSpecies = await this.fishSpeciesRepository.findOne({
      where: { fishSpeciesId: catch_.fishSpeciesId },
    });
  }
  
  return catches;
}

// ✅ GOOD: Eager loading (1 query)
async getUserCatches(userId: string): Promise<Catch[]> {
  return this.catchRepository.find({
    where: { userId },
    relations: ['fishSpecies', 'fishingTrip'], // Eager load
  });
}

// ✅ BETTER: Pagination + caching
@Cacheable({ ttl: 300 }) // Cache for 5 minutes
async getUserCatches(
  userId: string,
  page: number = 1,
  pageSize: number = 50,
): Promise<PaginatedResponse<Catch>> {
  const [catches, totalCount] = await this.catchRepository.findAndCount({
    where: { userId },
    relations: ['fishSpecies'],
    order: { createdAt: 'DESC' },
    skip: (page - 1) * pageSize,
    take: pageSize,
  });
  
  return {
    data: catches,
    meta: {
      page,
      pageSize,
      totalCount,
      totalPages: Math.ceil(totalCount / pageSize),
    },
  };
}
```

### 9.2 Frontend

```dart
// ❌ BAD: Rebuilding entire list on every change
class CatchListScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return ListView.builder(
      itemCount: catches.length,
      itemBuilder: (context, index) {
        return CatchCard(catch: catches[index]); // Rebuilds all cards
      },
    );
  }
}

// ✅ GOOD: Use const constructors and keys
class CatchListScreen extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return ListView.builder(
      itemCount: catches.length,
      itemBuilder: (context, index) {
        final catch_ = catches[index];
        return CatchCard(
          key: ValueKey(catch_.catchId), // Preserve widget state
          catch: catch_,
        );
      },
    );
  }
}

class CatchCard extends StatelessWidget {
  const CatchCard({Key? key, required this.catch_}) : super(key: key);
  
  final Catch catch_;
  
  @override
  Widget build(BuildContext context) {
    return const Card(...); // const widgets don't rebuild
  }
}

// ✅ BETTER: Lazy loading with pagination
class CatchListScreen extends StatefulWidget {
  @override
  _CatchListScreenState createState() => _CatchListScreenState();
}

class _CatchListScreenState extends State<CatchListScreen> {
  final ScrollController _scrollController = ScrollController();
  
  @override
  void initState() {
    super.initState();
    _scrollController.addListener(_onScroll);
  }
  
  void _onScroll() {
    if (_scrollController.position.pixels >= 
        _scrollController.position.maxScrollExtent * 0.9) {
      // Load more when 90% scrolled
      context.read<CatchBloc>().add(LoadMoreCatches());
    }
  }
  
  @override
  Widget build(BuildContext context) {
    return ListView.builder(
      controller: _scrollController,
      itemCount: catches.length + 1, // +1 for loading indicator
      itemBuilder: (context, index) {
        if (index == catches.length) {
          return const CircularProgressIndicator();
        }
        return CatchCard(
          key: ValueKey(catches[index].catchId),
          catch: catches[index],
        );
      },
    );
  }
}
```

---

## 10. Security Standards

### 10.1 Environment Variables

```typescript
// ❌ BAD: Hardcoded secrets
const apiKey = 'sk_live_123456789abcdef';
const databaseUrl = 'postgresql://user:password@localhost:5432/pescaria';

// ✅ GOOD: Use environment variables
import { ConfigService } from '@nestjs/config';

@Injectable()
export class SomeService {
  constructor(private configService: ConfigService) {}
  
  async someMethod() {
    const apiKey = this.configService.get<string>('STRIPE_API_KEY');
    const databaseUrl = this.configService.get<string>('DATABASE_URL');
  }
}

// .env (NEVER commit this file)
DATABASE_URL=postgresql://user:password@localhost:5432/pescaria
JWT_SECRET=your-256-bit-secret-key-here
AWS_ACCESS_KEY_ID=AKIAIOSFODNN7EXAMPLE
AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY

// .env.example (commit this as template)
DATABASE_URL=postgresql://user:password@localhost:5432/pescaria_dev
JWT_SECRET=generate-with-openssl-rand-base64-32
AWS_ACCESS_KEY_ID=your-aws-key-here
AWS_SECRET_ACCESS_KEY=your-aws-secret-here
```

### 10.2 Input Validation

```typescript
import { IsString, IsNumber, IsUUID, Min, Max, IsOptional } from 'class-validator';

export class CreateCatchDto {
  @IsUUID()
  fishSpeciesId: string;
  
  @IsNumber()
  @Min(1) // Minimum 1 gram
  @Max(1000000) // Maximum 1 ton (1M grams)
  weightGrams: number;
  
  @IsNumber()
  @IsOptional()
  @Min(0)
  @Max(10000) // Maximum 10 meters
  lengthCm?: number;
  
  @IsString()
  @IsOptional()
  @MaxLength(500)
  caption?: string;
}
```

---

## 11. Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-01 | 2.0 | Initial CODING_STANDARDS.md for Planning v2.0 |

---

**MANDATORY FOR ALL CONTRIBUTORS**  
**Last Updated**: February 13, 2026  
**Questions?** Ask in #pescaria-app Slack or check [MAIN.md](MAIN.md)
