# MAIN - Pescaria App Master Reference

**Version**: 2.7 (LLM-First Local Development Edition)  
**Last Updated**: February 13, 2026  
**Status**: Planning v2.7 (6-month MVP, **100% LLM-assisted development MANDATORY**, ZERO external funding, 100% LOCAL development first, 12-layer testing + Observability)

---

## Document Purpose

This is the **MAIN REFERENCE DOCUMENT** for the Pescaria App project. It consolidates all critical information, standards, and decisions in one place.

**When in doubt, check MAIN.md first.**

---

## 1. Quick Reference

### 1.1 Project Overview

**Name**: Pescaria App  
**Tagline**: A Rede Social de Pesca do Brasil  
**Mission**: Empower Brazilian anglers to discover, share, and improve their fishing experiences through a trusted, accessible, and locally-focused social platform.

**Target Launch**: Q3 2026 (6 months from now)  
**Target Market**: 15M Brazilian recreational anglers  
**Year 1 Goal**: 50K users, R$693K revenue (Year 3: R$6.93M)

---

### 1.2 DEVELOPMENT STRATEGY: 100% LOCAL FIRST

**⚠️ CRITICAL CONSTRAINTS:**
1. **ZERO external funding**
2. **100% LLM-assisted development (MANDATORY)**
3. **100% LOCAL development environment**

**📋 DEVELOPMENT PHASES:**

#### Phase 1: LOCAL DEVELOPMENT (Months 1-6) - CURRENT
- ✅ **Cost**: R$0/month
- ✅ **Stack**: 100% local services via Docker
- ✅ **No cloud account needed**
- ✅ **LLM-assisted development mandatory**

**Local Services**:
- PostgreSQL 15 + PostGIS 3.3 (Docker)
- Redis 7 (Docker)
- MinIO (S3-compatible storage, Docker)
- Mailpit (SMTP testing, Docker)

**Developer Experience (DX) Tools**:
- Pre-commit hooks (Husky + lint-staged): Auto-format, lint, test before commit
- Conventional commits (Commitlint): Standardized commit messages
- AI code review (CodeRabbit, DeepSource): Automated PR reviews
- Hot reload (ts-node-dev, Flutter fast refresh): 3x faster dev cycle
- Dev Containers (VS Code): Reproducible environment in 5 minutes

**📖 Quick Start Guide**: See [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) for step-by-step instructions
- All development tools (NestJS, Flutter) local

**🎯 GOAL:** Build complete MVP locally, test thoroughly, THEN deploy.

#### Phase 2: CLOUD DEPLOYMENT (After MVP complete)
- Deploy to AWS Free Tier (12 months free)
- OR cheaper alternatives (Digital Ocean, Hetzner)
- Only after MVP is 100% functional locally

#### Phase 3: SCALING (After validation + R$100K revenue)
- Paid AWS services (CloudFront, ElastiCache, Rekognition)
- Auto-scaling
- Global CDN

**💰 ESTIMATED COSTS:**
- **Months 1-6 (Local Dev)**: R$0/month
- **Months 7-18 (AWS Free Tier)**: R$0-50/month
- **After Free Tier expires**: R$100-200/month OR migrate to cheaper provider
- Consider migration to cheaper alternatives (Digital Ocean, Linode, Hetzner)
- Or continue with minimal AWS costs (~R$50-100/month with db.t3.micro paid)

---

### 1.3 Tech Stack Table (LOCAL DEVELOPMENT FIRST)

| Layer | Technology | Version | Environment | Rationale |
|-------|-----------|---------|-------------|-----------|
| **Mobile** | Flutter | 3.16+ | Local | Native performance, single codebase (iOS/Android/Web) |
| **Language (Mobile)** | Dart | 3.2+ | Local | Type-safe, null-safe, AOT compilation |
| **Backend** | NestJS | 10+ | Local | Modular, TypeScript, testable, LLM-friendly |
| **Language (Backend)** | TypeScript | 5+ | Local | Type safety, IntelliSense, LLM best practices |
| **Runtime** | Node.js | 20 LTS | Local | Stable, long-term support |
| **Database** | PostgreSQL (Docker) | 15+ | Local → AWS RDS | **LOCAL**: Docker container. **DEPLOY**: AWS RDS Free Tier (12m) |
| **Geospatial** | PostGIS | 3.3+ | Local → AWS RDS | Native geography types, spatial indexes |
| **ORM** | TypeORM | 0.3+ | Local | TypeScript-first, migrations, query builder |
| **Cache** | Redis (Docker) | 7+ | Local → ElastiCache | **LOCAL**: Docker. **DEPLOY**: AWS ElastiCache (if needed) |
| **Storage** | MinIO (Docker) | Latest | Local → S3 | **LOCAL**: S3-compatible Docker. **DEPLOY**: AWS S3 Free Tier |
| **Email** | Mailpit (Docker) | Latest | Local → SES | **LOCAL**: SMTP testing. **DEPLOY**: AWS SES Free Tier |
| **CI/CD** | GitHub Actions | - | Cloud | Automated tests, deploy when ready |
| **LLM Agents** | GitHub Copilot / Cursor | Latest | Local | **MANDATORY**: 100% LLM-assisted development |
| **Maps** | Mapbox | GL JS 3+ | Cloud | $4/1000 loads, beautiful tiles (defer to deploy) |
| **Payment** | PagBank | API v4 | Cloud | 3.99% fees, split payment (defer to deploy) |
| **Feature Flags** | Unleash (Docker) | Latest | Local | Toggle features, A/B testing, gradual rollout |
| **Monitoring** | Grafana + Prometheus | Latest | Local → Cloud | Performance monitoring, observability |
| **Auth** | Firebase Auth | - | Cloud | OAuth providers (Google, Apple, Instagram) |
| **Quality Gate** | SonarQube (Docker) | Latest | Local | Code quality, 80%+ coverage mandatory |

**💰 COST DURING PLANNING/DEVELOPMENT:**
- **All local services**: R$0/month (Docker containers)
- **LLM tools**: R$10-20/month (GitHub Copilot or Cursor)
- **Cloud services**: R$0 (not needed until deploy)

---

### 1.4 LLM-Assisted Development (MANDATORY)

**🚨 CRITICAL REQUIREMENT: 100% LLM-assisted development is MANDATORY for this project.**

#### 1.4.1 Why LLM-First Development?

- **Speed**: 3-5x faster development (45min task → 10min)
- **Quality**: AI detects patterns humans miss
- **Consistency**: Enforces coding standards automatically
- **Cost**: R$10-20/month tools save 20-40 hours/week
- **Zero funding**: Can't afford slow development

#### 1.4.2 Required LLM Configuration (ALREADY CREATED)

**✅ Configuration files created and mandatory:**

1. **`.github/copilot-instructions.md`**
   - GitHub Copilot instructions
   - Project context, patterns, anti-patterns
   - Loaded automatically by Copilot

2. **`.vscode/settings.json`**
   - VS Code + Copilot configuration
   - Auto-formatting, linting, suggestions
   - Required for consistent experience

3. **`.cursor/config.json`**
   - Cursor AI configuration
   - Model settings, context window
   - Alternative to Copilot

4. **`.cursor/instructions.md`**
   - Cursor-specific instructions
   - Context loading priority
   - Auto-execution rules

#### 1.4.3 Required Tools (Choose ONE)

**Option A: GitHub Copilot** (Recommended for beginners)
- **Cost**: $10/month (or free for students)
- **Installation**: VS Code extension
- **Features**: Code completion, chat, inline suggestions
- **Learning curve**: Low

**Option B: Cursor AI** (Recommended for power users)
- **Cost**: $20/month (or free tier)
- **Installation**: Standalone editor (VS Code fork)
- **Features**: Multi-file edits, command execution, better context
- **Learning curve**: Medium

**Setup Guide**: See `docs/standards/LLM_AGENTS_GUIDE.md` (complete 1000+ line guide)

#### 1.4.4 Development Workflow

**EVERY development task must use LLM:**

1. **Planning**:
   - Ask LLM: "Generate complete CRUD for fishing trips"
   - Review requirements, confirm with LLM

2. **Implementation**:
   - LLM generates: Service + Controller + DTOs + Entity + Tests
   - Developer reviews, adjusts business logic
   - LLM fixes issues based on feedback

3. **Testing**:
   - LLM generates comprehensive tests (80%+ coverage)
   - Developer runs tests, LLM fixes failures
   - Iterate until green

4. **Documentation**:
   - LLM generates JSDoc/DartDoc
   - Developer reviews accuracy

**Time savings**: 3-5x faster than manual coding

#### 1.4.5 Quality Assurance with LLM

**Automated checks prevent bad LLM code:**
- Pre-commit hooks (format, lint, type-check)
- Pre-push hooks (tests, coverage)
- CI/CD (12 testing layers)
- SonarQube (quality gate)

**Human oversight mandatory:**
- Review all LLM-generated code
- Test thoroughly
- Never deploy without review

#### 1.4.6 LLM Best Practices

✅ **DO**:
- Provide rich context in prompts
- Iterate and refine (2-3 rounds)
- Use LLM for boilerplate, humans for business logic
- Generate tests with every function
- Review and understand generated code

❌ **DON'T**:
- Blindly accept LLM output
- Skip testing generated code
- Use for critical security logic without review
- Forget to validate against standards
- Deploy without human review

---

### 1.6 Key Decisions

| Decision | Rationale |
|----------|-----------|
| **100% LLM-assisted development (MANDATORY)** | No external funding = need 3-5x speed. LLM tools cost R$10-20/month, save 20-40 hours/week. Configuration files mandatory: `.github/copilot-instructions.md`, `.vscode/settings.json`, `.cursor/config.json` |
| **100% LOCAL development first** | Zero cloud costs during development (R$0/month). Deploy only when MVP is 100% complete and tested. Use Docker for all services (PostgreSQL, Redis, MinIO, Mailpit) |
| **All code/database names in ENGLISH** | International standards, no special characters, easier for LLM code generation, future scalability |
| **Free tier 100% functional** | Differentiate from Fishbrain's aggressive paywall, faster user growth, commission-based revenue model |
| **Gamification OPTIONAL** | User chooses to enable competitive mode (default OFF), respects casual anglers, reduces fatigue |
| **7-layer anti-fraud** | Trust is critical for competitions/data accuracy, multi-layered validation (EXIF, AI, community, video, automated AI) |
| **Commission-based revenue** | Aligns incentives (platform grows when businesses grow), 51% from bookings, 38% from subscriptions, 11% from ads. **Transactional marketplace deferred to Phase 2** (MVP = catalog only) |
| **Rate Limiting** | Protect against abuse, control external API costs (Mapbox, Google), prevent scraping, DDoS mitigation |
| **Feature Flags** | Deploy features gradually, A/B test new features, instant kill switch for problematic features |
| **APM Integration** | Detect performance issues BEFORE users complain, optimize slow queries proactively, reduce MTTR (use Grafana+Prometheus self-hosted for zero cost) |
| **MCP for DevOps** | Accelerate LLM troubleshooting 60%, natural language infrastructure management, essential for AI agents |
| **Hybrid catch model** | Fishing trips (container) + individual catches = flexibility for users to post grouped or standalone |
| **PostgreSQL + PostGIS** | Geospatial queries native, JSONB flexibility, partitioning for scalability, ACID compliance |
| **Flutter** | Single codebase for iOS/Android/Web, native performance, excellent UI toolkit, strong community |
| **NestJS** | TypeScript-first, modular architecture, dependency injection, testability, scalability |

---

## 2. Code Standards

### 2.1 Naming Conventions (CRITICAL)

**ENGLISH ONLY** for all code, database, APIs, files:

- ✅ `user_id`, `fishing_trip`, `catches`, `createCatch()`, `FishSpecies`
- ❌ `usuario_id`, `pescaria`, `capturas`, `criarCaptura()`, `EspeciePeixe`

**Portuguese ONLY** in user-facing strings via i18n files:

```dart
// ✅ CORRECT
Text('auth.login_button'.tr()) // Translated to "Entrar" in pt-BR

// ❌ WRONG
Text('Entrar') // Hardcoded Portuguese
```

#### Backend (TypeScript/NestJS)

- **Files**: `kebab-case` (`user.service.ts`, `fishing-trip.controller.ts`)
- **Classes**: `PascalCase` (`UserService`, `FishingTripController`)
- **Functions/Methods**: `camelCase` (`createCatch()`, `validateFraudScore()`)
- **Constants**: `SCREAMING_SNAKE_CASE` (`MAX_PHOTO_SIZE`, `FRAUD_SCORE_THRESHOLD`)
- **Interfaces**: `PascalCase` with `I` prefix (`IUser`, `ICatchResponse`)
- **Enums**: `PascalCase` (`UserType`, `ValidationStatus`)
- **Modules**: `PascalCase` (`AuthModule`, `CatchModule`)

#### Frontend (Dart/Flutter)

- **Files**: `snake_case` (`user_service.dart`, `catch_card.dart`)
- **Classes**: `PascalCase` (`UserService`, `CatchCard`)
- **Functions/Methods**: `camelCase` (`createCatch()`, `validateInput()`)
- **Variables**: `camelCase` (`userName`, `catchId`)
- **Constants**: `lowerCamelCase` (`maxPhotoSize`, `fraudScoreThreshold`)
- **Private**: prefix with `_` (`_privateMethod()`, `_internalState`)

#### Database (PostgreSQL)

- **Tables**: `snake_case`, plural (`users`, `fishing_trips`, `catches`)
- **Columns**: `snake_case` (`user_id`, `location_geo`, `created_at`)
- **Indexes**: `idx_<table>_<column>` (`idx_users_email`, `idx_catches_fishing_trip_id`)
- **Foreign Keys**: `fk_<table>_<referenced_table>` (`fk_catches_users`)
- **Constraints**: `chk_<table>_<condition>` (`chk_users_email_format`)

---

### 2.2 Git Workflow

#### Branch Strategy

- **main**: Production-ready code (protected, requires PR + CI pass)
- **develop**: Integration branch for features
- **feature/**: New features (`feature/auth-login`, `feature/catch-upload`)
- **bugfix/**: Bug fixes (`bugfix/map-crash`, `bugfix/booking-date`)
- **hotfix/**: Emergency production fixes (branch from main, merge to main + develop)

#### Commit Messages (Semantic Commits)

```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

**Types**:
- `feat`: New feature (`feat(auth): add Google OAuth login`)
- `fix`: Bug fix (`fix(map): resolve marker clustering crash`)
- `docs`: Documentation only (`docs: update README with setup instructions`)
- `style`: Code style (formatting, missing semicolons, no code change)
- `refactor`: Code refactor (no functional change)
- `test`: Adding tests (`test(catch): add unit tests for validation`)
- `chore`: Build process, dependencies (`chore: upgrade NestJS to v10.3`)

**Examples**:
```bash
git commit -m "feat(catch): add photo upload with EXIF extraction"
git commit -m "fix(booking): prevent double-booking on same date"
git commit -m "docs: add database schema diagram to 03-database-design.md"
git commit -m "test(fraud): add integration tests for 7-layer validation"
git commit -m "refactor(user): extract profile validation to separate service"
```

#### Pull Request Template

```markdown
## Description
Brief description of changes

## Related Issue
Closes #123

## Type of Change
- [ ] New feature
- [ ] Bug fix
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] E2E automated tests pass

## Checklist
- [ ] Code follows style guidelines (ESLint/Prettier/Dart Analyzer)
- [ ] Self-reviewed code
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No new warnings/errors
- [ ] SonarQube gate passed (>80% coverage, no critical issues)
```

---

### 2.3 Code Quality Standards

#### Backend (NestJS/TypeScript)

- **Linter**: ESLint with Airbnb config
- **Formatter**: Prettier (2-space indent, single quotes, trailing commas)
- **Type Safety**: `strict: true` in tsconfig.json (no `any`, no implicit `any`)
- **Tests**: >80% coverage (Jest + Supertest)
- **Documentation**: JSDoc for public APIs

**Example**:
```typescript
/**
 * Creates a new catch record with fraud validation
 * @param userId - UUID of the user creating the catch
 * @param data - Catch details (species, weight, location, photos)
 * @returns Catch entity with validation status
 * @throws BadRequestException if validation fails
 */
async createCatch(userId: string, data: CreateCatchDto): Promise<Catch> {
  // Implementation
}
```

#### Frontend (Flutter/Dart)

- **Linter**: `flutter_lints` package
- **Formatter**: `dart format` (2-space indent)
- **Architecture**: Clean Architecture (Presentation → Domain → Data)
- **State Management**: Riverpod 2.0+
- **Tests**: Widget tests + integration tests
- **Null Safety**: Enabled (Dart 3.0+)

**Example**:
```dart
/// Creates a new catch and uploads photos to S3
/// 
/// Throws [ValidationException] if photos exceed 10MB
/// Throws [NetworkException] if upload fails
Future<Catch> createCatch({
  required String species,
  required double weight,
  required List<File> photos,
}) async {
  // Implementation
}
```

---

### 2.4 Testing Protocol

**MANDATORY**: All tests must pass before advancing to next sprint (no exceptions).

#### Test Pyramid

```
        E2E Tests (10%)
            ↑
    Integration Tests (30%)
            ↑
      Unit Tests (60%)
