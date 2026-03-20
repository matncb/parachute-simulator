# Development Workflow Guide - Pescaria App

**Version**: 2.7  
**Last Updated**: February 13, 2026  
**Purpose**: Step-by-step guide for LLM-assisted development

---

## ⚠️ CRITICAL: Read This First

**Planning v2.7 is COMPLETE.** DO NOT create separate Sprint implementation documents.

**Work directly in code** using LLMs (GitHub Copilot/Cursor) to generate actual implementation.

This guide explains HOW to use the planning documents to build the application efficiently.

---

## 1. Quick Start Checklist

### First-Time Setup (30 minutes)

1. ✅ Clone repository: `git clone https://github.com/matncb/pescaria-app.git`
2. ✅ Install dependencies: `npm install` (backend), `flutter pub get` (mobile)
3. ✅ Start local services: `docker-compose up -d`
4. ✅ Configure LLM: Load [.github/copilot-instructions.md](.github/copilot-instructions.md) in GitHub Copilot settings
5. ✅ Verify setup: `npm run test` (backend), `flutter test` (mobile)

### Every Coding Session (5 minutes)

1. ✅ Pull latest changes: `git pull origin main`
2. ✅ Start services: `docker-compose up -d` (if not running)
3. ✅ Check [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3 for next feature to implement
4. ✅ Load relevant planning docs as LLM context (see Section 2 below)
5. ✅ Code → Test → Commit → Repeat

---

## 2. Which Files to Load as LLM Context?

**Context loading strategy: Load ONLY what you need for the current task.**

### 2.1 For ALL Development Tasks

**ALWAYS LOAD**:
1. [MAIN.md](MAIN.md) - Master reference (4024 lines - use sections, not full file)
2. [.github/copilot-instructions.md](.github/copilot-instructions.md) - LLM configuration (692 lines)
3. [docs/standards/CODING_STANDARDS.md](docs/standards/CODING_STANDARDS.md) - Code patterns (420 lines)
4. [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md) - Testing requirements (390 lines)

**💡 Tip**: Use file sections instead of loading entire files. Example: "Load docs/planning/02-prd.md Section 3 (Core Features)"

### 2.2 For Infrastructure/Sprint 0

**ADD TO CONTEXT**:
- [docs/standards/DOCKER.md](docs/standards/DOCKER.md) - Local services setup
- [docs/standards/SONARQUBE_SETUP.md](docs/standards/SONARQUBE_SETUP.md) - Quality gates
- [MAIN.md](MAIN.md) Section 14 (Sprint 0 Checklist)

**Example Workflow**:
```
Step 1: Load DOCKER.md + MAIN.md Section 14.1
Prompt: "Generate docker-compose.yml with PostgreSQL 15+PostGIS, Redis 7, MinIO, Mailpit"

Step 2: Load CODING_STANDARDS.md
Prompt: "Create NestJS project boilerplate with TypeORM, JWT auth, validation pipes"

Step 3: Load TESTING_PROTOCOL.md
Prompt: "Set up Jest testing infrastructure with 80% coverage requirement"
```

### 2.3 For Backend Development

**ADD TO CONTEXT**:
- [docs/planning/03-database-design.md](docs/planning/03-database-design.md) - Database schema
- [docs/planning/02-prd.md](docs/planning/02-prd.md) - Requirements (specific sections only)

**Example Workflow** (Sprint 1 - User Authentication):
```
Load Context:
- docs/planning/02-prd.md Section 3 (Core Features)
- docs/planning/03-database-design.md Table 1 (users)
- CODING_STANDARDS.md Section "Service Pattern"

Prompt: "Implement UserService with createUser(), login(), JWT generation following docs/standards/CODING_STANDARDS.md patterns. Include bcrypt password hashing, input validation with class-validator, unit tests with AAA pattern covering happy path + error cases."
```

### 2.4 For Frontend Development

**ADD TO CONTEXT**:
- [docs/standards/DESIGN_SYSTEM.md](docs/standards/DESIGN_SYSTEM.md) - UI components, colors, typography
- [docs/EXECUTIVE_OVERVIEW.md](docs/EXECUTIVE_OVERVIEW.md) - User journey flows
- [docs/planning/02-prd.md](docs/planning/02-prd.md) - Feature requirements

**Example Workflow** (Login Screen):
```
Load Context:
- EXECUTIVE_OVERVIEW.md Section "2.1 New User Registration"
- DESIGN_SYSTEM.md Section "Colors" + "Typography" + "Form Components"
- CODING_STANDARDS.md Section "Flutter Widget Pattern"

Prompt: "Create LoginScreen widget following DESIGN_SYSTEM.md (AppColors.primary, AppTextStyles.heading1). Include email/password TextFields with validation, loading state during API call, error snackbar, navigate to HomeScreen on success. Use Riverpod for state management."
```

### 2.5 For E2E Tests

**ADD TO CONTEXT**:
- [docs/standards/E2E_TESTING_GUIDE.md](docs/standards/E2E_TESTING_GUIDE.md) - Playwright patterns
- [docs/EXECUTIVE_OVERVIEW.md](docs/EXECUTIVE_OVERVIEW.md) - User journey flows to test

**Example Workflow** (Registration E2E Test):
```
Load Context:
- E2E_TESTING_GUIDE.md Section "AAA Pattern"
- EXECUTIVE_OVERVIEW.md Section "2.1 New User Registration"

Prompt: "Write Playwright E2E test for user registration flow following E2E_TESTING_GUIDE.md. Test steps: 1) Navigate to signup, 2) Fill name/email/password, 3) Upload profile photo, 4) Submit form, 5) Verify redirect to onboarding screen. Include assertions for success message, JWT token in cookies, user data in database."
```

---

## 3. Sprint-by-Sprint Workflow

### Sprint 0: Infrastructure Setup (Weeks 1-2)

**Goal**: 100% local development environment ready

**Tasks** (in order):

#### 3.0.1 Docker Services (Day 1)
```
Load: DOCKER.md + MAIN.md Section 14.1

Prompt: "Generate docker-compose.yml with:
- PostgreSQL 15.3 + PostGIS 3.3 (port 5432, credentials: pescaria/pescaria_dev)
- Redis 7 (port 6379)
- MinIO (ports 9000/9001, S3-compatible)
- Mailpit (ports 1025/8025, SMTP testing)
Include volume mounts for data persistence, health checks, restart policies."

Validate: docker-compose up -d && docker ps (all 4 services running)
Commit: git commit -m "Sprint 0: Add docker-compose.yml with local services"
```

#### 3.0.2 Backend Boilerplate (Day 2-3)
```
Load: CODING_STANDARDS.md + TESTING_PROTOCOL.md

Prompt: "Create NestJS project with:
- TypeScript 5.0+, strict mode
- TypeORM 0.3+ with PostgreSQL connection
- JWT authentication module (passport-jwt)
- Class-validator for DTOs
- Swagger/OpenAPI documentation
- Jest testing setup (unit + integration + e2e)
- Environment variables (.env.example)
- Docker support (Dockerfile + .dockerignore)

Follow folder structure from CODING_STANDARDS.md Section 'Backend Architecture'."

Validate: 
- npm run test (all tests pass)
- npm run build (no TypeScript errors)
- curl http://localhost:3000/health (returns 200 OK)

Commit: git commit -m "Sprint 0: NestJS boilerplate with TypeORM and JWT"
```

#### 3.0.3 Frontend Boilerplate (Day 4-5)
```
Load: DESIGN_SYSTEM.md + CODING_STANDARDS.md (Flutter sections)

Prompt: "Create Flutter project with:
- Flutter 3.16+, Dart 3.2+
- Riverpod 2.0+ for state management
- Dio for HTTP client (base URL from env)
- flutter_secure_storage for JWT storage
- go_router for navigation
- flutter_dotenv for environment variables
- Initial folder structure: lib/{screens,widgets,services,models,providers}
- Theme setup with AppColors and AppTextStyles from DESIGN_SYSTEM.md

Include example HomeScreen with welcome message."

Validate:
- flutter test (all tests pass)
- flutter run (app launches, shows HomeScreen)

Commit: git commit -m "Sprint 0: Flutter boilerplate with Riverpod and Dio"
```

#### 3.0.4 Database Migrations (Day 6)
```
Load: docs/planning/03-database-design.md Table 1 (users)

Prompt: "Create TypeORM migration for users table:
- Columns: id (uuid primary key), email (unique), password_hash, name, phone, 
  cpf (unique), birth_date, gender, photo_url, created_at, updated_at
- Indexes: idx_users_email, idx_users_cpf
- Check constraint: email format validation

Also create User entity class matching the migration."

Validate:
- npm run migration:run (migration executes successfully)
- psql -d pescaria -c "\d users" (verify table structure)

Commit: git commit -m "Sprint 0: Add users table migration and entity"
```

#### 3.0.5 Pre-commit Hooks (Day 7)
```
Load: DEVELOPMENT_WORKFLOW.md Section 5 (Developer Experience)

Prompt: "Set up Husky + lint-staged for pre-commit automation:
- Install husky, lint-staged, prettier, eslint
- Configure .husky/pre-commit hook
- lint-staged: run prettier, eslint, jest on staged files
- Add npm scripts: lint, format, test:changed
- Create .prettierrc with project standards (2 spaces, single quotes, trailing commas)

Ensure pre-commit hook fails if tests fail or linting errors found."

Validate:
- Make a test commit with badly formatted code (should auto-format before commit)
- Make a commit with failing tests (should block commit)

Commit: git commit -m "Sprint 0: Add pre-commit hooks with Husky and lint-staged"
```

**Sprint 0 Complete Checklist**:
- ✅ All 4 Docker services running
- ✅ Backend responds to health check
- ✅ Frontend app launches and shows UI
- ✅ Database migrations applied
- ✅ Pre-commit hooks prevent bad commits
- ✅ All tests passing (backend + frontend)
- ✅ SonarQube configured and shows 0 issues

**Time**: 2 weeks (80 hours) | **Lines of Code**: ~5,000

---

### Sprint 1: Core Features (Weeks 3-4)

**Goal**: User authentication + Catch upload + Feed

Refer to [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3 (Core Features) for feature details. Follow same workflow pattern:

1. Load specific feature requirements
2. Generate code with LLM
3. Run tests (must pass with >80% coverage)
4. Commit immediately
5. Move to next feature

**Example** (User Authentication Feature):
```
Load Context:
- docs/planning/02-prd.md Section 3.1 (User Management)
- docs/planning/03-database-design.md Table 1 (users)
- CODING_STANDARDS.md Section "Service Pattern"

Prompt: "Implement POST /auth/signup endpoint:
1. Validate input with SignupDto (email, password, name, cpf)
2. Check if email/cpf already exists (throw ConflictException)
3. Hash password with bcrypt (10 rounds)
4. Create user in database with TypeORM
5. Generate JWT token (expires in 7 days)
6. Return { user, token }

Include unit tests covering: happy path, duplicate email, duplicate CPF, weak password rejection, invalid email format."

Validate:
- npm run test:cov (>80% coverage for auth module)
- curl -X POST http://localhost:3000/auth/signup -d '{"email":"test@test.com","password":"Test123!","name":"Test","cpf":"12345678901"}' (returns 201 Created)

Commit: git commit -m "Sprint 1: Implement user registration (POST /auth/signup)"
```

Repeat this pattern for all features in Sprint 1.

---

### Sprints 2-10: Feature Development

Follow same pattern documented in [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3 (Core Features).

**Key Principles**:
- ✅ ONE feature at a time
- ✅ Test BEFORE moving to next feature
- ✅ Commit AFTER each feature completes
- ✅ Load ONLY relevant context (don't overload LLM)
- ✅ Validate with quality gates (SonarQube, E2E tests)

---

## 4. LLM Prompt Engineering Best Practices

### 4.1 Good Prompts (Specific, Contextual, Testable)

#### Example 1: Backend Service
```
✅ GOOD:
"Generate UserService.createUser() method following docs/standards/CODING_STANDARDS.md Service Pattern.

Requirements:
- Input: CreateUserDto (email, password, name, cpf)
- Validation: Check duplicate email/cpf, throw ConflictException with 409 status
- Business logic: Hash password with bcrypt (10 rounds)
- Database: Save user with TypeORM, return User entity (exclude password_hash)
- Error handling: Catch QueryFailedError, log with this.logger.error()

Include unit tests with AAA pattern:
- Test 1: should create user successfully
- Test 2: should throw ConflictException if email exists
- Test 3: should throw ConflictException if CPF exists
- Test 4: should hash password before saving
- Test 5: should not return password_hash in response

Mock UserRepository with jest.mock()."
```

#### Example 2: Frontend Widget
```
✅ GOOD:
"Create CatchCard widget following docs/standards/DESIGN_SYSTEM.md.

Visual Requirements:
- Card elevation: 2, border radius: AppBorderRadius.md (12px)
- Header: User avatar (40px circle) + name (AppTextStyles.bodyMedium bold) + location (AppTextStyles.bodySmall gray600)
- Photo: Full-width catch image, aspect ratio 4:3, rounded corners
- Details: Species name + weight + length + timestamp
- Actions: Like button (heart icon) + comment button + share button
- Ripple effect on tap (InkWell)

Props:
- catch: Catch model (required)
- onTap: VoidCallback (optional)

Follow Flutter Widget Pattern from CODING_STANDARDS.md:
- StatelessWidget
- Private methods for building sections (_buildHeader, _buildPhoto, _buildDetails)
- Use SizedBox for spacing (AppSpacing.md = 16px)
- NetworkImage with loading placeholder (CircularProgressIndicator)

Include widget tests:
- Test 1: should render all catch details
- Test 2: should call onTap when card tapped
- Test 3: should show loading indicator while image loads"
```

#### Example 3: Database Migration
```
✅ GOOD:
"Create TypeORM migration for catches table following docs/planning/03-database-design.md Table 11.

Schema:
- id: UUID primary key, default gen_random_uuid()
- user_id: UUID foreign key → users(id) ON DELETE CASCADE
- species: VARCHAR(100) NOT NULL
- weight: INTEGER NOT NULL (weight in grams)
- length: INTEGER (length in cm, nullable)
- location_geo: GEOGRAPHY(Point, 4326) NOT NULL (PostGIS)
- photo_urls: JSONB NOT NULL (array of S3 URLs)
- validation_status: ENUM('pending', 'validated', 'verified', 'rejected') DEFAULT 'pending'
- fraud_score: INTEGER DEFAULT 0 (0-100)
- created_at: TIMESTAMP DEFAULT CURRENT_TIMESTAMP
- updated_at: TIMESTAMP DEFAULT CURRENT_TIMESTAMP

Indexes:
- idx_catches_user_id (user_id) for user feed queries
- idx_catches_created_at (created_at DESC) for chronological feed
- idx_catches_location_geo USING GIST (location_geo) for geospatial queries
- idx_catches_validation_status (validation_status) for moderation dashboard

Also generate Catch entity class with TypeORM decorators matching this schema."
```

### 4.2 Bad Prompts (Vague, No Context, Untestable)

```
❌ BAD:
"Create user code"
Why: Too vague, no context about which files to reference, no acceptance criteria

❌ BAD:
"Make a catch screen"
Why: Missing design system reference, no layout details, no state management pattern

❌ BAD:
"Add tests"
Why: Which tests? Unit/Integration/E2E? For which component? What should be tested?

❌ BAD:
"Fix the bug"
Why: Which bug? What is the expected vs actual behavior? Where is the bug located?
```

### 4.3 Prompt Structure Template

```
**Context**: [Which file(s) to reference]

**Task**: [What to build, specific component/function/endpoint]

**Requirements**:
- [Functional requirement 1]
- [Functional requirement 2]
- [Non-functional requirement: performance, security, etc]

**Implementation Details**:
- [Technology/library to use]
- [Pattern/architecture to follow]
- [Error handling strategy]

**Tests Required**:
- Test 1: [Scenario and expected outcome]
- Test 2: [Scenario and expected outcome]
- Test 3: [Edge case]

**Validation**:
- [How to verify the implementation works]
```

---

## 5. Developer Experience Optimizations

### 5.1 Pre-commit Automation (Mandatory for Sprint 0)

**Tools**: Husky + lint-staged + Prettier + ESLint

**Setup**:
```bash
npm install --save-dev husky lint-staged prettier eslint
npx husky install
npx husky add .husky/pre-commit "npx lint-staged"
```

**Configuration** (package.json):
```json
{
  "lint-staged": {
    "*.{ts,tsx}": [
      "prettier --write",
      "eslint --fix",
      "jest --findRelatedTests --bail"
    ],
    "*.{dart}": [
      "dart format",
      "flutter analyze"
    ]
  }
}
```

**Benefits**:
- ✅ Auto-format code on commit (no manual prettier runs)
- ✅ Auto-fix linting issues (missing semicolons, unused imports)
- ✅ Run only tests affected by changes (fast feedback)
- ✅ Block commits with failing tests (prevent breaking changes)

**Time Saved**: ~30 min/day (no manual formatting, fewer CI failures)

### 5.2 Conventional Commits (Mandatory for Sprint 0)

**Tool**: Commitlint

**Setup**:
```bash
npm install --save-dev @commitlint/cli @commitlint/config-conventional
echo "module.exports = {extends: ['@commitlint/config-conventional']}" > commitlint.config.js
npx husky add .husky/commit-msg 'npx --no -- commitlint --edit ${1}'
```

**Format**: `<type>(<scope>): <subject>`

**Types**:
- `feat`: New feature (Sprint 1: feat(auth): implement user registration)
- `fix`: Bug fix (fix(catch): validate EXIF data before upload)
- `docs`: Documentation (docs: update DEVELOPMENT_WORKFLOW.md)
- `test`: Tests only (test(user): add unit tests for UserService)
- `refactor`: Code refactoring (refactor(feed): optimize SQL query)
- `perf`: Performance improvements (perf(api): add Redis cache for feed)
- `chore`: Maintenance (chore: update dependencies)

**Examples**:
```bash
✅ git commit -m "feat(auth): add JWT authentication"
✅ git commit -m "fix(catch): prevent duplicate upload"
✅ git commit -m "test(user): add e2e tests for signup flow"
❌ git commit -m "fixed bug" (too vague)
❌ git commit -m "WIP" (not allowed in production branch)
```

**Benefits**:
- ✅ Auto-generate changelogs (conventional-changelog)
- ✅ Semantic versioning automation (standard-version)
- ✅ Better PR review (clear commit intent)
- ✅ Easier git bisect for bug hunting

### 5.3 VS Code Dev Containers (Optional but Recommended)

**Why**: 100% reproducible environment (no "works on my machine" issues)

**Setup** (.devcontainer/devcontainer.json):
```json
{
  "name": "Pescaria App",
  "dockerComposeFile": "../docker-compose.yml",
  "service": "backend",
  "workspaceFolder": "/workspace",
  "extensions": [
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode",
    "github.copilot",
    "ms-vscode.vscode-typescript-next",
    "dart-code.flutter"
  ],
  "settings": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "postCreateCommand": "npm install && flutter pub get"
}
```

**Benefits**:
- ✅ New developers productive in 5 minutes (just "Reopen in Container")
- ✅ Same Node/Dart/PostgreSQL versions for entire team
- ✅ Pre-installed extensions (Copilot, ESLint, Flutter)
- ✅ Works with Cursor, GitHub Codespaces, Gitpod

### 5.4 AI-Powered Code Review (Free Tools Only)

**Tools**:
- **CodeRabbit** (GitHub app, free for open source)
- **DeepSource** (free tier: 5K LOC/month)

**Setup** (CodeRabbit):
```yaml
# .coderabbit.yaml
reviews:
  request_changes_on:
    - missing_tests: true
    - coverage_decrease: true
    - security_vulnerability: true
  auto_review:
    enabled: true
    drafts: false
  ignore_patterns:
    - "**/*.md"
    - "**/migrations/**"
```

**Benefits**:
- ✅ Automated PR reviews within 5 minutes
- ✅ Catches missing tests, security issues, code smells
- ✅ Suggests improvements (better variable names, refactoring opportunities)
- ✅ Works 24/7 (no waiting for human reviewers)

**Cost**: R$0/month (free tier sufficient for MVP)

### 5.5 Hot Reload Optimization

**Backend (NestJS)**:
- Use `ts-node-dev` instead of `nodemon` (3x faster restarts)
- Enable SWC compiler: `@swc/core` (10x faster than TSC)

**package.json**:
```json
{
  "scripts": {
    "start:dev": "ts-node-dev --respawn --transpile-only --swc src/main.ts"
  }
}
```

**Frontend (Flutter)**:
- Enable Flutter 3.x fast hot reload (already optimized)
- Use `--dart-define` for environment variables (no app restart needed)

**Time Saved**: ~2 hours/week (50+ rebuilds/day × 3 sec saved = 2.5 min/day)

### 5.6 Import Sorting (Auto-fix with ESLint)

**Setup** (backend):
```bash
npm install --save-dev eslint-plugin-import eslint-plugin-unused-imports
```

**.eslintrc.js**:
```javascript
module.exports = {
  plugins: ['import', 'unused-imports'],
  rules: {
    'import/order': ['error', {
      'groups': ['builtin', 'external', 'internal', 'parent', 'sibling', 'index'],
      'newlines-between': 'always',
      'alphabetize': { 'order': 'asc' }
    }],
    'unused-imports/no-unused-imports': 'error'
  }
};
```

**Benefits**:
- ✅ Consistent import order across all files
- ✅ Remove unused imports automatically
- ✅ Reduce merge conflicts (deterministic order)

### 5.7 Bundle Size Monitoring

**Setup** (Flutter):
```bash
flutter build apk --analyze-size
```

**Alerts**:
- ⚠️ Warning if APK > 15 MB
- 🚨 Error if APK > 20 MB

**Backend** (NestJS):
```bash
npm install --save-dev webpack-bundle-analyzer
```

**Benefits**:
- ✅ Prevent app bloat (slow downloads, user churn)
- ✅ Identify large dependencies (replace with lighter alternatives)

### 5.8 Performance Budgets (Lighthouse CI)

Already configured in [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md) Section "Layer 7: Lighthouse CI".

**Budgets**:
- First Contentful Paint: < 1.8s
- Time to Interactive: < 3.8s
- Speed Index: < 3.4s
- Total Bundle Size: < 5 MB

**CI Integration**:
```yaml
# .github/workflows/lighthouse.yml
- name: Lighthouse CI
  run: lhci autorun
  env:
    LHCI_GITHUB_APP_TOKEN: ${{ secrets.LHCI_TOKEN }}
```

**Benefits**:
- ✅ Block PRs that regress performance
- ✅ Track performance trends over time
- ✅ Free tier: 100 builds/month

---

## 6. Daily Development Checklist

### Every Coding Session (Start of Day)

1. ✅ **Pull latest changes**: `git pull origin main`
2. ✅ **Start services**: `docker-compose up -d` (if not running)
3. ✅ **Check health**: 
   - Backend: `curl http://localhost:3000/health` (200 OK)
   - Frontend: `flutter doctor` (no issues)
   - Database: `docker exec -it pescaria-postgres psql -U pescaria -c '\dt'` (tables exist)
4. ✅ **Review Sprint plan**: Check [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3 for next feature
5. ✅ **Load LLM context**: Specific docs for today's feature (Section 2)

### For EACH Feature (2-4 hours per feature)

1. ✅ **Read requirements**: PRD + MAIN.md feature description
2. ✅ **Generate code with LLM**: Use prompt best practices (Section 4)
3. ✅ **Write tests FIRST** (TDD): Unit tests → Implementation → Integration tests
4. ✅ **Run tests**: `npm run test` (backend), `flutter test` (mobile)
5. ✅ **Check coverage**: `npm run test:cov` (must be >80%)
6. ✅ **Run E2E tests** (if API changed): `npm run test:e2e`
7. ✅ **Manual testing**: Test in browser/emulator (happy path + edge cases)
8. ✅ **Commit immediately**: `git commit -m "feat(scope): description"`

### Before Ending Session (End of Day)

1. ✅ **Run full test suite**: `npm run test:all`
2. ✅ **Run SonarQube scan**: `docker exec -it sonarqube sonar-scanner`
3. ✅ **Check quality gates**: 
   - Coverage >80%: ✅
   - No critical issues: ✅
   - No duplications >3%: ✅
4. ✅ **Push to Git**: `git push origin main`
5. ✅ **Update feature status**: Mark completed features in [docs/planning/02-prd.md](docs/planning/02-prd.md)

---

## 7. Common Problems & Solutions

### Problem 1: LLM-generated code doesn't follow standards

**Symptoms**: Code uses `snake_case` instead of `camelCase`, missing tests, no JSDoc comments

**Root Cause**: LLM context didn't include [.github/copilot-instructions.md](.github/copilot-instructions.md)

**Solution**:
1. Load `.github/copilot-instructions.md` explicitly in LLM context
2. Regenerate code with prompt: "Regenerate following .github/copilot-instructions.md rules (English names, camelCase, JSDoc, tests mandatory)"
3. Verify with pre-commit hooks (should catch formatting issues)

### Problem 2: Tests failing after LLM implementation

**Symptoms**: `npm run test` shows failures, error messages unclear

**Root Cause**: LLM hallucinated API responses or misunderstood test requirements

**Solution**:
1. Read [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md) Section "AAA Pattern"
2. Ask LLM: "Fix failing tests following TESTING_PROTOCOL.md AAA pattern. Failing test output: [paste error]"
3. If still failing, ask LLM: "Explain what this test is checking: [paste test code]"
4. Manually verify expected vs actual behavior

### Problem 3: Database migration fails

**Symptoms**: `npm run migration:run` errors, "column already exists" or "syntax error"

**Root Cause**: Migration out of sync with [docs/planning/03-database-design.md](docs/planning/03-database-design.md)

**Solution**:
1. Check current database schema: `psql -d pescaria -c '\d table_name'`
2. Compare with `docs/planning/03-database-design.md`
3. Ask LLM: "Generate TypeORM migration to transform current schema [paste \d output] to target schema [paste from database-design.md]"
4. Test migration: `npm run migration:run` (dev DB), verify with `\d table_name`

### Problem 4: Don't know which feature to implement next

**Symptoms**: Sprint 1 complete, unclear what comes next

**Root Cause**: Not following features roadmap in [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3

**Solution**:
1. Open [docs/planning/02-prd.md](docs/planning/02-prd.md) Section 3 (Core Features)
2. Find first incomplete feature in current Sprint
3. Pick highest priority incomplete item
4. Load feature-specific context (Section 2)

### Problem 5: Pre-commit hook blocks commit

**Symptoms**: `git commit` fails with "lint-staged" error or test failures

**Root Cause**: Code doesn't pass quality gates (lint errors, failing tests, formatting issues)

**Solution**:
1. Read error message carefully (usually shows which file/test failed)
2. Run locally: `npm run lint` (shows lint errors), `npm run test` (shows test failures)
3. Fix issues manually OR ask LLM: "Fix lint errors: [paste error output]"
4. Retry commit after fixes
5. **DO NOT** bypass with `--no-verify` (technical debt accumulates)

### Problem 6: SonarQube shows critical issues

**Symptoms**: SonarQube dashboard has red "Critical" issues

**Root Cause**: Code smells, security vulnerabilities, or duplications

**Solution**:
1. Open SonarQube dashboard: `http://localhost:9000`
2. Click "Critical" issues tab
3. For each issue:
   - Read SonarQube explanation (usually has fix examples)
   - Ask LLM: "Fix SonarQube critical issue: [paste issue description + code snippet]"
4. Re-run scan: `sonar-scanner`
5. Verify issue resolved in dashboard

### Problem 7: E2E tests flaky (pass sometimes, fail other times)

**Symptoms**: Playwright tests fail randomly, usually timeout errors

**Root Cause**: Timing issues (waiting for API response, animations)

**Solution**:
1. Read [docs/standards/E2E_TESTING_GUIDE.md](docs/standards/E2E_TESTING_GUIDE.md) Section "Waits and Timeouts"
2. Replace `page.waitForTimeout(5000)` with `page.waitForSelector('[data-testid="success-message"]')`
3. Ask LLM: "Fix flaky E2E test using proper Playwright wait strategies: [paste test code]"
4. Increase timeout for slow operations: `test.setTimeout(60000)` (API uploads)

### Problem 8: Docker services not starting

**Symptoms**: `docker-compose up -d` fails, containers exit immediately

**Root Cause**: Port conflicts, volume permission issues, or corrupt Docker state

**Solution**:
```bash
# Check if ports already in use
lsof -i :5432  # PostgreSQL
lsof -i :6379  # Redis
lsof -i :9000  # MinIO

# Kill conflicting processes
kill -9 <PID>

# Reset Docker state
docker-compose down -v  # Remove volumes
docker system prune -a  # Remove all images/containers

# Restart fresh
docker-compose up -d
```

---

## 8. DO NOT Create These Files

**❌ PROHIBITED**:
- `sprint-0-implementation.md` - Work directly in code, not documentation
- `sprint-1-tasks.md` - Use [docs/planning/02-prd.md](docs/planning/02-prd.md) for task tracking
- `development-log.md` - Use Git commits for progress tracking
- `architecture-decisions.md` - Already documented in [MAIN.md](MAIN.md) Section 3
- `api-endpoints.md` - Use Swagger/OpenAPI auto-generated docs (`/api/docs`)
- `database-schema.md` - Already in [docs/planning/03-database-design.md](docs/planning/03-database-design.md)

**✅ CREATE ACTUAL CODE INSTEAD**:
- `backend/src/users/users.service.ts` - Real implementation
- `backend/src/users/users.service.spec.ts` - Real tests
- `backend/src/migrations/1234567890-CreateUsersTable.ts` - Real migrations
- `mobile/lib/screens/login_screen.dart` - Real widgets
- `mobile/test/screens/login_screen_test.dart` - Real widget tests

**Why?**
- Planning v2.7 is already complete (4024 lines)
- More documentation = more maintenance burden
- LLMs work better with code than documentation
- Git commits provide better history than markdown logs

---

## 9. Performance Optimization Tips

### 9.1 Backend (NestJS)

**Use Redis caching for expensive queries**:
```typescript
// ❌ BAD: Query database every time
async getFeed(page: number): Promise<Catch[]> {
  return this.catchRepository.find({ take: 20, skip: page * 20 });
}

// ✅ GOOD: Cache results for 5 minutes
async getFeed(page: number): Promise<Catch[]> {
  const cacheKey = `feed:page:${page}`;
  const cached = await this.redis.get(cacheKey);
  if (cached) return JSON.parse(cached);

  const catches = await this.catchRepository.find({ take: 20, skip: page * 20 });
  await this.redis.set(cacheKey, JSON.stringify(catches), 'EX', 300);
  return catches;
}
```

**Use database indexes for frequent queries**:
```sql
-- ❌ BAD: No index on created_at (full table scan)
SELECT * FROM catches ORDER BY created_at DESC LIMIT 20;  -- 500ms for 100K rows

-- ✅ GOOD: Index on created_at (index scan)
CREATE INDEX idx_catches_created_at ON catches(created_at DESC);
-- Same query now: 50ms
```

**Use select() to fetch only needed columns**:
```typescript
// ❌ BAD: Fetch all columns including large JSONB
const catches = await this.catchRepository.find();  // 5MB response

// ✅ GOOD: Fetch only displayed columns
const catches = await this.catchRepository
  .createQueryBuilder('catch')
  .select(['catch.id', 'catch.species', 'catch.weight', 'catch.photo_urls'])
  .getMany();  // 500KB response (10x smaller)
```

### 9.2 Frontend (Flutter)

**Use ListView.builder for large lists**:
```dart
// ❌ BAD: Renders all 1000 items upfront (1s load time)
ListView(
  children: catches.map((c) => CatchCard(catch: c)).toList(),
)

// ✅ GOOD: Renders only visible items (50ms load time)
ListView.builder(
  itemCount: catches.length,
  itemBuilder: (context, index) => CatchCard(catch: catches[index]),
)
```

**Use CachedNetworkImage for photos**:
```dart
// ❌ BAD: Re-downloads image every time (slow, wastes data)
Image.network(catch.photoUrl)

// ✅ GOOD: Caches image locally (instant load on revisit)
CachedNetworkImage(
  imageUrl: catch.photoUrl,
  placeholder: (context, url) => CircularProgressIndicator(),
  errorWidget: (context, url, error) => Icon(Icons.error),
)
```

**Debounce search input**:
```dart
// ❌ BAD: API call on every keystroke (100 calls for "tucunaré")
TextField(
  onChanged: (query) => searchCatches(query),
)

// ✅ GOOD: API call only after 500ms pause (1 call)
TextField(
  onChanged: (query) {
    _debounceTimer?.cancel();
    _debounceTimer = Timer(Duration(milliseconds: 500), () => searchCatches(query));
  },
)
```

---

## 10. Security Best Practices (Mandatory)

### 10.1 Never Commit Secrets

**❌ PROHIBITED**:
```typescript
// ❌ NEVER hardcode secrets in code
const JWT_SECRET = 'my-secret-key-123';
const DATABASE_URL = 'postgresql://user:password@localhost:5432/pescaria';
```

**✅ USE ENVIRONMENT VARIABLES**:
```typescript
// ✅ ALWAYS use environment variables
const JWT_SECRET = process.env.JWT_SECRET;
const DATABASE_URL = process.env.DATABASE_URL;
```

**.env.example** (commit this):
```bash
JWT_SECRET=your-secret-here
DATABASE_URL=postgresql://user:password@localhost:5432/pescaria
```

**.env** (NEVER commit this, add to .gitignore):
```bash
JWT_SECRET=aA9$kL2#mP8@qW5!rT3^yU6&iO1*eS4%dF7(gH0)
DATABASE_URL=postgresql://pescaria:pescaria_dev@localhost:5432/pescaria
```

### 10.2 Validate ALL Inputs

**Use class-validator** (backend):
```typescript
export class CreateCatchDto {
  @IsString()
  @MinLength(2)
  @MaxLength(100)
  species: string;

  @IsNumber()
  @Min(1)
  @Max(500000)  // Max 500kg
  weight: number;

  @IsLatitude()
  latitude: number;

  @IsLongitude()
  longitude: number;
}
```

### 10.3 Sanitize User-Generated Content

**Use DOMPurify** (frontend):
```typescript
import DOMPurify from 'dompurify';

// ❌ BAD: XSS vulnerability
<div dangerouslySetInnerHTML={{ __html: catch.description }} />

// ✅ GOOD: Sanitized HTML
<div dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(catch.description) }} />
```

---

## 11. Git Workflow

### 11.1 Branch Strategy

**main**: Production-ready code (always deployable)

**Feature branches**: Short-lived (1-3 days max)
```bash
git checkout -b feat/user-authentication
# Work on feature
git commit -m "feat(auth): implement JWT login"
git push origin feat/user-authentication
# Create PR → Review → Merge → Delete branch
```

### 11.2 Commit Guidelines

**Format**: `<type>(<scope>): <subject>` (enforced by Commitlint)

**Good commits**:
```bash
✅ feat(auth): add JWT authentication endpoint
✅ fix(catch): prevent duplicate photo upload
✅ test(user): add e2e tests for signup flow
✅ refactor(feed): optimize SQL query with index
✅ docs: update DEVELOPMENT_WORKFLOW.md with pre-commit hooks
```

**Bad commits**:
```bash
❌ fixed stuff
❌ WIP
❌ changes
❌ Update file.ts
```

### 11.3 PR Checklist

Before creating PR:
- ✅ All tests passing (`npm run test:all`)
- ✅ Coverage >80% (`npm run test:cov`)
- ✅ SonarQube shows 0 critical issues
- ✅ E2E tests passing (if API changed)
- ✅ Pre-commit hooks passing
- ✅ Updated PRD feature status (mark feature complete in docs/planning/02-prd.md)

---

## 12. References

**Planning Documents**:
- [MAIN.md](MAIN.md) - Master reference (4024 lines)
- [README.md](README.md) - Project overview
- [docs/planning/02-prd.md](docs/planning/02-prd.md) - Product requirements
- [docs/planning/03-database-design.md](docs/planning/03-database-design.md) - Database schema
- [docs/EXECUTIVE_OVERVIEW.md](docs/EXECUTIVE_OVERVIEW.md) - User journey flows

**Standards Documents**:
- [docs/standards/CODING_STANDARDS.md](docs/standards/CODING_STANDARDS.md) - Code patterns
- [docs/standards/TESTING_PROTOCOL.md](docs/standards/TESTING_PROTOCOL.md) - Testing requirements
- [docs/standards/DOCKER.md](docs/standards/DOCKER.md) - Local services setup
- [docs/standards/E2E_TESTING_GUIDE.md](docs/standards/E2E_TESTING_GUIDE.md) - Playwright patterns
- [docs/standards/DESIGN_SYSTEM.md](docs/standards/DESIGN_SYSTEM.md) - UI components
- [docs/standards/SONARQUBE_SETUP.md](docs/standards/SONARQUBE_SETUP.md) - Quality gates

**LLM Configuration**:
- [.github/copilot-instructions.md](.github/copilot-instructions.md) - GitHub Copilot settings
- [.cursor/instructions.md](.cursor/instructions.md) - Cursor AI settings

---

## 13. Need Help?

1. **Check this guide first** (DEVELOPMENT_WORKFLOW.md)
2. **Check [MAIN.md](MAIN.md)** (master reference)
3. **Check Section 7** (Common Problems & Solutions)
4. **Ask LLM**: Load relevant docs + error message + ask for fix

**Remember**: Don't create more documentation. Work directly in code with LLM assistance.

---

**Last Updated**: February 13, 2026  
**Version**: 2.7  
**Status**: Planning Complete, Ready for Sprint 0