```

#### Backend Tests

- **Unit Tests**: Service logic, utility functions, validators (Jest)
- **Integration Tests**: API endpoints, database queries (Supertest + Test DB)
- **E2E Tests**: Critical flows (signup → login → create catch → view feed)

**Example**:
```typescript
describe('CatchService', () => {
  describe('createCatch', () => {
    it('should create catch with EXIF validation', async () => {
      // Arrange
      const userId = 'user-123';
      const data = { species: 'tucunaré', weight: 5000, photos: [...] };
      
      // Act
      const result = await service.createCatch(userId, data);
      
      // Assert
      expect(result.validationStatus).toBe('pending');
      expect(result.fraudScore).toBeGreaterThanOrEqual(0);
    });
  });
});
```

#### Frontend Tests

- **Widget Tests**: UI components render correctly (Flutter test framework)
- **Integration Tests**: User flows (navigation, form submission)
- **Golden Tests**: Visual regression testing (screenshot comparison)

**Example**:
```dart
testWidgets('CatchCard displays species and weight', (tester) async {
  // Arrange
  final catch = Catch(species: 'Tucunaré', weight: 5.0);
  
  // Act
  await tester.pumpWidget(MaterialApp(home: CatchCard(catch: catch)));
  
  // Assert
  expect(find.text('Tucunaré'), findsOneWidget);
  expect(find.text('5.0 kg'), findsOneWidget);
});
```

---

## 3. Architecture

### 3.1 System Architecture (High-Level)

**⚠️ BOOTSTRAP MODE: FREE-FIRST Infrastructure**

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                        │
│  Flutter Mobile App (iOS/Android) + Web (Progressive Web)   │
└───────────────────────┬─────────────────────────────────────┘
                        │ HTTPS/REST API
                        ↓
┌─────────────────────────────────────────────────────────────┐
│                   APPLICATION LAYER                          │
│  AWS ECS (NestJS) → Redis (Docker self-hosted) ✅ FREE      │
│  ALB (Application Load Balancer) ✅ FREE tier eligible      │
└───────────────┬────────────────────┬────────────────────────┘
                │                    │
                ↓                    ↓
┌───────────────────────┐  ┌──────────────────────────────────┐
│     DATA LAYER        │  │      EXTERNAL SERVICES           │
│  RDS PostgreSQL +     │  │  - Firebase Auth (OAuth) ✅ FREE │
│  PostGIS ✅ FREE      │  │  - PagBank (Payment) ✅ FREE     │
│  (db.t2.micro 750h/m) │  │  - Mapbox (Maps) ✅ 50K FREE/m   │
│                       │  │  - Cloudinary AI ✅ 10K FREE/m   │
│  S3 (direct serving)  │  │  - SES Email ✅ 62K FREE/m       │
│  ✅ FREE (5GB, 20K)   │  │                                  │
│  NO CloudFront (MVP)  │  │  ❌ DEFERRED (paid services):    │
│                       │  │  - AWS Rekognition (>R$100/m)    │
└───────────────────────┘  │  - ElastiCache (use Docker)      │
                           │  - CloudFront (use S3 direct)    │
                           └──────────────────────────────────┘
```

**💰 MVP INFRASTRUCTURE COST: R$20-50/month**
- AWS RDS Free Tier: ✅ R$0 (12 months)
- AWS S3 Free Tier: ✅ R$0 (12 months, <5GB)
- AWS ECS Fargate: ~R$40/month (2 minimum tasks, 512 CPU, 1GB RAM)
- Redis self-hosted: ✅ R$0 (container in ECS)
- External APIs: ✅ R$0 (all free tiers sufficient for MVP)

**🚀 UPGRADE PATH (after validation + revenue):**
- CloudFront CDN: +R$150/month (only if >10K DAU)
- ElastiCache: +R$200/month (only if >50K MAU)
- Rekognition: +R$100/month (only if >10K catches/month)
- RDS upgrade: +R$350/month (only if performance issues)

### 3.2 Backend Architecture (NestJS Modules)

```
src/
├── main.ts                   # Entry point
├── app.module.ts             # Root module
├── config/                   # Configuration (env, typeorm)
├── common/                   # Shared utilities
│   ├── decorators/           # Custom decorators (@CurrentUser)
│   ├── filters/              # Exception filters
│   ├── guards/               # Auth guards (JWT)
│   ├── interceptors/         # Logging, transform response
│   └── pipes/                # Validation pipes
├── auth/                     # Authentication module
│   ├── auth.controller.ts
│   ├── auth.service.ts
│   ├── strategies/           # Passport strategies (JWT, OAuth)
│   └── guards/               # AuthGuard
├── users/                    # User management
│   ├── users.controller.ts
│   ├── users.service.ts
│   ├── entities/             # User entity
│   └── dto/                  # Create/Update DTOs
├── catches/                  # Catch logging
│   ├── catches.controller.ts
│   ├── catches.service.ts
│   ├── entities/             # Catch entity
│   └── dto/
├── fishing-trips/            # Trip management
├── fishing-spots/            # Pesqueiro listings
├── marketplace/              # Tackle shop marketplace
├── competitions/             # Tournaments
├── fraud/                    # Anti-fraud validation (7 layers)
│   ├── fraud.service.ts
│   ├── layers/               # Each layer (EXIF, AI, consistency, etc.)
│   └── validators/
├── bookings/                 # Reservation system
├── notifications/            # Push notifications
├── uploads/                  # S3 file upload
└── database/
    └── migrations/           # TypeORM migrations
```

### 3.3 Frontend Architecture (Flutter Clean Architecture)

```
lib/
├── main.dart                 # Entry point
├── app.dart                  # MaterialApp setup
├── core/                     # Shared utilities
│   ├── constants/            # API URLs, colors, sizes
│   ├── theme/                # App theme (light/dark)
│   ├── utils/                # Helpers (date formatter, validators)
│   └── error/                # Error handling
├── features/                 # Feature modules
│   ├── auth/
│   │   ├── presentation/     # UI (screens, widgets)
│   │   │   ├── pages/        # LoginPage, SignupPage
│   │   │   ├── widgets/      # LoginForm, OAuthButtons
│   │   │   └── providers/    # Riverpod state providers
│   │   ├── domain/           # Business logic
│   │   │   ├── entities/     # User entity
│   │   │   ├── repositories/ # Abstract repository interface
│   │   │   └── usecases/     # LoginUseCase, SignupUseCase
│   │   └── data/             # Data sources
│   │       ├── models/       # UserModel (JSON serialization)
│   │       ├── datasources/  # RemoteDataSource (API calls)
│   │       └── repositories/ # Repository implementation
│   ├── catch/
│   ├── feed/
│   ├── map/
│   ├── profile/
│   └── ...
└── shared/                   # Shared widgets
    ├── widgets/              # CustomButton, LoadingSpinner
    └── services/             # API client, storage
```

### 3.4 Smart Features & ML Roadmap (Progressive Enhancement)

**Philosophy**: Start simple (SQL-based), add ML progressively as user base grows. Avoid premature complexity.

**Critical Context**: LLMs can generate complex ML code, but simple SQL often outperforms heavy models in early stages. Prioritize **data quality** over **algorithm complexity**.

#### Phase 1: MVP (Months 1-6) - SQL-Based Intelligence

**No ML required**. Use PostgreSQL's powerful query capabilities.

**Feature 1: Smart Pesqueiro Recommendations**
```sql
-- Recommend pesqueiros based on user history + proximity
SELECT 
  p.id, 
  p.name, 
  p.rating,
  p.distance_km,
  COUNT(c.id) as similar_users_catches,
  AVG(c.weight) as avg_catch_weight
FROM pesqueiros p
LEFT JOIN catches c ON c.pesqueiro_id = p.id
LEFT JOIN users u ON c.user_id = u.id
WHERE 
  -- Proximity: Within 50km
  ST_DWithin(p.location, user_location::geometry, 50000)
  
  -- Similar users: Same favorite species
  AND u.favorite_species IN (SELECT favorite_species FROM users WHERE id = current_user_id)
  
  -- Active: Recent catches (last 30 days)
  AND c.created_at > NOW() - INTERVAL '30 days'
  
GROUP BY p.id
ORDER BY 
  (p.rating * 0.4) +                        -- 40% weight on rating
  (similar_users_catches * 0.3) +           -- 30% weight on social proof
  (1 / (p.distance_km + 1) * 0.3)           -- 30% weight on proximity
DESC
LIMIT 10;
```

**Feature 2: Best Time to Fish (Simple Aggregation)**
```sql
-- Analyze catch patterns by hour/day/month
SELECT 
  EXTRACT(HOUR FROM caught_at) as hour,
  COUNT(*) as num_catches,
  AVG(weight) as avg_weight,
  ARRAY_AGG(DISTINCT species ORDER BY COUNT(*) DESC) as top_species
FROM catches
WHERE pesqueiro_id = $1
  AND caught_at > NOW() - INTERVAL '90 days'
GROUP BY hour
ORDER BY num_catches DESC;
```
→ Display: "Best time to fish here: 6-9 AM (37 catches, avg 3.2kg)"

**Feature 3: Species Prediction by Location**
```sql
-- What species are commonly caught here?
SELECT 
  species,
  COUNT(*) as catches_30d,
  AVG(weight) as avg_weight,
  ROUND((COUNT(*)::DECIMAL / SUM(COUNT(*)) OVER ()) * 100, 1) as probability_percent
FROM catches
WHERE ST_DWithin(location, target_location, 5000)  -- Within 5km
  AND caught_at > NOW() - INTERVAL '30 days'
GROUP BY species
ORDER BY catches_30d DESC
LIMIT 5;
```
→ Display: "80% chance of Tucunaré, 15% Traíra, 5% Tilápia"

**Cost**: R$0 (native PostgreSQL + AWS RDS Free Tier por 12 meses)

---

#### Phase 2: Post-MVPPython + scikit-learn)

**When**: 10K+ users, 50K+ catches, patterns emerge.

**Feature 4: Personalized Feed Ranking**

Replace chronological feed with relevance-based ranking.

```python
# backend-ml/feed_ranker.py (FastAPI microservice)
from sklearn.ensemble import RandomForestClassifier
import pandas as pd

def rank_feed_posts(user_id: str, posts: list[dict]) -> list[dict]:
    """
    Rank feed posts by predicted engagement (likes/comments probability).
    
    Features:
    - User similarity (cosine similarity of favorite species)
    - Post recency (exponential decay)
    - Catch attributes (weight, rarity, photo quality)
    - Social signals (author's follower count, past engagement)
    """
    
    # Load pre-trained model (retrain weekly)
    model = joblib.load('models/feed_ranker_v1.pkl')
    
    # Extract features
    features = []
    for post in posts:
        features.append([
            calculate_user_similarity(user_id, post['author_id']),
            (datetime.now() - post['created_at']).seconds / 3600,  # Hours ago
            post['catch_weight'],
            post['species_rarity_score'],
            post['photo_quality_score'],  # From Cloudinary AI
            post['author_follower_count'],
            post['author_avg_engagement'],
        ])
    
    # Predict engagement probability
    scores = model.predict_proba(features)[:, 1]  # Probability of engagement
    
    # Sort posts by score
    ranked_posts = sorted(zip(posts, scores), key=lambda x: x[1], reverse=True)
    return [post for post, score in ranked_posts]
```

**Training Data**: User interactions (likes, comments, profile visits) on feed posts.

**Retrain**: Weekly (Saturday 3 AM, automated CI/CD job).

**A/B Test**: 50% users see algorithmic feed, 50% chronological. Measure session duration, DAU/MAU retention.

**Feature 5: Catch Weight Anomaly Detection**

Flag suspiciously large catches for automated AI review (Layer 7 fraud).

```python
from sklearn.ensemble import IsolationForest

def detect_anomalous_catches(species: str, weight: float, location: tuple) -> dict:
    """
    Return fraud probability 0-100 based on species/location norms.
    """
    
    # Load historical data (last 12 months)
    df = pd.read_sql(f"""
        SELECT weight, latitude, longitude 
        FROM catches 
        WHERE species = '{species}' 
          AND validation_status = 'verified'
          AND caught_at > NOW() - INTERVAL '12 months'
    """, db_conn)
    
    # Train Isolation Forest (unsupervised anomaly detection)
    model = IsolationForest(contamination=0.05)  # Expect 5% anomalies
    model.fit(df[['weight', 'latitude', 'longitude']])
    
    # Predict anomaly score
    anomaly_score = model.decision_function([[weight, location[0], location[1]]])[0]
    fraud_probability = int((1 - anomaly_score) * 100)  # Higher = more anomalous
    
    # Context for AI review
    percentile = (df['weight'] < weight).mean() * 100
    
    return {
        'fraud_probability': fraud_probability,
        'percentile': percentile,  # "This catch is top 2% heaviest for this species"
        'recommendation': 'automated_ai_review' if fraud_probability > 80 else 'auto_approve'
    }
```

**Integration**: Add as Layer 8 fraud validation (after existing 7 layers).

**Feature 6: Smart Notifications (When to Notify)**

Don't spam users. Predict when they're most likely to open app.

```python
def predict_best_notification_time(user_id: str) -> int:
    """
    Return best hour (0-23) to send push notification based on historical opens.
    """
    
    # Analyze user's app open times (last 30 days)
    opens = pd.read_sql(f"""
        SELECT EXTRACT(HOUR FROM created_at) as hour, COUNT(*) as opens
        FROM app_sessions
        WHERE user_id = '{user_id}'
          AND created_at > NOW() - INTERVAL '30 days'
        GROUP BY hour
    """, db_conn)
    
    # Fallback: If no data, use population average
    if opens.empty:
        return 19  # 7 PM (most active hour globally)
    
    # Return hour with most opens
    return opens.loc[opens['opens'].idxmax()]['hour']
```

**Usage**: Schedule push notifications (new follower, catch liked, competition starting) at user's preferred time.

**Cost**: R$0 - Python/FastAPI + scikit-learn (FREE), AWS Lambda Free Tier: 1M requests/month FREE permanently

---

#### Phase 3: Year 2+ (TensorFlow + AWS SageMaker)

**When**: 100K+ users, 1M+ catches, complex patterns.

**Feature 7: Fish Species Recognition (Computer Vision)**

Auto-identify species from photo (skip manual selection).

```python
import tensorflow as tf

def identify_species_from_photo(image_bytes: bytes) -> dict:
    """
    Predict species with confidence score.
    Model trained on 50K+ labeled catch photos.
    """
    
    # Load pre-trained model (MobileNetV3 transfer learning)
    model = tf.keras.models.load_model('models/species_classifier_v1.h5')
    
    # Preprocess image
    img = tf.image.decode_jpeg(image_bytes)
    img = tf.image.resize(img, [224, 224])
    img = tf.expand_dims(img, 0)
    img = tf.keras.applications.mobilenet_v3.preprocess_input(img)
    
    # Predict
    predictions = model.predict(img)
    top_5 = tf.nn.top_k(predictions, k=5)
    
    return {
        'species': SPECIES_LABELS[top_5.indices[0][0]],
        'confidence': float(top_5.values[0][0]),
        'alternatives': [
            {'species': SPECIES_LABELS[i], 'confidence': float(c)}
            for i, c in zip(top_5.indices[0][1:], top_5.values[0][1:])
        ]
    }
```

**Training**: Transfer learning from ImageNet → Fine-tune on Pescaria dataset.

**Dataset**: 50K+ labeled catches (crowdsource labels: "Is this a Tucunaré? Yes/No").

**AWS SageMaker**: Managed training ($2/hour GPU), inference ($0.05/1K requests).

**User Experience**:
1. User uploads photo → Species auto-detected ("Tucunaré Azul, 92% confidence")
2. User confirms or corrects → Label added to training dataset
3. Model retrains monthly with new data

**Feature 8: Catch Size Estimation from Photo**

No ruler? AI estimates fish length/weight from photo (hand for scale).

```python
def estimate_catch_size(image_bytes: bytes) -> dict:
    """
    Estimate fish length (cm) and weight (kg) using computer vision.
    Requires hand or known object in photo for scale reference.
    """
    
    # Detect fish + hand in image
    detections = object_detector.detect(image_bytes)
    fish_bbox = next((d for d in detections if d['class'] == 'fish'), None)
    hand_bbox = next((d for d in detections if d['class'] == 'hand'), None)
    
    if not fish_bbox or not hand_bbox:
        return {'error': 'Cannot detect fish or hand for scale'}
    
    # Calculate fish-to-hand ratio (average hand is 19cm)
    fish_length_px = fish_bbox['width']
    hand_length_px = hand_bbox['width']
    fish_length_cm = (fish_length_px / hand_length_px) * 19
    
    # Species-specific length-to-weight formula (allometric scaling)
    species = identify_species_from_photo(image_bytes)['species']
    weight_kg = SPECIES_FORMULAS[species](fish_length_cm)
    
    return {
        'length_cm': round(fish_length_cm, 1),
        'weight_kg': round(weight_kg, 2),
        'confidence': 0.75,  # Computer vision estimates have ±25% error
        'disclaimer': 'Estimate only. Weigh fish for accurate measurements.'
    }
```

**Cost**: R$250/month (US$50) - AWS SageMaker inference. **ONLY AFTER R$100K revenue + >10K estimates/month**.

**Feature 9: Weather-Based Fishing Predictions**

"Best day to fish this week: Saturday (overcast, 24°C)".

```python
def predict_best_fishing_days(pesqueiro_id: str, days_ahead: int = 7) -> list[dict]:
    """
    Analyze weather forecast + historical catch data to predict best days.
    """
    
    # Get weather forecast (OpenWeatherMap API - FREE tier)
    weather = get_weather_forecast(pesqueiro_id, days_ahead)
    
    # Load historical data: Catches vs Weather
    df = pd.read_sql(f"""
        SELECT 
            DATE(caught_at) as date,
            COUNT(*) as num_catches,
            AVG(weight) as avg_weight,
            (SELECT temp FROM weather_history WHERE date = DATE(caught_at)) as temp,
            (SELECT condition FROM weather_history WHERE date = DATE(caught_at)) as condition
        FROM catches
        WHERE pesqueiro_id = '{pesqueiro_id}'
          AND caught_at > NOW() - INTERVAL '365 days'
        GROUP BY date
    """, db_conn)
    
    # Train model: Weather → Catch Quality
    model = RandomForestRegressor()
    X = df[['temp', 'condition_encoded']]
    y = df['num_catches'] * df['avg_weight']  # Quality score
    model.fit(X, y)
    
    # Predict for next 7 days
    predictions = []
    for day in weather:
        quality_score = model.predict([[day['temp'], encode_condition(day['condition'])]])[0]
        predictions.append({
            'date': day['date'],
            'quality_score': quality_score,
            'weather': day['condition'],
            'temp': day['temp'],
            'recommendation': 'Excellent' if quality_score > 75 else 'Good' if quality_score > 50 else 'Fair'
        })
    
    return sorted(predictions, key=lambda x: x['quality_score'], reverse=True)
```

**Cost**: R$0 - OpenWeatherMap FREE tier (1K calls/day sufficient for MVP), AWS Lambda FREE tier permanent.

---

#### ML Infrastructure (Custo Zero com Free Tiers)

**Training Pipeline** (Weekly Retraining):
```yaml
# .github/workflows/ml-train.yml
name: ML Model Training

on:
  schedule:
    - cron: '0 3 * * SAT'  # Saturday 3 AM

jobs:
  train-feed-ranker:
    runs-on: ubuntu-latest
    steps:
      - name: Export training data
        run: |
          psql $DATABASE_URL -c "COPY (
            SELECT user_id, post_id, engaged, features...
            FROM feed_interactions
            WHERE created_at > NOW() - INTERVAL '90 days'
          ) TO STDOUT CSV" > training_data.csv
      
      - name: Train model
        run: |
          python ml/train_feed_ranker.py training_data.csv
          # Output: models/feed_ranker_v$(date +%Y%m%d).pkl
      
      - name: Validate model (A/B test in staging)
        run: |
          python ml/validate_model.py --metric=engagement_rate --threshold=1.1
          # Require 10% improvement over current model
      
      - name: Deploy to production
        if: success()
        run: |
          aws s3 cp models/feed_ranker_v*.pkl s3://pescaria-ml-models/feed_ranker_latest.pkl
          kubectl rollout restart deployment/ml-api  # Load new model
```

**Monitoring**: Track model performance (engagement rate, prediction accuracy) in Grafana.

**Rollback**: If new model performs worse → rollback to previous version.

---

**Summary**:
- **Phase 1 (MVP)**: SQL-based intelligence (R$0) - Sufficient for 10K users, AWS Free Tier
- **Phase 2 (Post-MVP)**: Python + scikit-learn (R$0 with permanent Lambda Free Tier) - Personalization, fraud detection
- **Phase 3 (Year 2+ with revenue)**: TensorFlow + SageMaker (R$250-500/month) - **ONLY AFTER R$100K total revenue**

**⚠️ BOOTSTRAP CONSTRAINT:** Phases 1 & 2 use **100% free resources**. Phase 3 requires solid financial validation.

**Critical Principle**: Don't build ML until you have data. Start simple, iterate based on usage patterns.

---

## 4. Anti-Fraud System (7 Layers)

**Goal**: Ensure catch data is trustworthy for competitions, statistics, and community trust.

### Layer 1: EXIF Validation
- **Check**: GPS coordinates in photo EXIF match reported location (±5km tolerance)
- **Check**: Photo timestamp within 7 days of catch date
- **Tool**: `exifr` npm package (backend) or EXIF parser
- **Score Impact**: 20% of fraud score

### Layer 2: AI Image Analysis
- **Check**: Cloudinary AI detects fish in photo
- **Check**: Species matches (if AI can identify)
- **Check**: Size estimation vs reported weight (within 20% margin)
- **Check**: Environment (water vs fake background)
- **Tool**: Cloudinary AI + AWS Rekognition
- **Score Impact**: 30% of fraud score

### Layer 3: Consistency Checks
- **Check**: Weight × length ratio vs species average (flag outliers >2 std deviations)
- **Check**: Species available in reported location (e.g., no saltwater fish in freshwater pesqueiro)
- **Check**: Catch date/time plausible (not future date)
- **Tool**: PostgreSQL queries against historical data
- **Score Impact**: 15% of fraud score

### Layer 4: Behavioral Analysis
- **Check**: User pattern (flags users with >80% "record catches")
- **Check**: Frequency (flags 10+ catches in 1 day as suspicious)
- **Check**: Reputation score (new users with low reputation get extra scrutiny)
- **Tool**: Custom algorithm
- **Score Impact**: 15% of fraud score

### Layer 5: Community Validation
- **Check**: Community reports (3+ reports trigger automated escalation)
- **Check**: Upvotes/downvotes on catch validity (optional feature)
- **Tool**: UI for reporting, automated AI-powered review dashboard
- **Score Impact**: 10% of fraud score

### Layer 6: Video Proof (Competitions Only)
- **Check**: 30-60s video shows fish + measurement + release
- **Check**: Video timestamp matches catch date
- **Check**: Video geolocation (if available)
- **Tool**: AI video analysis (AWS Rekognition Video) + automated validation
- **Score Impact**: Required for competition eligibility

### Layer 7: Automated AI Review
- **Check**: AI system analyzes flagged catches (fraud score >70) using all available data
- **Check**: Deepfake detection, photo manipulation detection, reverse image search
- **Tool**: Automated dashboard with AI confidence scores, human escalation only if confidence <80%
- **Decision**: Auto-Approve / Auto-Reject / Escalate to Admin (rare)

**Validation Status**:
- ✅ **Validated**: Passed automatic checks (Layers 1-5), fraud score <30
- ✓ **Verified**: Passed automatic checks + AI review, fraud score <50
- 🏆 **Competition-Certified**: Passed ALL 7 layers including video proof

**Penalties**:
1. **First offense**: Warning + catch removed
2. **Second offense**: 30-day competitive mode ban
3. **Third offense**: Permanent competitive mode ban
4. **Severe fraud** (deepfakes, stolen photos): Permanent platform ban + report to competition sponsors

---

## 5. Business Model

### 5.1 Revenue Streams

| Stream | % of Revenue | Details |
|--------|-------------|---------|
| **Bookings** | 51% | 12% commission on pesqueiro reservations (R$18 per R$150 booking) |
| **B2B Subscriptions** | 25% | R$199/month for pesqueiros/shops (premium features) |
| **User Premium** | 13% | R$19.90/month for anglers (advanced stats, heatmaps, unlimited predictions) |
| **Ads** | 11% | Non-intrusive sponsored posts (R$5-10 CPM) |

**Note**: Integrated marketplace (purchase/payment/shipping) moved to Phase 2 (post-MVP). MVP includes product catalog only (shops list products, users contact directly via WhatsApp/phone).

### 5.2 Free Tier vs Premium

| Feature | Free Tier | Premium (R$19.90/month) |
|---------|-----------|------------------------|
| **Catch Logging** | ✅ Unlimited | ✅ Unlimited |
| **Feed** | ✅ Full access | ✅ Full access |
| **Map** | ✅ Full map | ✅ Full map + heatmaps |
| **Stats** | ✅ Last 90 days | ✅ Lifetime stats |
| **Predictions** | ✅ 3/week | ✅ Unlimited |
| **Competition Rankings** | ✅ Full access | ✅ Full access |
| **Booking** | ✅ Unlimited | ✅ Priority support |
| **Product Catalog** | ✅ Browse/Contact | ✅ Browse/Contact |

**Key Point**: Free tier is **100% functional** (no crippled features like Fishbrain). Premium adds convenience, not necessity.

**Note**: Marketplace is catalog-only in MVP (users contact shops directly). Integrated purchase/payment system added in Phase 2.

---

## 6. Compliance

### 6.1 LGPD (Brazilian GDPR)

**Requirements**:
- ✅ Explicit consent for data processing (checkbox on signup)
- ✅ Right to data export (JSON format)
- ✅ Right to deletion (30-day soft delete, then purge)
- ✅ DPO (Data Protection Officer) designated (founder/developer assumes legal role)
- ✅ Privacy Policy + Terms of Service in Portuguese
- ✅ Cookie consent (if using web analytics)

**Implementation**:
- User can request data export via settings (generates JSON in 24h, emailed via SES)
- User can delete account via settings (30-day grace period, then permanent)
- All user actions logged for audit (LGPD Article 37)

### 6.2 Competition Law (Law 5.768/1971)

**Requirements for Legal Competitions**:
- ✅ **Skill-based** (not lottery/chance)
- ✅ **No entry fee** (free to participate)
- ✅ **Voucher prizes only** (not cash)
- ✅ **18+ age requirement** (legal adult)
- ✅ **Public rules** (displayed before entry)
- ✅ **No SECAP authorization needed** (because skill-based, not raffle)

**Implementation**:
- Competition form enforces R$0 entry fee
- Prize form allows only "voucher" type (blocks cash)
- Age gate: users must confirm 18+ to enter
- Rules displayed prominently on competition page

---

## 7. Security

### 7.1 Authentication

- **JWT Tokens**: RS256 signing (public/private key pair)
- **Access Token**: 15-minute expiry
- **Refresh Token**: 7-day expiry, stored in DB (revocable)
- **OAuth Providers**: Google, Apple, Instagram (Firebase Auth)
- **Password Requirements**: 8+ chars, uppercase, number, special char
- **Brute Force Protection**: Rate limiting (5 failed attempts = 15-minute lockout)

### 7.2 Data Encryption

- **At Rest**: AES-256 (AWS RDS encryption, S3 encryption)
- **In Transit**: TLS 1.3 (HTTPS only, HSTS enabled)
- **Passwords**: bcrypt with salt (cost factor 12)
- **Sensitive Data**: PII encrypted in DB (email, phone, CNPJ)

### 7.3 API Security

- **Rate Limiting**: 100 requests/minute per IP (public endpoints), 1000 requests/minute (authenticated)
- **CORS**: Whitelist mobile app + web domains only
- **CSRF Protection**: Disabled (JWT in header, no cookies)
- **SQL Injection**: Prevented (TypeORM parameterized queries)
- **XSS**: Prevented (input sanitization, Content Security Policy)

---

## 8. Performance Targets

### 8.1 Mobile App

- **Cold Start**: <3s (Samsung A53, 4G)
- **Feed Load**: <2s initial 20 posts
- **Infinite Scroll**: <1s next page
- **Photo Upload**: <10s (5MB photo, 4G)
- **Map Render**: <1.5s (1000 markers visible)

### 8.2 Backend API

- **p50 Latency**: <200ms
- **p99 Latency**: <500ms
- **Throughput**: 10K requests/second
- **Database Connections**: 100 max concurrent (RDS t3.large)

### 8.3 Infrastructure

- **Uptime**: 99.9% (8.76 hours downtime/year max)
- **RTO (Recovery Time Objective)**: <4 hours
- **RPO (Recovery Point Objective)**: <1 hour (max 1 hour data loss)

---

## 9. Deployment

### 9.1 Environments

- **Development**: Local (Docker Compose)
- **Staging**: AWS ECS (staging.pescaria.app)
- **Production**: AWS ECS (api.pescaria.app)

### 9.2 CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/deploy-backend.yml
name: Deploy Backend

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run tests
        run: npm test
      - name: SonarQube Scan
        run: sonar-scanner

  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - name: Build Docker image
        run: docker build -t pescaria-backend .
      - name: Push to ECR
        run: |
          aws ecr get-login-password | docker login ...
          docker push pescaria-backend:latest
      - name: Deploy to ECS
        run: aws ecs update-service ...
```

### 9.3 Rollback Strategy

- **Blue/Green Deployment**: ECS deploys new version alongside old, switches traffic only if health checks pass
- **Rollback**: One-click revert in AWS ECS (redeploys previous task definition)
- **Database Migrations**: Reversible (TypeORM `migration:revert` command)

---

## 10. Monitoring and Alerting

### 10.1 Tools

- **Infrastructure**: AWS CloudWatch (CPU, memory, disk, network)
- **Application**: Sentry (backend errors), Firebase Crashlytics (mobile crashes)
- **Logs**: CloudWatch Logs + centralized logging (Loggly or Datadog)
- **Uptime**: UptimeRobot (pings API every 5 minutes)
- **Alerts**: PagerDuty (on-call rotation, escalation)

### 10.2 Alert Thresholds

| Metric | Warning | Critical |
|--------|---------|----------|
| **API Error Rate** | >1% | >5% |
| **API p99 Latency** | >500ms | >1000ms |
| **Database CPU** | >70% | >90% |
| **Database Connections** | >80 | >95 |
| **S3 Upload Failures** | >5% | >10% |
| **Mobile Crash Rate** | >1% | >3% |

---

## 11. Complete Test Automation Strategy

**CRITICAL FOR LLMs**: Tests run AUTOMATICALLY at multiple points. LLM does NOT need to ask to run tests manually. System validates quality 24/7 without human or LLM intervention.

### 11.1 Test Automation Layers (Zero Manual Intervention)

#### Layer 1: Pre-Commit Hooks (Every Local Commit)

**Trigger**: Before EVERY commit (local)  
**Duration**: 5-30 seconds  
**Tool**: Husky + lint-staged  
**Action if fails**: BLOCKS commit until fixed

```bash
# .husky/pre-commit (configured in Sprint 0)
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"

# Auto-format and lint staged files
npx lint-staged

# Type check (TypeScript)
npm run type-check

# Unit tests for changed files only (fast)
npm run test:changed

# Validate no TODO/FIXME in staged files
git diff --cached --name-only | xargs grep -l 'TODO\|FIXME' && echo "Remove TODO/FIXME before commit" && exit 1
```

**Ensures**:
- ✅ Code formatted (Prettier)
- ✅ No linting errors (ESLint)
- ✅ No type errors (TypeScript)
- ✅ Unit tests of changed files passing
- ✅ No TODO/FIXME forgotten

**LLM does NOT need**: To ask to format code, run linter, or run unit tests. **Runs AUTOMATICALLY**.

---

#### Layer 2: Pre-Push Hooks (Every Local Push)

**Trigger**: Before EVERY push (local)  
**Duration**: 1-3 minutes  
**Tool**: Husky  
**Action if fails**: BLOCKS push until fixed

```bash
# .husky/pre-push (configured in Sprint 0)
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"

echo "🔍 Running pre-push checks..."

# Full unit test suite (not just changed files)
npm run test:unit || { echo "❌ Unit tests failed"; exit 1; }

# Integration tests (critical paths)
npm run test:integration || { echo "❌ Integration tests failed"; exit 1; }

# Check test coverage (must be ≥80%)
npm run test:coverage || { echo "❌ Coverage below 80%"; exit 1; }

# Mutation testing (sample 10% of files for speed)
npm run test:mutation:sample || { echo "⚠️ Warning: Mutation kill score low"; }

# Build check (ensure no build errors)
npm run build || { echo "❌ Build failed"; exit 1; }

echo "✅ Pre-push checks passed!"
```

**Ensures**:
- ✅ ALL unit tests passing (not just changed files)
- ✅ Critical integration tests passing
- ✅ Coverage ≥80% maintained
- ✅ Build not broken
- ✅ Partial mutation testing (sample)

**LLM does NOT need**: To ask to run "all tests" before push. **Runs AUTOMATICALLY**.

---

#### Layer 3: CI on ALL Branches (Every Push)

**Trigger**: EVERY push to any branch (remote)  
**Duration**: 5-10 minutes  
**Tool**: GitHub Actions  
**Action if fails**: PR stays RED, merge blocked

```yaml
# .github/workflows/ci-all-branches.yml (configured in Sprint 0)
name: CI - All Branches

on:
  push:
    branches: ['**']  # ALL branches, not just PRs

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Run full test suite
        run: |
          npm install
          npm run test:all  # Unit + Integration + E2E
      
      - name: SonarQube scan
        run: npm run sonar:scan
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage/lcov.info
      
      - name: Dependency audit
        run: |
          npm audit --audit-level=high
          npx snyk test --severity-threshold=high
```

**Ensures**:
- ✅ Tests run even on feature branches (not just PRs)
- ✅ Coverage tracked for all branches
- ✅ Vulnerabilities detected early

**LLM does NOT need**: To ask to run CI. **Runs AUTOMATICALLY** on every push.

---

#### Layer 4: Complete CI on PRs (Every Pull Request)

**Trigger**: PR open + every new commit in PR  
**Duration**: 10-20 minutes  
**Tool**: GitHub Actions  
**Action if fails**: PR BLOCKED (cannot merge)

```yaml
# .github/workflows/ci-pr.yml (configured in Sprint 0)
name: CI - Pull Request

on:
  pull_request:
    branches: [main, develop]

jobs:
  test-suite:
    runs-on: ubuntu-latest
    steps:
      # 1. Unit + Integration + E2E (10 min)
      - run: npm run test:all
      
      # 2. SonarQube Quality Gate (2 min)
      - run: npm run sonar:scan
      # BLOCKS if coverage <80% or critical issues >0
      
      # 3. Visual Regression (3 min)
      - run: npm run test:visual
      # BLOCKS automatically if screenshots different
      
      # 4. Lighthouse CI (2 min)
      - run: npm run lighthouse
      # BLOCKS if performance <90 or a11y <95
      
      # 5. Contract Tests (1 min)
      - run: npm run test:contract
      # BLOCKS if API compatibility broken
      
      # 6. Mutation Testing (5 min - full suite)
      - run: npm run test:mutation
      # BLOCKS if kill score <70%
      
      # 7. Load Testing (3 min - baseline)
      - run: npm run test:load:baseline
      # BLOCKS if P95 >500ms
      
      # 8. Snapshot Testing (1 min)
      - run: npm run test:snapshot
      # BLOCKS if snapshots changed without update
      
      # 9. Security Scan (2 min)
      - run: |
          npm audit --audit-level=critical
          npx snyk test --severity-threshold=critical
      # BLOCKS if critical CVEs found
      
      # 10. Performance Budget (1 min)
      - run: npm run test:budget
      # BLOCKS if bundle >5MB, memory >512MB

  mobile-tests:
    runs-on: macos-latest
    steps:
      # Flutter tests + integration tests
      - run: flutter test
      - run: flutter test integration_test/
      # BLOCKS if mobile tests fail
```

**Ensures**:
- ✅ **ALL** 12 testing layers run
- ✅ **ALL** 5 quality guardrails validated
- ✅ PR **CANNOT merge** if any test fails
- ✅ **ZERO human approval** necessary (automated gates)

**LLM does NOT need**: To ask to run tests in PR. **Runs AUTOMATICALLY**.

---

#### Layer 5: Scheduled Tests (Nightly, Weekly, Monthly)

**Trigger**: Cron schedule (time-based)  
**Duration**: 30-60 minutes  
**Tool**: GitHub Actions  
**Action if fails**: Slack notification + create GitHub Issue

```yaml
# .github/workflows/scheduled-tests.yml (configured in Sprint 0)
name: Scheduled Tests

on:
  schedule:
    # Nightly build - Every day 3 AM UTC
    - cron: '0 3 * * *'
    
    # Weekly full suite - Sunday 3 AM UTC
    - cron: '0 3 * * SUN'
    
    # Monthly chaos engineering - 1st day of month, 3 AM UTC
    - cron: '0 3 1 * *'

jobs:
  nightly-build:
    if: github.event.schedule == '0 3 * * *'
    runs-on: ubuntu-latest
    steps:
      # 1. Full test suite (all 12 layers)
      - run: npm run test:all:comprehensive
      
      # 2. Deploy to staging
      - run: npm run deploy:staging
      
      # 3. Smoke tests on staging
      - run: npm run test:smoke:staging
      
      # 4. Check for flaky tests (run 3x)
      - run: npm run test:flaky:detect
      
      # 5. Performance regression check
      - run: npm run test:perf:regression
      # Compare P95 latency vs last 7 days average
      
      # 6. Dependency audit
      - run: |
          npm audit --audit-level=moderate
          npx snyk test --severity-threshold=medium
      
      # 7. Database migration dry-run
      - run: npm run migrate:dryrun
      # Ensure migrations are idempotent
  
  weekly-full-suite:
    if: github.event.schedule == '0 3 * * SUN'
    runs-on: ubuntu-latest
    steps:
      # 1. Full mutation testing (100%, not sample)
      - run: npm run test:mutation:full
      # Takes 30 min, only weekly
      
      # 2. Full UAT automation (all scenarios)
      - run: npm run test:uat:full
      # João + Carlos scenarios
      
      # 3. Load testing (heavy)
      - run: npm run test:load:heavy
      # 10K concurrent users, 1 hour soak test
      
      # 4. A/B testing results analysis
      - run: npm run abtest:analyze
      
      # 5. ML model retraining
      - run: npm run ml:retrain
      # Retrain feed ranker with last 90 days data
      
      # 6. Backup restoration test
      - run: npm run backup:test-restore
      # Verify backups can be restored
  
  monthly-chaos:
    if: github.event.schedule == '0 3 1 * *'
    runs-on: ubuntu-latest
    steps:
      # Chaos engineering (kill pods, inject latency)
      - run: npm run chaos:run
      # Verify auto-recovery works
```

**Ensures**:
- ✅ **Nightly** (daily): Full build, smoke tests, flaky detection
- ✅ **Weekly** (Sunday): Full mutation, full UAT, heavy load testing, ML retraining
- ✅ **Monthly**: Chaos engineering (resilience tests)

**LLM does NOT need**: To ask to run tests periodically. **Runs AUTOMATICALLY on schedule**.

---

#### Layer 6: Post-Deploy Validation (Every Production Deploy)

**Trigger**: After every production deploy  
**Duration**: 5 minutes (smoke) + continuous (synthetic)  
**Tool**: GitHub Actions + UptimeRobot  
**Action if fails**: Automatic rollback

```yaml
# .github/workflows/post-deploy.yml (configured in Sprint 0)
name: Post-Deploy Validation

on:
  deployment_status:
    types: [success]

jobs:
  smoke-tests:
    runs-on: ubuntu-latest
    steps:
      # Wait 2 minutes for deployment to stabilize
      - run: sleep 120
      
      # 1. Health check
      - run: |
          curl -f https://api.pescaria.app/health || exit 1
      
      # 2. Critical user flows
      - run: npm run test:smoke:production
      # Signup → Login → Create catch → View feed
      
      # 3. Performance check
      - run: npm run test:perf:production
      # P95 must be <500ms
      
      # 4. Error rate check
      - run: |
          ERROR_RATE=$(curl https://api.pescaria.app/metrics | jq '.error_rate')
          if (( $(echo "$ERROR_RATE > 0.01" | bc -l) )); then
            echo "Error rate spike detected: $ERROR_RATE"
            exit 1
          fi
      
      # If ANY test fails → AUTOMATIC ROLLBACK
      - name: Rollback on failure
        if: failure()
        run: |
          echo "Smoke tests failed. Triggering rollback..."
          kubectl rollout undo deployment/backend
          curl -X POST $SLACK_WEBHOOK -d "{'text':'🚨 Production deploy rolled back automatically'}"
```

**Synthetic Monitoring** (continuous):
```yaml
# UptimeRobot + custom script (runs every 5 minutes, 24/7)
# .github/workflows/synthetic-monitoring.yml (configured in Sprint 0)
name: Synthetic Monitoring

on:
  schedule:
    - cron: '*/5 * * * *'  # Every 5 minutes

jobs:
  synthetic-test:
    runs-on: ubuntu-latest
    steps:
      # Simulate real user flow
      - run: |
          # 1. Signup
          USER_ID=$(curl -X POST https://api.pescaria.app/auth/signup -d '{"email":"synthetic@test.com"}' | jq -r '.user_id')
          
          # 2. Login
          TOKEN=$(curl -X POST https://api.pescaria.app/auth/login -d '{"email":"synthetic@test.com"}' | jq -r '.token')
          
          # 3. Create catch
          CATCH_ID=$(curl -X POST https://api.pescaria.app/catches -H "Authorization: Bearer $TOKEN" | jq -r '.id')
          
          # 4. View feed
          curl -f https://api.pescaria.app/feed -H "Authorization: Bearer $TOKEN" || exit 1
          
          # 5. Cleanup
          curl -X DELETE https://api.pescaria.app/users/$USER_ID
      
      # Alert if 3 consecutive failures
      - name: Alert on failure
        if: failure()
        run: |
          FAILURE_COUNT=$(redis-cli incr synthetic_test_failures)
          if [ $FAILURE_COUNT -ge 3 ]; then
            curl -X POST $PAGERDUTY_WEBHOOK -d "{'message':'Synthetic monitoring failing'}"
            redis-cli del synthetic_test_failures
          fi
```

**Garante**:
- ✅ Deploy validado em 5 minutos (smoke tests)
- ✅ Rollback automático se falhar
- ✅ Monitoramento 24/7 (synthetic tests a cada 5 min)
- ✅ Alerta se 3 falhas consecutivas

**LLM does NOT need**: To ask to validate deploy. **Validates AUTOMATICALLY**.

---

### 11.2 Test Execution Summary (Zero Manual Intervention)

| **Moment** | **Tests Executed** | **Duration** | **Action if Fails** |
|-------------|----------------------|-------------|-------------------|
| **Pre-Commit** | ESLint, Prettier, TypeCheck, Unit tests (changed files) | 5-30 sec | BLOCKS commit |
| **Pre-Push** | Full unit suite, Integration tests, Coverage check, Build | 1-3 min | BLOCKS push |
| **Push (all branches)** | Full test suite, SonarQube, Audit | 5-10 min | PR stays RED |
| **Pull Request** | 12 testing layers + 5 guardrails (complete) | 10-20 min | BLOCKS merge |
| **Post-Merge** | Auto-deploy staging → Smoke tests | 5 min | Rollback if fails |
| **Post-Deploy Prod** | Smoke tests + Synthetic monitoring | 5 min + continuous | Automatic rollback |
| **Nightly (daily 3 AM)** | Full suite + Flaky detection + Perf regression | 30-60 min | GitHub Issue + Slack |
| **Weekly (Sunday 3 AM)** | Mutation full + UAT full + Load heavy + ML retrain | 60-120 min | GitHub Issue + Slack |
| **Monthly (1st, 3 AM)** | Chaos engineering (kill pods, inject latency) | 30-60 min | GitHub Issue + Slack |
| **Continuous (24/7)** | Synthetic monitoring (every 5 min) | 2 min | PagerDuty alert |

**Total Automated Validation Points**: **9 layers** of automation, **24/7/365**.

**LLM NEVER needs**:
- ❌ "Run the tests again"
- ❌ "Check if tests passed"
- ❌ "Do smoke test on staging"
- ❌ "Validate the deploy"
- ❌ "Run mutation testing"
- ❌ "Check for vulnerabilities"

**System does AUTOMATICALLY**. LLM only needs:
- ✅ Write code
- ✅ Write tests (which will run automatically)
- ✅ Do commit/push (hooks run automatically)
- ✅ Open PR (CI runs automatically)

---

## 11.3 Automated Quality Workflow (LLM Development)

### Daily Automated Checks

**Every Commit** (via Git Hooks):
- ESLint + Prettier (auto-fix)
- TypeScript type check (tsc --noEmit)
- Unit tests for changed files
- Conventional commit message validation

**Every PR** (via GitHub Actions, PR blocking):
- Full test suite (unit + integration + E2E)
- SonarQube quality gate (≥80% coverage, 0 critical issues)
- Visual regression tests (Percy or Flutter Goldens)
- Lighthouse CI (performance ≥90, a11y ≥95)
- Contract tests (Pact - API compatibility)
- Security scan (Snyk - dependency vulnerabilities)

**Merge Criteria** (ALL must pass, no human approval):
- ✅ All tests GREEN
- ✅ SonarQube gate PASS
- ✅ Visual regression no breaking changes (or approved)
- ✅ Lighthouse scores ≥90/95
- ✅ Contract tests PASS
- ✅ Security scan no critical vulnerabilities

**Deployment** (Automated):
1. Merge to `main` → Auto-deploy to staging
2. Smoke tests on staging (5 min)
3. If smoke tests PASS → Canary deploy to production (5% traffic, 10 min)
4. Monitor canary: error rate, latency, success rate
5. If healthy → Gradual rollout (25% → 50% → 100%, 10 min each)
6. If any issue detected → Automatic rollback (zero human intervention)

### 11.4 Advanced Deployment Practices (Prevent LLM Code Breaking Production)

**Critical Context**: LLM-generated code can have subtle bugs that pass tests but break in production under real load. These practices minimize risk.

**Canary Deployment (Gradual Rollout)**:
```
Deploy new version to 5% of users (10 minutes)
  ├─ Monitor: Error rate, P99 latency, success rate
  ├─ Compare to baseline: Last 24h average
  ├─ IF error rate >1% (baseline <0.5%): AUTOMATIC ROLLBACK
  ├─ IF P99 latency >500ms (baseline <200ms): AUTOMATIC ROLLBACK
  ├─ IF success rate <99% (baseline >99.5%): AUTOMATIC ROLLBACK
  └─ IF healthy: Increase to 25%

Repeat monitoring at 25%, 50%, 100%
  └─ Full production deployment only if ALL checks pass
```

**Automated Rollback Triggers**:
- Error rate spike: >1% (vs baseline <0.5%)
- Latency degradation: P99 >500ms (vs baseline <200ms)
- Success rate drop: <99% (vs baseline >99.5%)
- CPU/Memory spike: >80% sustained for 5 minutes
- Database errors: >5 connection errors/min
- External API failures: >10% timeout rate

**Synthetic Monitoring (24/7 Health Checks)**:
- Every 5 minutes: Run automated test of critical user flow (signup → login → create catch → view feed)
- Alert if synthetic test fails 3 consecutive times
- Catches issues BEFORE real users report them

**Session Replay (Opt-In, LGPD Compliant)**:
- Record user sessions (clicks, navigation, errors) for debugging
- Only for users who opt-in (LGPD consent)
- Helps debug "works in tests, broken in production" issues
- Tool: LogRocket (free tier: 1000 sessions/month) or self-hosted (Highlight.io)
- **Critical for LLMs**: See EXACTLY what user did when bug occurred

**Chaos Engineering (Monthly)**:
- Randomly kill 10% of backend pods → verify auto-recovery
- Inject 500ms latency → verify timeout handling
- Simulate database connection loss → verify retry logic
- **Purpose**: Validate that LLM-generated error handling actually works under stress

**Feature Flags (Kill Switch)**:
- All new features behind flags (can toggle ON/OFF without deploy)
- If new feature causes issues → instant disable via Unleash dashboard
- Gradual rollout: 5% → 25% → 100% users
- **Critical for LLMs**: New AI-generated code can be disabled instantly if bugs found

### 11.5 Observability Avançada (Debug LLM-Generated Code in Production)

**Critical Context**: LLMs can generate code that works in tests but breaks in production with real data. Maximum observability allows quick debugging of production bugs without needing to reproduce locally.

**Logs Estruturados (JSON)**:
```typescript
// ❌ BAD (string logs - hard to query)
console.log('User João logged in from São Paulo');

// ✅ GOOD (structured JSON - queryable)
logger.info('user_login', {
  user_id: 'user_123',
  username: 'João',
  location: 'São Paulo',
  ip_address: '191.36.8.100',
  user_agent: 'Pescaria App/1.0 (Android 14)',
  login_method: 'google_oauth',
  duration_ms: 234,
  timestamp: '2026-02-12T15:23:45.123Z'
});
```

**Benefits**:
- Query logs: "Show all logins from São Paulo in last 24h"
- Aggregate metrics: "Error rate by region", "P99 latency by endpoint"
- Correlation: Cross-reference logs from backend + mobile + database
- **Critical for LLMs**: See ALL variable values when bug occurred

**Distributed Tracing (Track requests end-to-end)**:
```typescript
// Propagate trace ID through ALL services
import { trace } from '@opentelemetry/api';

const tracer = trace.getTracer('pescaria-api');

app.post('/catches', async (req, res) => {
  const span = tracer.startSpan('create_catch');
  span.setAttribute('user_id', req.user.id);
  span.setAttribute('catch_species', req.body.species);
  
  try {
    // Database insert (span automático)
    const catch = await db.catches.insert(req.body);
    
    // External API call (span automático)
    await geocodingService.reverseGeocode(catch.latitude, catch.longitude);
    
    // S3 upload (span automático)
    await s3.uploadPhoto(catch.photo);
    
    span.setStatus({ code: SpanStatusCode.OK });
    res.json(catch);
  } catch (error) {
    span.setStatus({ code: SpanStatusCode.ERROR, message: error.message });
    span.recordException(error);
    throw error;
  } finally {
    span.end();
  }
});
```

**Visualization in Jaeger (FREE, self-hosted)**:
```
POST /catches [200ms total]
  ├─ db.catches.insert [45ms]
  ├─ geocoding.reverseGeocode [120ms] ⚠️ SLOW
  └─ s3.uploadPhoto [35ms]
```

**Benefits**:
- See FULL journey of a request (backend → database → S3 → external APIs)
- Identify bottlenecks: "Why did this request take 5 seconds?"
- Debug errors: "At which step did the error occur?"
- **Critical for LLMs**: See exactly where generated code is slow/broken

**Error Enrichment (Maximum context in errors)**:
```typescript
// ❌ BAD (generic error - impossible to debug)
throw new Error('Database error');

// ✅ GOOD (contexto completo - debuggable remotely)
class DatabaseError extends Error {
  constructor(message: string, context: any) {
    super(message);
    this.name = 'DatabaseError';
    this.context = {
      ...context,
      user_id: context.user_id,
      endpoint: context.endpoint,
      query: context.query,
      database_host: process.env.DB_HOST,
      timestamp: new Date().toISOString(),
      stack_trace: this.stack,
      environment: process.env.NODE_ENV,
      version: process.env.APP_VERSION,
    };
  }
}

// Captura erro com contexto completo
try {
  await db.catches.insert(catch);
} catch (error) {
  throw new DatabaseError('Failed to insert catch', {
    user_id: req.user.id,
    endpoint: '/catches',
    query: 'INSERT INTO catches',
    catch_data: catch,
    error_original: error.message,
  });
}
```

**Sentry Integration (FREE tier: 5000 errors/month)**:
```typescript
import * as Sentry from '@sentry/node';

Sentry.init({
  dsn: process.env.SENTRY_DSN,
  environment: process.env.NODE_ENV,
  release: process.env.APP_VERSION,
  beforeSend(event, hint) {
    // Enrich error with custom context
    event.contexts = {
      ...event.contexts,
      user_data: { id: req.user?.id, tier: req.user?.tier },
      request_data: { endpoint: req.path, method: req.method },
      app_state: { db_pool_size: db.pool.size, memory_mb: process.memoryUsage().heapUsed / 1024 / 1024 },
    };
    return event;
  },
});
```

**Observability Stack (Total Cost: R$0/month)**:
- **Logs**: Winston (JSON structured) → CloudWatch Logs (AWS Free Tier: 5GB/month)
- **Tracing**: OpenTelemetry → Jaeger (self-hosted FREE)
- **Errors**: Sentry (FREE tier: 5000 errors/month)
- **Metrics**: Prometheus (self-hosted FREE) → Grafana (self-hosted FREE)
- **Uptime**: UptimeRobot (FREE tier: 50 monitors)

**Mandatory Dashboards (Grafana)**:
1. **RED Metrics** (Rate, Error, Duration):
   - Request rate: req/s por endpoint
   - Error rate: % de erros (target: <0.5%)
   - Duration: P50, P95, P99 latency (target: P99 <500ms)

2. **Golden Signals**:
   - Latency: Response time distribuído
   - Traffic: Throughput (req/min)
   - Errors: Error rate over time
   - Saturation: CPU/Memory/Database connections

3. **Business Metrics**:
   - Signups/hour, DAU/MAU, Catches posted/hour
   - Revenue/hour (PIX transactions)
   - Top pesqueiros por reservas

### 11.6 Zero-Downtime Database Migrations

**Critical Context**: LLMs can generate migrations that break the application in production (e.g., remove column that code still uses). This strategy ensures ZERO downtime.

**3-Deploy Strategy (Expand-Migrate-Contract)**:

**Problema**:
```sql
-- ❌ BAD: Breaking change (remove coluna que app v1 ainda usa)
ALTER TABLE catches DROP COLUMN species_name;
ALTER TABLE catches ADD COLUMN species_id INTEGER;
```
→ **App v1 breaks immediately** (tries to read `species_name` that no longer exists)

**Solution (3 deploys)**:

**Deploy 1: EXPAND (add new column, keep old)**:
```sql
-- Migration: 001_add_species_id.sql
ALTER TABLE catches ADD COLUMN species_id INTEGER;
-- Nota: species_name AINDA EXISTE (backward compatible)
```

**Deploy 2: MIGRATE (update code to use new column)**:
```typescript
// Backend v2: Writes to BOTH columns (species_id + species_name)
app.post('/catches', async (req, res) => {
  const species = await db.species.findByName(req.body.species_name);
  
  await db.catches.insert({
    ...req.body,
    species_id: species.id,        // ✅ Nova coluna
    species_name: species.name,    // ✅ Coluna antiga (para app v1)
  });
});

// Backend v2: Reads from new column (species_id)
app.get('/catches/:id', async (req, res) => {
  const catch = await db.catches.findOne(req.params.id);
  const species = await db.species.findById(catch.species_id); // ✅ New field
  res.json({ ...catch, species });
});
```

→ **App v1 CONTINUES working** (reads `species_name` which still exists)  
→ **App v2 works** (uses `species_id`)

**Deploy 3: CONTRACT (remove old column AFTER ALL users updated)**:
```sql
-- Migration: 002_remove_species_name.sql
-- Execute ONLY after:
-- 1. 100% mobile users updated to app v2 (7-14 days gradual rollout)
-- 2. No code reads species_name (validate with logs)

ALTER TABLE catches DROP COLUMN species_name;
```

**Automated Migration Testing**:
```typescript
// test/migrations/001_add_species_id.test.ts
describe('Migration 001: Add species_id', () => {
  it('is backward compatible (old code still works)', async () => {
    // Run migration
    await runMigration('001_add_species_id.sql');
    
    // Simulate OLD code (still uses species_name)
    const catch = await db.query('INSERT INTO catches (species_name) VALUES ($1) RETURNING *', ['Tilápia']);
    expect(catch.species_name).toBe('Tilápia'); // ✅ Old column exists
    
    // Simulate NEW code (uses species_id)
    const species = await db.species.findByName('Tilápia');
    const catch2 = await db.query('INSERT INTO catches (species_id) VALUES ($1) RETURNING *', [species.id]);
    expect(catch2.species_id).toBe(species.id); // ✅ New column exists
  });
  
  it('rollback works correctly', async () => {
    await runMigration('001_add_species_id.sql');
    await rollbackMigration('001_add_species_id.sql');
    
    // Verify column removed
    const columns = await db.query("SELECT column_name FROM information_schema.columns WHERE table_name='catches'");
    expect(columns.map(c => c.column_name)).not.toContain('species_id');
  });
});
```

**CI/CD Integration**:
```yaml
# .github/workflows/migration-safety.yml
name: Migration Safety Check

on: [pull_request]

jobs:
  test-migrations:
    runs-on: ubuntu-latest
    steps:
      - name: Check for breaking migrations
        run: |
          # Fail if migration DROP COLUMN or RENAME COLUMN without expand-migrate-contract plan
          if grep -E "DROP COLUMN|RENAME COLUMN|ALTER COLUMN.*NOT NULL" migrations/*.sql; then
            echo "❌ Breaking migration detected! Use expand-migrate-contract pattern."
            echo "Read docs/migrations.md for safe migration strategy."
            exit 1
          fi
      
      - name: Run migration tests
        run: npm run test:migrations
      
      - name: Test rollback
        run: |
          npm run migrate:up
          npm run migrate:down
          npm run migrate:up  # Ensure idempotent
```

**Migration Rollback Plan** (Se deploy quebrar):
```bash
# Rollback automático se erro detectado
if [ $ERROR_RATE -gt 1 ]; then
  echo "Error rate spike detected. Rolling back migration..."
  npm run migrate:down  # Revert last migration
  kubectl rollout undo deployment/backend  # Revert code
  echo "Rollback complete. Investigating issue..."
fi
```

**Cost**: R$0 (migrations are native SQL scripts, tests are Jest)

---

## 12. Documentation

### 12.1 Documentation Structure

```
docs/
├── README.md                            # Documentation index
├── EXECUTIVE_OVERVIEW.md                # Detailed user journeys (711 lines)
│
├── planning/                            # Technical planning (4 files)
│   ├── 01-market-analysis.md            # TAM/SAM/SOM (R$6.93M Year 3), competitors
│   ├── 02-prd.md                        # Product Requirements Document (821 lines)
│   ├── 03-database-design.md            # 20 PostgreSQL tables + PostGIS
│   └── EXECUTIVE_SUMMARY.md             # Executive summary (costs, DR, LGPD)
│
└── standards/                           # Mandatory technical standards (6 files)
    ├── CODING_STANDARDS.md              # 100% English naming, ESLint, Prettier
    ├── DOCKER.md                        # docker-compose mandatory
    ├── SONARQUBE_SETUP.md               # Mandatory quality gate (≥80% coverage)
    ├── E2E_TESTING_GUIDE.md             # Playwright, Flutter Integration, Maestro
    ├── TESTING_PROTOCOL.md              # Unit, E2E, Security, Load, A11y, Contract
    └── DESIGN_SYSTEM.md                 # UI/UX, Flutter components
```

**Note**: Intermediate analysis files (ANALISE_PLANEJAMENTO_FINAL, DOCUMENTATION_REVIEW, E2E_SOLUTION_SUMMARY, LIMPEZA_CONCLUIDA) were removed after improvements were applied directly to planning documents.

### 12.2 API Documentation

- **Tool**: Swagger/OpenAPI (auto-generated from NestJS decorators)
- **Location**: https://api.pescaria.app/docs (production), http://localhost:3000/docs (local)
- **Authentication**: JWT token required (paste in "Authorize" button)

---

### 12.3 Advanced Testing Strategies (Prevent LLM Code Bugs)

**Problem**: LLMs generate code that passes tests but has subtle bugs (off-by-one errors, edge cases, race conditions, performance degradation).

**Solution**: Multi-layered testing beyond standard unit/E2E tests.

#### 12.3.1 Mutation Testing (Test Your Tests)

**Purpose**: Verify that tests actually catch bugs by intentionally breaking code and checking if tests fail.

**How It Works**:
1. Mutation tool modifies code (e.g., change `>` to `>=`, remove `if` condition)
2. Run test suite against mutated code
3. If tests PASS with broken code → tests are inadequate
4. If tests FAIL with broken code → good coverage

**Tools**:
- **Backend (TypeScript)**: Stryker Mutator (FREE, open-source)
- **Mobile (Dart)**: molto_mutants (FREE, open-source)

**Target**: ≥70% mutation kill score (70% of code mutations caught by tests)

**Setup**:
```bash
# Backend
npm install --save-dev @stryker-mutator/core @stryker-mutator/typescript-checker
npx stryker init

# Mobile
dart pub add --dev molto_mutants
dart run molto_mutants
```

**CI Integration**: Run mutation testing weekly (too slow for every PR, ~30-60 min)

---

#### 12.3.2 Property-Based Testing (Test With Random Data)

**Purpose**: Test functions with thousands of random inputs instead of handpicked examples.

**Tools**:
- **Backend (TypeScript)**: fast-check (FREE, open-source)
- **Mobile (Dart)**: test package built-in property testing

**Use Cases**:
- Math functions (distance calculations, score algorithms)
- Data parsing (validate EXIF, geocoding)
- Fraud detection (test with edge cases: negative weights, impossible dates)

**Example**:
```typescript
import fc from 'fast-check';

test('sum is commutative', () => {
  fc.assert(
    fc.property(fc.integer(), fc.integer(), (a, b) => {
      return sum(a, b) === sum(b, a);
    })
  ); // Tests hundreds of random cases
});
```

---

#### 12.3.3 Load Testing (Prevent Performance Degradation)

**Purpose**: Ensure API handles production load (1000+ requests/second) without slowdown.

**Why Critical for LLMs**: AI-generated code often has O(n²) algorithms that work fine with 10 users but crash with 10K.

**Tools**: 
- **k6** (FREE, open-source, Grafana Labs)
- **Artillery** (FREE, open-source)

**Scenarios to Test**:

| Scenario | Load | Target | Metric |
|----------|------|--------|--------|
| **Feed Scroll** | 1000 RPS | P95 <500ms | Response time |
| **Catch Upload** | 100 uploads/min | Success rate >99% | Error rate |
| **Map Render** | 500 RPS | P95 <300ms | Mapbox API calls |
| **Search** | 200 RPS | P99 <1s | Database query time |
| **Spike Test** | 0 → 5000 RPS in 10s | No crashes | Error rate <1% |
| **Soak Test** | 500 RPS for 4 hours | No memory leaks | Memory usage stable |

**Setup**:
```bash
# Install k6
brew install k6  # macOS
# or download from https://k6.io
```

**CI Integration**: Run load tests weekly against staging (too expensive for every PR)

---

#### 12.3.4 Smoke Testing (Fast Post-Deploy Validation)

**Purpose**: After deploy, run 5-minute test to ensure critical features work before routing traffic.

**Smoke Test Suite** (runs in <2 minutes):
```yaml
1. Health Check:
   - GET /health → 200 OK
   - Database connection → OK
   - Redis connection → OK

2. Auth:
   - POST /auth/login → 200 OK
   - JWT token valid → true

3. Feed:
   - GET /feed → 200 OK
   - Returns 20 posts → true

4. Catch Upload:
   - POST /catches → 201 Created
   - Photo uploaded to S3 → true

5. Search:
   - GET /search?q=tucunaré → 200 OK
   - Returns results → true
```

**CI Integration**: Run smoke tests AFTER deploy, BEFORE canary promotion (blocks bad deploys)

---

#### 12.3.5 Automated Code Review (Beyond SonarQube)

**Purpose**: Additional code quality checks that catch patterns SonarQube misses.

**Tools** (all FREE tiers available):

| Tool | Focus | Free Tier | Use Case |
|------|-------|-----------|----------|
| **CodeRabbit** | AI code review | ✅ Unlimited public repos | Auto-review PRs, suggest improvements |
| **DeepSource** | Code quality + security | ✅ Unlimited public repos | 600+ checks (Python, TS, Go) |
| **Snyk** | Security vulnerabilities | ✅ Unlimited scans | Detect dependency vulnerabilities |
| **dependabot** (GitHub) | Dependency updates | ✅ Free for all | Auto-update outdated packages |

**Setup** (CodeRabbit):
1. Install GitHub App: https://github.com/apps/coderabbitai
2. Creates automatic PR reviews with AI-powered suggestions

**CI Integration**: All tools run automatically on PRs (no manual action)

---

#### Advanced Testing Pipeline Summary

```
┌─────────────────────────────────────────────────────────────┐
│ PR Created → Automated Quality Gates                       │
├─────────────────────────────────────────────────────────────┤
│ 1. Unit Tests (80%+ coverage)                    [2 min]   │
│ 2. Integration Tests (60%+ coverage)             [5 min]   │
│ 3. E2E Tests (critical flows)                    [10 min]  │
│ 4. Visual Regression (Flutter Goldens)           [3 min]   │
│ 5. Contract Tests (Pact)                         [2 min]   │
│ 6. SonarQube (code quality)                      [3 min]   │
│ 7. CodeRabbit (AI review)                        [1 min]   │
│ 8. Snyk (security scan)                          [1 min]   │
├─────────────────────────────────────────────────────────────┤
│ ✅ ALL PASS → Merge Allowed                     [27 min]  │
│ ❌ ANY FAIL → PR Blocked                                   │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ Weekly Automated Tests (Run Saturday 2AM)                  │
├─────────────────────────────────────────────────────────────┤
│ 1. Mutation Testing (≥70% kill score)           [60 min]  │
│ 2. Load Testing (1K RPS, P95 <500ms)            [30 min]  │
│ 3. Soak Testing (4 hours stability)             [240 min] │
│ 4. Accessibility (pa11y all routes)             [10 min]  │
│ 5. Chaos Engineering (kill pods, inject latency)[30 min]  │
├─────────────────────────────────────────────────────────────┤
│ Report sent to dashboard → Alert if any fail               │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ Post-Deploy (After Blue/Green Switch)                      │
├─────────────────────────────────────────────────────────────┤
│ 1. Smoke Tests (critical flows)                 [2 min]   │
│ 2. Synthetic Monitoring (every 5 min)           [ongoing] │
│ 3. Canary Deployment (5% → 25% → 50% → 100%)   [40 min]  │
├─────────────────────────────────────────────────────────────┤
│ ✅ ALL HEALTHY → Promote to 100%                           │
│ ❌ ANY FAIL → Automatic Rollback                           │
└─────────────────────────────────────────────────────────────┘
```

**Cost**: R$0/month (all tools FREE tier or open-source)

**Time Investment**:
- Setup: 40 hours (one-time)
- Maintenance: 2 hours/week

**ROI**: Prevents 80% of production bugs, saves ~20 hours/week of debugging

---

### 12.3.6 Snapshot Testing (Prevent API Breaking Changes)

**Purpose**: Ensure API responses don't change accidentally (breaking mobile apps).

**How It Works**:
1. First run: Save API response as "snapshot" (JSON file)
2. Subsequent runs: Compare current response to snapshot
3. If different: Test FAILS (unless intentional change)

**Tools**:
- **Backend (Jest)**: Built-in `toMatchSnapshot()`
- **Mobile (Flutter)**: `matchesGoldenFile()` for UI, custom snapshot for data

**Example** (Backend):
```typescript
describe('GET /catches/:id', () => {
  it('returns correct catch structure', async () => {
    const response = await request(app).get('/catches/123');
    
    expect(response.body).toMatchSnapshot({
      id: expect.any(String),
      created_at: expect.any(String), // Ignore dynamic fields
      updated_at: expect.any(String),
    });
  });
});
```

**When to Update Snapshots**:
- ✅ Intentional API changes (new field, rename)
- ✅ After PR review approval
- ❌ NEVER update to make tests pass without understanding why

**CI Integration**: Run on every PR (blocks merge if snapshots don't match)

---

### 12.3.7 Regression Testing Database

**Purpose**: Track historical bugs to prevent them from reoccurring.

**Implementation**:
1. **Bug Repository**: GitHub Issues with label `bug` + `regression-test-needed`
2. **Test Generation**: For each bug, create automated test that reproduces it
3. **Regression Suite**: All bug tests run on every PR (ensures fix stays fixed)

**Example Workflow**:
```
1. Bug reported: "Feed crashes when catch has no photo"
2. Create GitHub Issue #234 with label `bug`
3. Write failing test:
   test('feed handles catches without photo', () => {
     const catch = { species: 'Tucunaré', photo: null };
     expect(() => renderFeed([catch])).not.toThrow();
   });
4. Fix bug
5. Test now passes
6. Add test to regression suite (never removed)
7. Label issue `regression-test-added`
```

**Benefit**: If LLM accidentally reintroduces same bug, test catches it immediately

---

### 12.3.8 Performance Budgets (Prevent Bloat)

**Purpose**: Set hard limits on app performance metrics.

**Budgets**:

| Metric | Budget | Measurement | Action if Exceeded |
|--------|--------|-------------|-------------------|
| **Mobile APK size** | <50MB | Flutter build | PR blocked |
| **Mobile app startup** | <1.5s cold, <0.5s warm | Firebase Performance | Warning |
| **Backend bundle size** | <5MB | Webpack analyzer | PR blocked |
| **API response size** | <200KB per endpoint | Network tab | Optimize |
| **Database query time** | <100ms for 95% of queries | APM | Add index |
| **Memory usage (mobile)** | <150MB avg session | Flutter DevTools | Profile & fix |
| **Memory usage (backend)** | <512MB per container | CloudWatch | Fix leak |

**Enforcement**:
```yaml
# .github/workflows/performance-budget.yml
- name: Check bundle size
  run: |
    BUNDLE_SIZE=$(wc -c < dist/main.js)
    if [ $BUNDLE_SIZE -gt 5242880 ]; then
      echo "Bundle size $BUNDLE_SIZE exceeds 5MB limit"
      exit 1
    fi
```

**CI Integration**: Run on every PR (blocks merge if exceeded)

---

### 12.3.9 Automated Dependency Audits

**Purpose**: Detect security vulnerabilities in dependencies BEFORE production.

**Tools**:
- **npm audit** (FREE, built-in) - Backend
- **Snyk** (FREE tier) - Comprehensive security scan
- **dependabot** (FREE, GitHub) - Auto-create PRs for updates
- **OWASP Dependency-Check** (FREE, open-source) - CVE database check

**Schedule**:
- **Every PR**: Snyk scan (blocks critical vulnerabilities)
- **Weekly**: Full OWASP scan (Sunday 3AM)
- **Daily**: dependabot checks for updates

**Example** (GitHub Actions):
```yaml
- name: Run Snyk security scan
  uses: snyk/actions/node@master
  env:
    SNYK_TOKEN: ${{ secrets.SNYK_TOKEN }}
  with:
    args: --severity-threshold=high
```

**Severity Thresholds**:
- **Critical**: PR blocked immediately
- **High**: PR blocked, must fix or justify
- **Medium**: Warning only, fix in next sprint
- **Low**: Informational, no action required

---

### 12.3.10 API Versioning & Backward Compatibility Testing

**Purpose**: Ensure API changes don't break existing mobile apps.

**Strategy**: Semantic Versioning for APIs
- `/api/v1/catches` - Current stable version
- `/api/v2/catches` - New version (breaking changes)
- Old version supported for 6 months after new version release

**Contract Testing**:
```typescript
describe('API v1 backward compatibility', () => {
  it('v1 endpoints still work after v2 release', async () => {
    // Test that old mobile app (using v1) still functions
    const v1Response = await request(app).get('/api/v1/catches');
    expect(v1Response.status).toBe(200);
    expect(v1Response.body).toHaveProperty('catches');
  });
  
  it('v1 response structure unchanged', async () => {
    const v1Response = await request(app).get('/api/v1/catches/123');
    expect(v1Response.body).toMatchObject({
      id: expect.any(String),
      species: expect.any(String),
      weight_kg: expect.any(Number), // Old field name
      // NOT weight: expect.any(Number) - v2 renamed field
    });
  });
});
```

**Deprecation Process**:
1. Announce deprecation in API response header: `X-API-Deprecated: This endpoint will be removed on 2027-01-01`
2. Log usage metrics (how many clients still using old version)
3. Send email to registered API consumers (B2B partners)
4. After 6 months + <1% usage: Remove old version

---

### 12.3.11 User Acceptance Testing (UAT) Automation

**Purpose**: Test real user scenarios end-to-end with realistic data.

**Scenarios** (based on personas from PRD):

#### UAT-001: Casual Angler (João)
```typescript
test('João discovers pesqueiro and books trip', async () => {
  // 1. João opens app (new user)
  const joao = await createUser({ name: 'João Silva', location: 'São Paulo' });
  
  // 2. Completes onboarding tutorial (skip)
  await skipOnboarding(joao);
  
  // 3. Opens map, searches "pesqueiros perto de mim"
  const nearbySpots = await searchPesqueiros(joao, { radius: 50 });
  expect(nearbySpots.length).toBeGreaterThan(5);
  
  // 4. Views pesqueiro "Lagoa Azul"
  const lagoaAzul = nearbySpots.find(s => s.name === 'Pesqueiro Lagoa Azul');
  const profile = await viewPesqueiroProfile(joao, lagoaAzul.id);
  
  // 5. Books for next Saturday (2 people, R$150)
  const booking = await createBooking(joao, {
    pesqueiro_id: lagoaAzul.id,
    date: nextSaturday(),
    num_anglers: 2,
    payment_method: 'PIX',
  });
  
  expect(booking.status).toBe('confirmed');
  expect(booking.total_price).toBe(150);
  
  // 6. Receives confirmation email
  const emails = await getEmailsFor(joao.email);
  expect(emails).toContainEqual(
    expect.objectContaining({ subject: 'Reserva Confirmada' })
  );
});
```

#### UAT-002: Dono de Pesqueiro (Carlos)
```typescript
test('Carlos manages bookings and views analytics', async () => {
  // 1. Carlos logs in (existing pesqueiro owner)
  const carlos = await loginUser('carlos@lagoaazul.com.br');
  
  // 2. Checks today's bookings
  const todayBookings = await getBookings(carlos, { date: today() });
  expect(todayBookings.length).toBeGreaterThanOrEqual(3);
  
  // 3. Views monthly analytics (occupancy, revenue)
  const analytics = await getAnalytics(carlos, { month: currentMonth() });
  expect(analytics).toMatchObject({
    occupancy_rate: expect.any(Number),
    total_revenue: expect.any(Number),
    num_bookings: expect.any(Number),
  });
  
  // 4. Exports PDF report
  const report = await exportReport(carlos, { format: 'PDF' });
  expect(report.status).toBe('generated');
});
```

**CI Integration**: Run UAT tests weekly (Saturday 3AM, ~60 min)

---

### 12.3.12 A/B Testing Framework

**Purpose**: Test new features with subset of users before full rollout.

**Tool**: Unleash (self-hosted, FREE) + custom analytics

**Example Experiments**:

#### Experiment 1: Feed Algorithm
- **Hypothesis**: Algorithmic feed increases engagement vs chronological
- **Variants**:
  - A (Control): 100% chronological feed
  - B (Treatment): 50% chronological + 50% algorithmic
- **Metrics**: Session duration, DAU/MAU ratio, catch upload rate
- **Duration**: 2 weeks, 50/50 split
- **Decision Criteria**: B must improve metrics by ≥15% to rollout

#### Experiment 2: Onboarding Flow
- **Hypothesis**: Interactive tutorial increases D7 retention
- **Variants**:
  - A (Control): Skip onboarding (go straight to feed)
  - B (Treatment): 3-step interactive tutorial
- **Metrics**: D1/D7/D30 retention
- **Duration**: 4 weeks, 50/50 split
- **Decision Criteria**: B must improve D7 retention by ≥10%

**Implementation**:
```typescript
// Feature flag with gradual rollout
const showAlgorithmicFeed = await unleash.isEnabled(
  'algorithmic-feed-experiment',
  { userId: user.id }
);

if (showAlgorithmicFeed) {
  return getAlgorithmicFeed(user);
} else {
  return getChronologicalFeed(user);
}
```

**Analytics Tracking**:
```typescript
analytics.track('feed_viewed', {
  user_id: user.id,
  variant: showAlgorithmicFeed ? 'algorithmic' : 'chronological',
  session_duration: sessionDuration,
});
```

**Analysis** (after experiment ends):
```sql
-- Compare metrics between variants
SELECT 
  variant,
  AVG(session_duration_seconds) as avg_session,
  COUNT(DISTINCT user_id) as num_users,
  SUM(catches_uploaded) as total_catches
FROM experiment_metrics
WHERE experiment_name = 'algorithmic-feed-experiment'
GROUP BY variant;
```

---

### Advanced Quality Assurance Summary

**12 Testing Layers** (vs 10 previous):
1. ✅ Unit Tests (80%+ coverage)
2. ✅ Integration Tests (60%+)
3. ✅ E2E Tests (100% critical flows)
4. ✅ Visual Regression (Flutter Goldens, Playwright)
5. ✅ Performance Tests (Lighthouse ≥90)
6. ✅ Accessibility Tests (Lighthouse ≥95)
7. ✅ Contract Tests (Pact - API compatibility)
8. ✅ Mutation Tests (≥70% kill score)
9. ✅ Property-Based Tests (critical functions)
10. ✅ Load Tests (1K RPS, P95 <500ms)
11. ✅ **Snapshot Tests** (prevent API breaking changes) 🆕
12. ✅ **Regression Tests** (historical bug database) 🆕

**+ Quality Guardrails**:
- ✅ Performance Budgets (bundle size, query time, memory)
- ✅ Dependency Audits (weekly vulnerability scans)
- ✅ API Versioning (backward compatibility)
- ✅ UAT Automation (real user scenarios)
- ✅ A/B Testing Framework (safe feature rollouts)

**+ Advanced Quality Controls** (6 NEW):
1. ✅ **Offline-First Testing** (mobile works without internet)
2. ✅ **Automated Security Scanning** (OWASP ZAP weekly)
3. ✅ **Code Complexity Limits** (cyclomatic complexity ≤10)
4. ✅ **Memory Leak Detection** (iOS/Android automated profiling)
5. ✅ **Cost Monitoring & Alerts** (AWS budget R$50/month, auto-disable expensive services if exceeded, critical for bootstrap project)
6. ✅ **Incident Response Playbook** (automated runbooks, MTTR <30 min)

**Total Cost**: R$0/month (all FREE tier or open-source)

---

### 12.3.13 Offline-First Testing (Mobile Resilience)

**Critical Context**: Mobile apps MUST work offline (angler may have poor connectivity in remote pesqueiros). LLM should test this automatically.

**Flutter Offline Testing**:
```dart
// test/offline_test.dart
import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mockito/mockito.dart';

testWidgets('App works offline - cached data shown', (tester) async {
  // Simulate offline mode
  when(mockConnectivity.checkConnectivity())
    .thenAnswer((_) async => ConnectivityResult.none);
  
  await tester.pumpWidget(MyApp());
  
  // User should see cached catches (stored in local DB)
  expect(find.text('Offline Mode'), findsOneWidget);
  expect(find.byType(CatchCard), findsWidgets); // Cached catches shown
  
  // User can create catch offline (queued for sync)
  await tester.tap(find.byIcon(Icons.add));
  await tester.pumpAndSettle();
  
  // Fill catch form
  await tester.enterText(find.byKey(Key('species')), 'Tucunaré');
  await tester.enterText(find.byKey(Key('weight')), '5.0');
  await tester.tap(find.text('Save'));
  await tester.pumpAndSettle();
  
  // Catch saved locally, queued for sync
  expect(find.text('Saved (will sync when online)'), findsOneWidget);
  
  // Verify catch in local DB
  final localDb = await getLocalDatabase();
  final pendingSync = await localDb.query('sync_queue');
  expect(pendingSync.length, equals(1));
});

testWidgets('App syncs when back online', (tester) async {
  // Start offline
  when(mockConnectivity.checkConnectivity())
    .thenAnswer((_) async => ConnectivityResult.none);
  
  await tester.pumpWidget(MyApp());
  
  // Create catch offline (queued)
  // ... (code above)
  
  // Simulate going back online
  when(mockConnectivity.checkConnectivity())
    .thenAnswer((_) async => ConnectivityResult.wifi);
  
  // Trigger connectivity change
  mockConnectivity.onConnectivityChanged.add(ConnectivityResult.wifi);
  await tester.pumpAndSettle();
  
  // Verify auto-sync triggered
  expect(find.text('Syncing...'), findsOneWidget);
  await Future.delayed(Duration(seconds: 2));
  await tester.pumpAndSettle();
  
  expect(find.text('Synced'), findsOneWidget);
  
  // Verify sync queue empty
  final localDb = await getLocalDatabase();
  final pendingSync = await localDb.query('sync_queue');
  expect(pendingSync.length, equals(0));
});
```

**CI Integration**:
```yaml
# .github/workflows/mobile-offline-test.yml
name: Mobile Offline Tests

on: [pull_request]

jobs:
  test-offline:
    runs-on: macos-latest
    steps:
      - name: Run offline tests
        run: |
          flutter test test/offline_test.dart
          flutter test integration_test/offline_integration_test.dart
      
      # Test with slow 2G network (throttled)
      - name: Test with poor connectivity
        run: |
          # Simulate 2G network (250kbps, 300ms latency)
          flutter drive \
            --driver=test_driver/integration_test.dart \
            --target=integration_test/slow_network_test.dart \
            --dart-define=NETWORK_THROTTLE=2G
```

**Guarantees**:
- ✅ App works 100% offline (cached data)
- ✅ Auto-sync when back online
- ✅ Retry logic (exponential backoff)
- ✅ Conflict resolution (last-write-wins or user prompt)

---

### 12.3.14 Security Scanning Automatizado (OWASP ZAP)

**Critical Context**: LLM can introduce vulnerabilities without noticing (e.g., SQL injection via string formatting). Automated scanning detects them.

**OWASP ZAP Integration** (FREE):
```yaml
# .github/workflows/security-scan.yml
name: Security Scan

on:
  schedule:
    - cron: '0 3 * * SUN'  # Weekly Sunday 3 AM
  pull_request:
    branches: [main]

jobs:
  zap-scan:
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to staging
        run: npm run deploy:staging
      
      - name: Wait for deployment
        run: sleep 60
      
      - name: OWASP ZAP Baseline Scan
        uses: zaproxy/action-baseline@v0.7.0
        with:
          target: 'https://staging.pescaria.app'
          rules_file_name: '.zap/rules.tsv'
          cmd_options: '-a'  # Active scan
      
      - name: OWASP ZAP Full Scan (weekly only)
        if: github.event.schedule == '0 3 * * SUN'
        uses: zaproxy/action-full-scan@v0.4.0
        with:
          target: 'https://staging.pescaria.app'
          rules_file_name: '.zap/rules.tsv'
      
      - name: Fail if HIGH or CRITICAL findings
        run: |
          HIGH_COUNT=$(jq '.site[].alerts[] | select(.riskcode >= "2")' zap-report.json | wc -l)
          if [ $HIGH_COUNT -gt 0 ]; then
            echo "❌ Found $HIGH_COUNT HIGH/CRITICAL vulnerabilities"
            exit 1
          fi
```

**Vulnerabilidades Testadas**:
- SQL Injection (100+ payloads)
- XSS (Reflected, Stored, DOM-based)
- CSRF (mesmo com JWT)
- Authentication bypass
- Authorization flaws (vertical/horizontal privilege escalation)
- Sensitive data exposure
- XXE (XML External Entity)
- SSRF (Server-Side Request Forgery)
- Path traversal
- Command injection

**Cost**: R$0 (OWASP ZAP is FREE)

---

### 12.3.15 Code Complexity Limits (Prevent Spaghetti Code)

**Critical Context**: LLMs can generate large and complex functions (100+ lines, 20+ branches). This makes maintenance difficult and increases bugs.

**ESLint Complexity Rules**:
```json
// .eslintrc.json
{
  "rules": {
    "complexity": ["error", { "max": 10 }],  // Cyclomatic complexity ≤10
    "max-lines-per-function": ["warn", { "max": 50, "skipBlankLines": true, "skipComments": true }],
    "max-depth": ["error", { "max": 3 }],  // Max 3 nested blocks
    "max-nested-callbacks": ["error", { "max": 3 }],
    "max-params": ["warn", { "max": 4 }],  // Max 4 parameters
    "max-statements": ["warn", { "max": 15 }]  // Max 15 statements per function
  }
}
```

**SonarQube Cognitive Complexity**:
```yaml
# sonar-project.properties
sonar.javascript.lcov.reportPaths=coverage/lcov.info
sonar.typescript.lcov.reportPaths=coverage/lcov.info
sonar.cpd.exclusions=**/*.spec.ts,**/*.test.ts

# Cognitive complexity threshold (stricter than cyclomatic)
sonar.cognitive.complexity.threshold=15
```

**Pre-Commit Hook**:
```bash
# .husky/pre-commit
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"

# Check complexity of changed files
git diff --cached --name-only --diff-filter=ACM | grep -E '\.(ts|tsx)$' | while read file; do
  COMPLEXITY=$(npx eslint "$file" --format json | jq '.[0].messages[] | select(.ruleId == "complexity") | .message')
  
  if [ ! -z "$COMPLEXITY" ]; then
    echo "❌ Complexity too high in $file"
    echo "$COMPLEXITY"
    echo "Refactor function into smaller pieces (≤10 complexity)"
    exit 1
  fi
done
```

**Refactoring Example**:
```typescript
// ❌ BAD (complexity 15 - too high)
async function processBooking(booking: CreateBookingDto): Promise<Booking> {
  if (!booking.pesqueiro_id) throw new Error('Missing pesqueiro_id');
  if (!booking.date) throw new Error('Missing date');
  if (booking.num_anglers < 1 || booking.num_anglers > 20) throw new Error('Invalid num_anglers');
  
  const pesqueiro = await db.pesqueiros.findOne(booking.pesqueiro_id);
  if (!pesqueiro) throw new Error('Pesqueiro not found');
  if (!pesqueiro.accepts_bookings) throw new Error('Pesqueiro does not accept bookings');
  
  const availability = await checkAvailability(pesqueiro.id, booking.date);
  if (!availability.available) throw new Error('Date not available');
  if (availability.remaining_spots < booking.num_anglers) throw new Error('Not enough spots');
  
  const price = calculatePrice(pesqueiro, booking);
  if (booking.payment_method === 'PIX') {
    const pixPayment = await processPixPayment(price);
    if (!pixPayment.success) throw new Error('Payment failed');
  } else if (booking.payment_method === 'CREDIT_CARD') {
    const cardPayment = await processCreditCardPayment(price, booking.card_token);
    if (!cardPayment.success) throw new Error('Payment failed');
  }
  
  const newBooking = await db.bookings.create({ ...booking, price, status: 'confirmed' });
  await sendConfirmationEmail(booking.user_id, newBooking);
  return newBooking;
}

// ✅ GOOD (complexity 3 - refactored)
async function processBooking(booking: CreateBookingDto): Promise<Booking> {
  validateBookingInput(booking);
  const pesqueiro = await validatePesqueiro(booking.pesqueiro_id);
  await validateAvailability(pesqueiro.id, booking.date, booking.num_anglers);
  
  const price = calculatePrice(pesqueiro, booking);
  await processPayment(booking.payment_method, price, booking.card_token);
  
  return await createAndNotifyBooking(booking, price);
}

// Each extracted function has complexity ≤5
function validateBookingInput(booking: CreateBookingDto): void { /* ... */ }
async function validatePesqueiro(id: string): Promise<Pesqueiro> { /* ... */ }
async function validateAvailability(pesqueiroId: string, date: Date, numAnglers: number): Promise<void> { /* ... */ }
async function processPayment(method: string, amount: number, cardToken?: string): Promise<void> { /* ... */ }
async function createAndNotifyBooking(booking: CreateBookingDto, price: number): Promise<Booking> { /* ... */ }
```

**Benefits**:
- ✅ Code more readable (LLM and human understand better)
- ✅ More testable (small functions = simple tests)
- ✅ Fewer bugs (fewer branches = fewer edge cases)
- ✅ More reusable (small functions are composable)

---

### 12.3.16 Memory Leak Detection (Mobile Profiling)

**Critical Context**: Flutter apps can have leaks (listeners not removed, streams not closed). Detect automatically.

**Flutter Memory Profiling** (CI integration):
```yaml
# .github/workflows/memory-profiling.yml
name: Memory Leak Detection

on:
  schedule:
    - cron: '0 3 * * SUN'  # Weekly

jobs:
  profile-memory:
    runs-on: macos-latest
    steps:
      - name: Run app in profile mode
        run: |
          flutter run --profile \
            --target=integration_test/memory_stress_test.dart \
            --device-id=emulator-5554
      
      - name: Capture memory snapshots
        run: |
          # Start app
          # Take snapshot 1 (baseline)
          flutter drive --driver=test_driver/memory_profiler.dart \
            --target=integration_test/memory_stress_test.dart \
            --profile --no-build
          
          # Run heavy operations (create 1000 catches, scroll feed)
          # Take snapshot 2 (after operations)
          
          # Force GC
          # Take snapshot 3 (after GC)
      
      - name: Analyze memory growth
        run: |
          BASELINE=$(cat memory_snapshot_1.json | jq '.heap.total')
          AFTER_OPS=$(cat memory_snapshot_2.json | jq '.heap.total')
          AFTER_GC=$(cat memory_snapshot_3.json | jq '.heap.total')
          
          GROWTH=$((AFTER_GC - BASELINE))
          GROWTH_PCT=$(echo "scale=2; $GROWTH * 100 / $BASELINE" | bc)
          
          echo "Memory growth: $GROWTH bytes ($GROWTH_PCT%)"
          
          # Fail if memory grew >20% after GC (indicates leak)
          if (( $(echo "$GROWTH_PCT > 20" | bc -l) )); then
            echo "❌ Memory leak detected! Growth $GROWTH_PCT% > 20%"
            exit 1
          fi
```

**Leak Detection Patterns**:
```dart
// test/memory_leak_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:leak_tracker/leak_tracker.dart';

void main() {
  enableLeakTracking();  // Enable automatic leak detection
  
  testWidgets('No memory leaks in CatchListScreen', (tester) async {
    await tester.pumpWidget(MyApp());
    await tester.tap(find.text('My Catches'));
    await tester.pumpAndSettle();
    
    // Navigate away (should dispose all listeners)
    await tester.tap(find.byIcon(Icons.arrow_back));
    await tester.pumpAndSettle();
    
    // Force GC
    await tester.runAsync(() async {
      await Future.delayed(Duration(seconds: 1));
    });
    
    // Verify no leaks
    expect(
      leakTracker.leaks,
      isEmpty,
      reason: 'CatchListScreen should dispose all resources',
    );
  });
  
  test('StreamController properly closed', () async {
    final controller = StreamController<Catch>();
    
    // Use stream
    final subscription = controller.stream.listen((catch) {});
    
    // Cleanup
    await subscription.cancel();
    await controller.close();
    
    // Verify closed
    expect(controller.isClosed, isTrue);
  });
}
```

**Common Flutter Leaks (LLM must avoid)**:
```dart
// ❌ BAD - Listener never removed
class CatchListScreen extends StatefulWidget {
  @override
  _CatchListScreenState createState() => _CatchListScreenState();
}

class _CatchListScreenState extends State<CatchListScreen> {
  @override
  void initState() {
    super.initState();
    catchService.onCatchAdded.listen((catch) {
      setState(() {});  // LEAK: listener never removed
    });
  }
}

// ✅ GOOD - StreamSubscription stored and canceled
class _CatchListScreenState extends State<CatchListScreen> {
  StreamSubscription? _catchSubscription;
  
  @override
  void initState() {
    super.initState();
    _catchSubscription = catchService.onCatchAdded.listen((catch) {
      setState(() {});
    });
  }
  
  @override
  void dispose() {
    _catchSubscription?.cancel();  // Properly cleaned up
    super.dispose();
  }
}
```

---

### 12.3.17 Cost Monitoring & Alerts (Bootstrap Budget Protection)

**Critical Context**: Bootstrap project (R$0 investment). LLM can generate code that uses expensive APIs. Automatic alerts prevent surprises.

**AWS Budget Alerts** (CloudFormation):
```yaml
# infrastructure/aws-budget.yml
AWSTemplateFormatVersion: '2010-09-09'
Resources:
  MonthlyBudget:
    Type: AWS::Budgets::Budget
    Properties:
      Budget:
        BudgetName: PescariaAppMonthlyBudget
        BudgetLimit:
          Amount: 50  # R$250 (US$50) per month MAX
          Unit: USD
        TimeUnit: MONTHLY
        BudgetType: COST
      
      NotificationsWithSubscribers:
        - Notification:
            NotificationType: ACTUAL
            ComparisonOperator: GREATER_THAN
            Threshold: 50  # Alert at 50% ($25)
          Subscribers:
            - SubscriptionType: EMAIL
              Address: alerts@pescaria.app
        
        - Notification:
            NotificationType: ACTUAL
            ComparisonOperator: GREATER_THAN
            Threshold: 80  # Alert at 80% ($40)
          Subscribers:
            - SubscriptionType: EMAIL
              Address: alerts@pescaria.app
            - SubscriptionType: SNS
              Address: !Ref EmergencyAlertTopic
        
        - Notification:
            NotificationType: FORECASTED
            ComparisonOperator: GREATER_THAN
            Threshold: 100  # Alert if forecasted to exceed budget
          Subscribers:
            - SubscriptionType: EMAIL
              Address: alerts@pescaria.app
  
  EmergencyAlertTopic:
    Type: AWS::SNS::Topic
    Properties:
      DisplayName: Pescaria Emergency Cost Alert
      Subscription:
        - Endpoint: alerts@pescaria.app
          Protocol: email
        - Endpoint: !GetAtt CostLimitLambda.Arn
          Protocol: lambda

  CostLimitLambda:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: AutoDisableExpensiveServices
      Runtime: python3.11
      Handler: index.handler
      Code:
        ZipFile: |
          import boto3
          
          def handler(event, context):
              """
              Automatically disable expensive services if budget exceeded.
              1. Disable CloudFront (fallback to direct S3)
              2. Reduce EC2 instance count to 1
              3. Disable non-critical Lambda functions
              4. Send Slack alert
              """
              print("EMERGENCY: Budget exceeded! Reducing costs...")
              
              # Disable CloudFront distribution
              cloudfront = boto3.client('cloudfront')
              cloudfront.update_distribution(
                  Id=DISTRIBUTION_ID,
                  DistributionConfig={'Enabled': False}
              )
              
              # Scale down ECS to minimal
              ecs = boto3.client('ecs')
              ecs.update_service(
                  cluster='pescaria-cluster',
                  service='backend',
                  desiredCount=1  # Reduce to 1 instance
              )
              
              return {'statusCode': 200, 'body': 'Cost reduction applied'}
```

**Daily Cost Report** (automated):
```yaml
# .github/workflows/cost-report.yml
name: Daily Cost Report

on:
  schedule:
    - cron: '0 9 * * *'  # Every day 9 AM (after overnight usage)

jobs:
  cost-report:
    runs-on: ubuntu-latest
    steps:
      - name: Get AWS costs (last 24h)
        run: |
          aws ce get-cost-and-usage \
            --time-period Start=$(date -d '1 day ago' +%Y-%m-%d),End=$(date +%Y-%m-%d) \
            --granularity DAILY \
            --metrics BlendedCost \
            --group-by Type=SERVICE > costs.json
      
      - name: Analyze costs
        run: |
          TOTAL=$(jq '.ResultsByTime[0].Total.BlendedCost.Amount' costs.json)
          TOP_SERVICE=$(jq -r '.ResultsByTime[0].Groups | sort_by(.Metrics.BlendedCost.Amount) | reverse | .[0].Keys[0]' costs.json)
          TOP_COST=$(jq -r '.ResultsByTime[0].Groups | sort_by(.Metrics.BlendedCost.Amount) | reverse | .[0].Metrics.BlendedCost.Amount' costs.json)
          
          echo "💰 Yesterday's AWS cost: \$$TOTAL"
          echo "🔝 Most expensive service: $TOP_SERVICE (\$$TOP_COST)"
          
          # Alert if daily cost >$2 (R$10)
          if (( $(echo "$TOTAL > 2" | bc -l) )); then
            curl -X POST $SLACK_WEBHOOK -d "{
              'text': '⚠️ High AWS cost detected: \$$TOTAL (limit: \$2/day)',
              'attachments': [{
                'color': 'warning',
                'text': 'Top service: $TOP_SERVICE (\$$TOP_COST)'
              }]
            }"
          fi
      
      - name: Post to Slack
        run: |
          curl -X POST $SLACK_WEBHOOK -d @costs_formatted.json
```

**Cost Optimization Checks**:
```yaml
# .github/workflows/cost-optimization.yml
name: Cost Optimization Check

on: [pull_request]

jobs:
  check-expensive-apis:
    runs-on: ubuntu-latest
    steps:
      - name: Check for expensive API usage
        run: |
          # Check if PR adds calls to expensive APIs
          git diff origin/main...HEAD | grep -E 'rekognition|textract|comprehend|sagemaker' && {
            echo "⚠️ PR adds calls to expensive AWS AI services!"
            echo "Verify usage is optimized (caching, rate limiting, batch processing)"
            exit 1
          } || true
      
      - name: Check for N+1 queries
        run: |
          # Detect potential N+1 query patterns
          git diff origin/main...HEAD -- '*.ts' | grep -A5 'await.*find' | grep -E 'for|forEach|map' && {
            echo "⚠️ Potential N+1 query detected!"
            echo "Use JOIN or SELECT IN instead of loop"
            exit 1
          } || true
      
      - name: Check bundle size impact
        run: |
          npm run build
          BUNDLE_SIZE=$(wc -c < dist/main.js)
          
          # Get previous bundle size
          git checkout origin/main
          npm run build
          PREV_SIZE=$(wc -c < dist/main.js)
          
          GROWTH=$((BUNDLE_SIZE - PREV_SIZE))
          GROWTH_PCT=$(echo "scale=2; $GROWTH * 100 / $PREV_SIZE" | bc)
          
          if (( $(echo "$GROWTH_PCT > 5" | bc -l) )); then
            echo "❌ Bundle size grew $GROWTH_PCT% (${GROWTH} bytes)"
            echo "Check if new dependencies are necessary"
            exit 1
          fi
```

**Guarantees**:
- ✅ Budget alert at 50%, 80%, 100%
- ✅ Auto-disable expensive services if exceeded
- ✅ Daily cost report (Slack)
- ✅ PR blocked if adding expensive API without optimization
- ✅ N+1 query detection
- ✅ Bundle size growth monitoring

---

### 12.3.18 Incident Response Playbook (Automated Runbooks)

**Critical Context**: When something breaks in production, LLM needs clear and automatic instructions. Playbook reduces MTTR (Mean Time To Recovery).

**Incident Types & Automated Response**:

#### Incident 1: High Error Rate (>1%)
```yaml
# .github/workflows/incident-high-error-rate.yml
name: Incident - High Error Rate

on:
  repository_dispatch:
    types: [high_error_rate]

jobs:
  auto-remediate:
    runs-on: ubuntu-latest
    steps:
      - name: Create incident
        run: |
          INCIDENT_ID=$(date +%Y%m%d-%H%M%S)
          echo "🚨 INCIDENT $INCIDENT_ID: High error rate detected"
          echo "ERROR_RATE=${{ github.event.client_payload.error_rate }}" >> incident.log
      
      - name: Automatic rollback
        run: |
          echo "Rolling back to last known good version..."
          kubectl rollout undo deployment/backend
          
          # Wait for rollout
          kubectl rollout status deployment/backend --timeout=5m
      
      - name: Verify error rate decreased
        run: |
          sleep 120  # Wait 2 min for metrics
          
          NEW_ERROR_RATE=$(curl https://api.pescaria.app/metrics | jq '.error_rate')
          
          if (( $(echo "$NEW_ERROR_RATE < 0.01" | bc -l) )); then
            echo "✅ Rollback successful. Error rate: $NEW_ERROR_RATE"
          else
            echo "❌ Rollback failed. Escalating to manual intervention."
            exit 1
          fi
      
      - name: Notify Slack
        run: |
          curl -X POST $SLACK_WEBHOOK -d "{
            'text': '✅ Incident $INCIDENT_ID resolved: Automatic rollback successful',
            'attachments': [{
              'color': 'good',
              'text': 'Error rate back to normal: $NEW_ERROR_RATE'
            }]
          }"
      
      - name: Create postmortem template
        run: |
          cat > postmortem-$INCIDENT_ID.md << EOF
          # Postmortem - $INCIDENT_ID
          
          ## Incident Summary
          - **Date**: $(date)
          - **Duration**: X minutes
          - **Impact**: Y users affected
          - **Root Cause**: TBD (analyze Sentry errors + logs)
          
          ## Timeline
          - HH:MM - High error rate detected (>1%)
          - HH:MM - Automatic rollback initiated
          - HH:MM - Rollback completed, error rate normalized
          
          ## Root Cause Analysis
          TODO: Analyze error logs from Sentry
          
          ## Action Items
          - [ ] Identify root cause from logs
          - [ ] Add regression test to prevent recurrence
          - [ ] Update documentation if needed
          EOF
          
          # Create GitHub Issue
          gh issue create \
            --title "Postmortem: $INCIDENT_ID (High Error Rate)" \
            --body "$(cat postmortem-$INCIDENT_ID.md)" \
            --label "incident,postmortem"
```

#### Incident 2: Database Connection Pool Exhausted
```yaml
# .github/workflows/incident-db-pool-exhausted.yml
name: Incident - DB Pool Exhausted

on:
  repository_dispatch:
    types: [db_pool_exhausted]

jobs:
  auto-remediate:
    runs-on: ubuntu-latest
    steps:
      - name: Increase connection pool size
        run: |
          kubectl set env deployment/backend \
            DB_POOL_SIZE=50  # Increase from 20 to 50
          
          kubectl rollout status deployment/backend
      
      - name: Identify slow queries
        run: |
          # Query RDS for slow queries (last 1 hour)
          aws rds describe-db-log-files \
            --db-instance-identifier pescaria-db \
            --filename-contains slowquery
          
          # Download and analyze
          aws rds download-db-log-file-portion \
            --db-instance-identifier pescaria-db \
            --log-file-name slowquery/postgresql.log.2024-02-12-15 \
            --output text > slow_queries.log
          
          # Extract top 10 slowest
          cat slow_queries.log | grep -E 'duration: [0-9]+' | \
            sort -t: -k2 -nr | head -10 > top_slow_queries.txt
      
      - name: Create optimization issue
        run: |
          gh issue create \
            --title "Optimize slow queries (DB pool exhaustion incident)" \
            --body "$(cat top_slow_queries.txt)" \
            --label "performance,database"
```

#### Incident 3: API Response Time Spike
```yaml
# .github/workflows/incident-slow-api.yml
name: Incident - Slow API

on:
  repository_dispatch:
    types: [slow_api]

jobs:
  auto-remediate:
    runs-on: ubuntu-latest
    steps:
      - name: Identify slow endpoint
        run: |
          SLOW_ENDPOINT=$(curl https://grafana.pescaria.app/api/query?query=slowest_endpoint | jq -r '.endpoint')
          echo "Slowest endpoint: $SLOW_ENDPOINT"
      
      - name: Enable aggressive caching
        run: |
          kubectl set env deployment/backend \
            CACHE_TTL_FEED=3600  # Increase from 1h to 1h (temporary)
          
          # Enable CDN caching for feed endpoint
          aws cloudfront update-distribution \
            --id $DISTRIBUTION_ID \
            --distribution-config file://cdn-config-aggressive-cache.json
      
      - name: Scale up backend
        run: |
          kubectl scale deployment/backend --replicas=5  # Scale from 2 to 5
          
          kubectl rollout status deployment/backend
      
      - name: Monitor improvements
        run: |
          sleep 300  # Wait 5 min
          
          NEW_P95=$(curl https://grafana.pescaria.app/api/query?query=p95_latency | jq -r '.value')
          
          if (( $(echo "$NEW_P95 < 500" | bc -l) )); then
            echo "✅ Performance restored. P95: ${NEW_P95}ms"
          else
            echo "⚠️ Performance still degraded. Manual investigation needed."
          fi
```

**Incident Severity Levels**:

| Level | MTTR Target | Auto-Remediation | Example |
|-------|------------|------------------|---------|
| **P0 - Critical** | <15 min | Yes (rollback) | Error rate >5%, app down |
| **P1 - High** | <30 min | Yes (scale up, cache) | P95 >1s, DB pool exhausted |
| **P2 - Medium** | <2 hours | Partial (alerts) | Elevated error rate 1-3% |
| **P3 - Low** | <24 hours | No (manual) | Minor UI glitch, slow admin |

**Custo**: R$0 (GitHub Actions + AWS Lambda FREE tier)

---

**Total Cost**: R$0/month (all FREE tier or open-source)

---

## 13. LLM Development Requirements

**This project is 100% developed by AI agents (LLMs)**. All code, tests, documentation, and infrastructure are generated and maintained by LLMs.

### Critical Quality Gates for AI-Generated Code

| Requirement | Purpose | Enforcement |
|-------------|---------|-------------|
| **SonarQube ≥80% coverage** | Ensure comprehensive test coverage | PR blocked if fails |
| **E2E tests pass** | Verify actual user flows work | PR blocked if fails |
| **Visual regression tests** | Catch UI breakage | PR blocked if fails |
| **Lighthouse CI score ≥90** | Ensure performance/accessibility | PR blocked if fails |
| **Git hooks (pre-commit)** | Auto-format, lint, type-check | Prevents bad commits |
| **Contract tests pass** | API compatibility maintained | PR blocked if fails |
| **Accessibility tests ≥95** | WCAG 2.1 AA compliance | PR blocked if fails |

### Why These Are Critical for LLMs

**Problem**: LLMs may generate code that compiles and passes unit tests, but breaks the actual UI/UX.

**Solution**: Multi-layered testing pyramid:
1. **Unit tests** (70%) - Fast, test logic
2. **Integration tests** (20%) - Test component interactions
3. **E2E tests** (10%) - Test actual user flows with real browser/device
4. **Visual regression** - Catch UI layout breakage
5. **Performance tests** - Catch slowdowns
6. **Accessibility tests** - Catch a11y regressions

### Automated Review Dashboard

Instead of human code review, automated quality dashboard displays:
- SonarQube Code Quality score
- Test coverage percentage
- E2E test pass rate
- Visual regression diff count
- Lighthouse performance/accessibility scores
- Security vulnerabilities (Snyk scan)

**Merge criteria**: ALL automated checks must pass (no human approval needed).

---

## 14. Sprint 0 Checklist (Infrastructure Setup)

**⚠️ IMPORTANT**: This section describes AWS/cloud infrastructure setup for **FUTURE DEPLOYMENT ONLY** (after MVP is complete and tested locally).

**For current Sprint 0 (v2.7 - LOCAL DEVELOPMENT FIRST)**, see section 1.2 "Development Strategy: 100% LOCAL FIRST" which uses:
- Docker Compose (PostgreSQL, Redis, MinIO, Mailpit)
- Zero cloud costs during development
- Deploy to cloud ONLY when MVP is 100% complete

**This checklist below is for reference when transitioning from local → cloud deployment.**

---

**Goal**: Prepare cloud infrastructure AFTER local MVP is complete and validated.

**⚠️ BOOTSTRAP CONSTRAINT: Maximize AWS Free Tier (R$0-50/month target)**

- [ ] **AWS Account Setup**
  - [ ] Create AWS Organization account
  - [ ] **CRITICAL**: Set up budget alerts at R$25, R$40, R$50/month (NOT R$500!)
  - [ ] Configure auto-shutdown expensive services if budget exceeded
  - [ ] Create IAM roles (least privilege)
  - [ ] Enable CloudTrail (audit logging)
  - [ ] **Verify Free Tier eligibility** (12 months from account creation)

- [ ] **Database (FREE TIER FOCUS)**
  - [ ] Provision RDS PostgreSQL 15.4 **db.t2.micro** (NOT db.t3.large!)
  - [ ] **FREE**: 750 hours/month (single-AZ sufficient for MVP)
  - [ ] **FREE**: 20GB storage (sufficient for 10K users)
  - [ ] Install PostGIS extension
  - [ ] Create database users (app, readonly, admin)
  - [ ] Configure automated backups (7-day retention FREE, 30-day paid)
  - [ ] Security groups: only ECS can access
  - [ ] **DEFER Multi-AZ until post-validation** (adds R$400/month)
  - [ ] Document Recovery Plan (FREE tier limitations: RPO ~1h, RTO ~4h)

- [ ] **Storage (FREE TIER FOCUS)**
  - [ ] Create S3 buckets (uploads, backups, logs)
  - [ ] **FREE**: 5GB storage, 20K GET, 2K PUT requests/month
  - [ ] Enable versioning (within free tier)
  - [ ] Lifecycle: Glacier after 90 days (saves cost)
  - [ ] **DEFER CloudFront until >10K DAU** (MVP uses S3 direct)
  - [ ] **DEFER cross-region replication** (adds transfer cost)
  - [ ] Set up CORS for mobile app uploads
  - [ ] Monitor S3 usage: alert if >4GB (90% of free tier)

- [ ] **Cache & Session (SELF-HOSTED FREE)**
  - [ ] **SKIP ElastiCache** (R$200/month - unnecessary for MVP)
  - [ ] Deploy Redis via Docker container in ECS (R$0 additional)
  - [ ] Configure Redis persistence (RDB snapshots)
  - [ ] Document: migrate to ElastiCache only if >50K MAU

- [ ] **Disaster Recovery (FREE TIER COMPATIBLE)**
  - [ ] Test RDS snapshot restore (FREE tier allows snapshots)
  - [ ] **SKIP** cross-region replication (adds costs)
  - [ ] Document restoration SLA (FREE tier: ~4h RTO acceptable)
  - [ ] Monthly DR drill: restore snapshot to test DB

- [ ] **Compute (MINIMIZE COSTS)**
  - [ ] Create ECS cluster (Fargate)
  - [ ] Build Docker image for NestJS backend + Redis sidecar
  - [ ] Push to AWS ECR (container registry)
  - [ ] Create ALB (Application Load Balancer)
  - [ ] **Configure minimal auto-scaling**: min 2, max 5 tasks (NOT 10!)
  - [ ] **Use smallest instance**: 512 CPU, 1GB RAM (NOT 1 vCPU, 2GB)
  - [ ] **Consider Spot instances** (70% desconto se viável)
  - [ ] Monitor Fargate costs: target <R$50/month

- [ ] **CI/CD**
  - [ ] Set up GitHub Actions workflows (test, build, deploy)
  - [ ] Configure secrets (AWS credentials, DB password)
  - [ ] Test deploy to staging environment
  - [ ] Set up blue/green deployment strategy

- [ ] **SonarQube (Code Quality Gate)**
  - [ ] Create SonarCloud account (or self-hosted instance)
  - [ ] Create 2 projects (backend, mobile)
  - [ ] Generate `SONAR_TOKEN` and add to GitHub Secrets
  - [ ] Create `sonar-project.properties` files
  - [ ] Update GitHub Actions workflows with SonarCloud scan
  - [ ] Configure quality gate (≥80% coverage, 0 critical issues)
  - [ ] Test scan with sample commit
  - [ ] Add SonarCloud badges to README.md
  - [ ] Document workflow in SONARQUBE_SETUP.md

- [ ] **E2E Testing (Prevents "Tests Pass, App Broken" Problem) - MANDATORY**
  - [ ] Install Playwright for backend E2E tests
  - [ ] Setup Flutter integration tests for mobile
  - [ ] Install Maestro CLI (optional, for simple smoke tests)
  - [ ] Seed E2E test database (100 users, 1000 catches, 50 fishing spots)
  - [ ] Write critical flow E2E test (signup → upload catch → view feed)
  - [ ] Write smoke tests (health check, homepage, feed, map, search)
  - [ ] Add E2E tests to GitHub Actions workflow
  - [ ] Configure failure notifications (Slack webhook)
  - [ ] Test E2E suite runs successfully in CI/CD
  - [ ] Document in E2E_TESTING_GUIDE.md

- [ ] **Visual Regression Testing - MANDATORY (Critical for LLM-developed UI)**
  - [ ] Setup Percy for web/backend OR Flutter golden tests for mobile
  - [ ] Configure baseline screenshots for:
    - [ ] Feed page (empty, with posts, loading states)
    - [ ] Catch upload flow (form, preview, success)
    - [ ] Profile page (own profile, other user)
    - [ ] Map view (markers, clustering, info window)
    - [ ] Booking flow (calendar, payment, confirmation)
  - [ ] Add visual regression to GitHub Actions (PR blocking)
  - [ ] Document acceptable visual diff threshold (5% pixels)
  - **Rationale**: LLMs may break CSS/layout without realizing. Screenshots catch this.

- [ ] **Performance & Accessibility Testing - MANDATORY**
  - [ ] Setup Lighthouse CI (performance, accessibility, best practices, SEO)
  - [ ] Configure performance budgets:
    - [ ] First Contentful Paint <1.8s
    - [ ] Time to Interactive <3.8s
    - [ ] Largest Contentful Paint <2.5s
    - [ ] Cumulative Layout Shift <0.1
    - [ ] Total bundle size <200KB (gzipped)
  - [ ] Configure accessibility requirements:
    - [ ] Lighthouse a11y score ≥95
    - [ ] WCAG 2.1 AA compliance
    - [ ] Color contrast ratio ≥4.5:1
    - [ ] Keyboard navigation works (no mouse)
    - [ ] Screen reader compatible (ARIA labels)
  - [ ] Add Lighthouse CI to GitHub Actions (PR blocking)
  - **Rationale**: LLMs may generate slow/inaccessible code without noticing.

- [ ] **Contract Testing (API Compatibility) - MANDATORY**
  - [ ] Install Pact or similar contract testing tool
  - [ ] Define API contracts (request/response schemas)
  - [ ] Generate contract tests from OpenAPI spec
  - [ ] Run contract tests on every API change (PR blocking)
  - **Rationale**: LLMs may break API contracts accidentally. Contract tests catch this.

- [ ] **Monitoring**
  - [ ] Install Sentry (backend error tracking)
  - [ ] Configure Firebase Crashlytics (mobile)
  - [ ] Set up CloudWatch dashboards (CPU, memory, latency, errors)
  - [ ] Configure PagerDuty alerts (on-call rotation)
  - [ ] Setup APM (Grafana + Prometheus self-hosted - FREE)
    - [ ] Track endpoint latency (p50, p95, p99)
    - [ ] Monitor database query performance (slow queries >1s)
    - [ ] Alert on error rate spikes (>1% em 5 minutos)
  - [ ] Configure Slack webhook for critical alerts
    - [ ] Production errors (via Sentry integration)
    - [ ] Deployment notifications (GitHub Actions)
    - [ ] Performance degradation (APM alerts)
    - [ ] Quality gate failures (SonarQube)

- [ ] **Health Checks & Observability**
  - [ ] Implement detailed health check endpoint (GET /health)
    - [ ] Database connection (PostgreSQL ping)
    - [ ] Redis connection (ping)
    - [ ] External APIs (PagBank, Mapbox, Cloudinary health)
    - [ ] Disk space, memory usage
  - [ ] Setup structured logging (Winston + CloudWatch)
    - [ ] JSON format (timestamp, level, message, context)
    - [ ] Correlation IDs (trace requests across services)
    - [ ] Log levels: ERROR, WARN, INFO, DEBUG
  - [ ] Configure cache strategy
    - [ ] Redis for hot data (feed last 100 posts, user sessions)
    - [ ] TTL: 1h feed, 24h user profile, 15min leaderboards
    - [ ] Cache invalidation on mutations (update/delete user → clear cache)

- [ ] **External Services**
  - [ ] Sign up for Firebase (Auth + Analytics)
  - [ ] Sign up for PagBank (payment processing)
  - [ ] Sign up for Mapbox (maps API key)
  - [ ] Sign up for Cloudinary (image AI)
  - [ ] Install Unleash self-hosted (feature flags) - FREE alternative to LaunchDarkly
  - [ ] Setup Grafana + Prometheus (APM) - FREE alternative to New Relic/Datadog
  - [ ] Test API integrations (sandbox environments)

- [ ] **Code Quality Automation (Git Hooks) - MANDATORY**
  - [ ] Install Husky: `npm install -D husky && npx husky-init`
  - [ ] Install lint-staged: `npm install -D lint-staged`
  - [ ] Configure pre-commit hook (`.husky/pre-commit`):
    - [ ] ESLint check (auto-fix when possible)
    - [ ] Prettier format (auto-format all staged files)
    - [ ] TypeScript type check (tsc --noEmit)
    - [ ] Run unit tests for changed files only
    - [ ] Validate no TODO/FIXME in staged files
  - [ ] Configure pre-push hook (`.husky/pre-push`) - **NEW v2.6**:
    - [ ] Full unit test suite (not just changed files)
    - [ ] Integration tests (critical paths)
    - [ ] Check test coverage (must be ≥80%)
    - [ ] Mutation testing sample (10% of files)
    - [ ] Build check (ensure no build errors)
  - [ ] Configure commit-msg hook (`.husky/commit-msg`):
    - [ ] Enforce conventional commits (feat:, fix:, docs:, etc.)
    - [ ] Reject commits with TODO/FIXME in staged files
  - [ ] Add lint-staged config to package.json:
    ```json
    "lint-staged": {
      "*.{ts,tsx}": ["eslint --fix", "prettier --write"],
      "*.{json,md}": ["prettier --write"]
    }
    ```
  - [ ] Test hooks: `git commit -m "test: verify pre-commit hooks"`
  - [ ] Test pre-push: `git push` (should run full suite)
  - **Rationale**: Prevent bad code from entering repository, enforce standards automatically, reduce code review time by 40%, critical for LLM-developed code quality. **Pre-push hook garante que TODOS os testes passam antes de push, sem precisar LLM pedir.**

- [ ] **Local Development**
  - [ ] Docker Compose setup (Postgres + Redis + LocalStack + backend)
  - [ ] Seed database with test data (100 users, 1000 catches, 50 spots)
  - [ ] Document local setup in README.md
  - [ ] Share environment variables template (.env.example)
  - [ ] Create LLM onboarding guide (setup context em <5 min)

- [ ] **MCP Integration (Model Context Protocol) - MANDATORY**
  - [ ] Install MCP SDK (`npm install @modelcontextprotocol/sdk`)
  - [ ] Setup MCP Docker Server (4 horas)
    - [ ] Configure `@modelcontextprotocol/server-docker`
    - [ ] Test: "List running containers", "Show backend logs last 10 min"
    - [ ] Add to VS Code workspace (`.vscode/mcp-servers.json`)
  - [ ] Setup MCP PostgreSQL Server (16 horas)
    - [ ] Create read-only database user for MCP (`mcp_readonly`)
    - [ ] Implement custom MCP server (natural language → SQL)
    - [ ] Test: "How many users registered today?", "Show catches with fraud_score > 70"
    - [ ] Configure connection pooling and query timeouts
  - [ ] Setup MCP SonarQube Server (8 horas)
    - [ ] Configure `@modelcontextprotocol/server-sonarqube`
    - [ ] Test: "Qual o coverage atual?", "Mostre code smells críticos"
    - [ ] Integrate with local SonarQube instance
  - [ ] Document MCP usage in README.md (section "AI Development Tools")
  - **Benefits**: 60% faster troubleshooting, accelerated onboarding, R$83K/year savings
  - **Decision**: Complete setup in Sprint 0 (28h total). All work will be done by LLMs, so MCP is essential from the start.

**Sprint 0 Duration**: 2 weeks  
**Acceptance Criteria**: Backend API deployed to staging, mobile app can connect and fetch data, backups tested and working, Git hooks configured, MCP setup complete.

---

## 14.5 LLM Development Workflow

**IMPORTANT**: This project is 100% developed by LLMs. Follow this workflow for maximum efficiency.

**📖 COMPREHENSIVE GUIDE**: See [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md) for:
- Which files to load as LLM context for each task type
- Sprint-by-sprint workflow (Sprint 0-10)
- LLM prompt engineering best practices (good vs bad prompts)
- Daily development checklist
- Common problems & solutions
- Developer experience optimizations (pre-commit hooks, hot reload, AI code review)
- Performance tips, security best practices, Git workflow

**Quick Summary**:

### Phase 1: Environment Setup (Sprint 0)
1. **Configure MCP first** (28h): Docker + PostgreSQL + SonarQube servers
2. **Setup Git hooks**: Husky + lint-staged (auto-format, lint, test before commit)
3. **Verify tooling**: SonarQube, pre-commit hooks, E2E tests all working
4. **Read documentation**: MAIN.md → PRD → Database Design → Coding Standards

### Phase 2: Feature Development
1. **Understand requirements**: Read PRD, check NFRs, verify acceptance criteria
2. **Use MCP for context**: Query database ("show users table schema"), check logs ("show backend errors last hour")
3. **Write tests first** (TDD): Unit tests → Implementation → Integration tests → E2E tests
4. **Use standardized error codes**: All errors must use ErrorCodes registry (AUTH_001, DB_002, etc.)
5. **Document APIs**: All endpoints must have Swagger/OpenAPI decorators
6. **Verify quality**: SonarQube >80% coverage, no critical issues, pre-commit hooks passing

### Phase 3: Troubleshooting
1. **Check error codes first**: Standardized codes make debugging 60% faster
2. **Use MCP for queries**: "Show fraud_score > 70 catches", "List users created today"
3. **Check APM dashboards**: New Relic/Datadog for slow queries, high error rates
4. **Review logs**: CloudWatch structured logs with correlation IDs

### Phase 4: Deployment
1. **Feature flags**: New features behind flags (gradual rollout)
2. **Blue/green deployment**: ECS deploys new version, switches traffic if healthy
3. **Monitor metrics**: APM alerts, error rates, response times
4. **Rollback ready**: One-click revert if issues detected

**Key Principles for LLM Development**:
- ✅ **Test-Driven**: Write tests before implementation
- ✅ **Error codes**: Use standardized codes (easier to grep, debug, monitor)
- ✅ **MCP-first**: Use natural language queries instead of manual DB/Docker commands
- ✅ **Documentation**: Keep Swagger/OpenAPI up-to-date (LLMs can read it)
- ✅ **Incremental**: Small commits, frequent deploys, gradual rollouts
- ❌ **No shortcuts**: No skipping tests, no hardcoded values, no TODO comments in production

---

## 15. FAQ

**Q: Why English naming if the app is for Brazil?**  
A: International standards, easier for LLM code generation, no special characters (`ç`, `ã`) that confuse tokenizers, future scalability (Latin America expansion), avoids bugs with encoding/collation.

**Q: Why Flutter instead of React Native?**  
A: Better performance (compiled to native ARM code), excellent UI toolkit (Material/Cupertino), strong geospatial libraries (flutter_map, geolocator), single codebase for iOS/Android/Web, null-safe Dart 3.0.

**Q: Why PostgreSQL instead of MongoDB?**  
A: ACID compliance (critical for payments/bookings), PostGIS for geospatial queries (native geography types), mature ecosystem, TypeORM support, better for relational data (users → catches → species).

**Q: Why NestJS instead of Express?**  
A: TypeScript-first (type safety), modular architecture (scalability), dependency injection (testability), built-in validation (class-validator), OpenAPI/Swagger auto-generation.

**Q: Free tier has full features? How do you make money?**  
A: Commission-based revenue (51% from bookings, 25% from B2B subscriptions, 13% premium users, 11% ads). **Transactional marketplace deferred to Phase 2** - MVP has catalog only (shops list for free or R$149/month premium, users contact directly via WhatsApp). Free tier drives user growth → more pesqueiros join → more bookings → more revenue. Premium tier is convenience, not necessity.

**Q: What if Fishbrain enters Brazil?**  
A: First-mover advantage (6-month head start), local partnerships (pesqueiros, tackle shops), Portuguese-first UX, commission model (vs their paywall), community trust (anti-fraud system).

**Q: How do you prevent fraud?**  
A: 7-layer validation (EXIF, AI, consistency, behavioral, community, video, automated AI review). Competition catches require video proof + automated AI verification. Penalties escalate (warning → 30-day ban → permanent ban).

**Q: Is gamification mandatory?**  
A: No. Default OFF. Users opt-in to "Competitive Mode" in settings. Rankings tab only visible if opted-in. Respects casual anglers who don't want XP bars/leaderboards.

**Q: What is MCP and why use it?**  
A: Model Context Protocol allows LLMs to interact with tools (Docker, PostgreSQL, SonarQube, AWS) via natural commands. Accelerates troubleshooting 60%, enables natural language queries, saves ~8h/week of context. Complete setup in Sprint 0: Docker (4h) + PostgreSQL (16h) + SonarQube (8h) = 28 hours. ROI: 28h investment, 192h savings over the project (6 months). Since all work is done by LLMs, MCP is essential from the start. See [docs/planning/02-prd.md](docs/planning/02-prd.md) section NFR-OPS-003 for technical details.

---

## 16. External Links

- **GitHub Repo**: https://github.com/matncb/pescaria-app
- **Figma Designs**: [TBD]
- **API Docs (Staging)**: https://staging-api.pescaria.app/docs
- **Trello Board**: [TBD]
- **Slack Channel**: #pescaria-app
- **AWS Console**: https://console.aws.amazon.com
- **SonarCloud**: https://sonarcloud.io/organizations/matncb
- **MCP Documentation**: https://modelcontextprotocol.io

---

## 17. Development Workflow

**📖 COMPLETE GUIDE**: See [DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md)

This comprehensive guide contains:
- ✅ **Quick Start Checklist**: First-time setup (30min) + daily routine (5min)
- ✅ **Context Loading Strategy**: Which files to load as LLM context for each task type
- ✅ **Sprint-by-Sprint Workflow**: Detailed steps for Sprint 0 (infrastructure) through Sprint 10 (features)
- ✅ **LLM Prompt Engineering**: Best practices with good vs bad prompt examples
- ✅ **Daily Development Checklist**: What to do every coding session, before ending session
- ✅ **Common Problems & Solutions**: 8 common issues with step-by-step fixes
- ✅ **Developer Experience Tools**: Pre-commit hooks, AI code review, hot reload optimization
- ✅ **Performance Tips**: Backend (Redis caching, database indexes) + Frontend (ListView.builder, CachedNetworkImage)
- ✅ **Security Best Practices**: Environment variables, input validation, XSS prevention
- ✅ **Git Workflow**: Branch strategy, commit guidelines, PR checklist

**Quick Links**:
- **How to start Sprint 0**: [DEVELOPMENT_WORKFLOW.md Section 3.0](DEVELOPMENT_WORKFLOW.md#sprint-0-infrastructure-setup-weeks-1-2)
- **Which files to load**: [DEVELOPMENT_WORKFLOW.md Section 2](DEVELOPMENT_WORKFLOW.md#2-which-files-to-load-as-llm-context)
- **LLM prompt examples**: [DEVELOPMENT_WORKFLOW.md Section 4](DEVELOPMENT_WORKFLOW.md#4-llm-prompt-engineering-best-practices)
- **Troubleshooting**: [DEVELOPMENT_WORKFLOW.md Section 7](DEVELOPMENT_WORKFLOW.md#7-common-problems--solutions)

**⚠️ IMPORTANT**: DO NOT create separate Sprint implementation documents. Work directly in code with LLM assistance following the workflow guide.

---

## Approval and Updates

**Approved By**: Automated Quality Gates (SonarQube + E2E + Visual Regression + Lighthouse CI + Mutation + Load + Snapshot + Regression + Performance Budget + Dependency Audit)  
**Date**: February 13, 2026  
**Last Major Revision**: February 13, 2026 (v2.7: LLM-first local development edition - mandatory LLM configuration, 100% LOCAL development strategy, no cloud until MVP complete, updated all planning docs)  
**Next Review**: Quarterly automated quality audit

**Change Log**:
- 2026-02-13 v2.7: LLM-assisted development MANDATORY (GitHub Copilot/Cursor configuration files mandatory), 100% LOCAL development first (Docker: PostgreSQL, Redis, MinIO, Mailpit, no AWS until MVP ready), updated all docs to v2.7, infrastructure cost R$0/month during development
- 2026-02-12 v2.6: Added snapshot testing (API breaking changes prevention), regression testing database (historical bugs never return), performance budgets (bundle <5MB, queries <100ms, memory <512MB), automated dependency audits (Snyk + dependabot + OWASP daily/weekly scans), API versioning & backward compatibility (/api/v1 → /api/v2, 6-month deprecation), UAT automation (2 real user scenarios), A/B testing framework (Unleash + analytics), observability avançada (structured JSON logs, distributed tracing with Jaeger, error enrichment with Sentry, RED metrics in Grafana), zero-downtime database migrations (expand-migrate-contract pattern for safe schema changes), smart features & ML roadmap (SQL → scikit-learn → TensorFlow progressive enhancement). Total: 12 testing layers + 5 quality guardrails + observability stack. Budget: R$0/month (all FREE tools)
- 2026-02-12 v2.5: Added mutation testing (Stryker, molto_mutants), property-based testing (fast-check), load testing (k6), smoke testing, automated code review (CodeRabbit, DeepSource), comprehensive growth & engagement strategy (15 features: onboarding, notifications, referral program, seasonal campaigns, progressive disclosure, B2B analytics), removed all "teams" references, renamed "Approval" sections to "Quality Gates Validation"
- 2026-02-12 v2.4: Added canary deployments, automated rollback triggers, synthetic monitoring, session replay, chaos engineering, removed last team references
- 2026-02-12 v2.3: Bootstrap strategy, budget reduced 98% (R$439K → R$0.84K-1.8K Year 1 FREE tier), free tools only
- 2026-02-12 v2.2: Refactored for LLM development, added visual regression + Lighthouse CI + contract testing (mandatory)
- 2026-02-12 v2.1: Removed team structure, added AI Development Requirements section
- 2026-02-12 v2.0: Changed Layer 7 fraud validation from manual to automated AI review
- 2026-02-01: Initial MAIN.md v2.0 (Planning restart)

---

**Need help? Check MAIN.md first. All automated quality checks documented here.**
