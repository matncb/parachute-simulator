# SonarQube Setup Guide - Pescaria App

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ MANDATORY - Must be configured in Sprint 0

---

## ⚠️ CRITICAL: SonarQube is Mandatory

**ALL code must pass SonarQube quality gate before merging to main.**

### Why SonarQube is Mandatory

1. **Code Quality**: Detects bugs, code smells, maintainability issues
2. **Security**: Identifies OWASP Top 10 vulnerabilities, SQL injection, XSS
3. **Coverage**: Enforces ≥80% test coverage (lines, branches, functions)
4. **Consistency**: Same quality standards for all developers
5. **Technical Debt**: Tracks and prevents accumulation of technical debt

### Quality Gate Rules (MANDATORY)

- **Coverage**: ≥80% on new code (backend AND mobile)
- **Duplications**: <3% duplicated code
- **Bugs**: 0 bugs rated Critical or Blocker
- **Vulnerabilities**: 0 vulnerabilities rated Critical or Blocker
- **Code Smells**: 0 code smells rated Critical or Blocker
- **Security Hotspots**: All reviewed
- **Maintainability Rating**: A or B (not C, D, or E)
- **Reliability Rating**: A (no bugs)
- **Security Rating**: A (no vulnerabilities)

**If quality gate FAILS**: PR cannot be merged. Fix issues first.

---

## 1. SonarQube Options

### Option 1: SonarCloud (Recommended for MVP)

**Pros**:
- ✅ Free for public/open-source projects
- ✅ No infrastructure to manage (fully hosted)
- ✅ GitHub integration out-of-the-box
- ✅ Automatic PR decorations (comments on code)
- ✅ Supports JavaScript/TypeScript, Dart/Flutter
- ✅ 5-minute setup

**Cons**:
- ⚠️ Code stored in SonarCloud servers (not self-hosted)
- ⚠️ Paid for private repos after trial ($10/month for 100K lines)

**When to Use**: MVP, Sprint 0-3, low complexity projects

### Option 2: Self-Hosted SonarQube (Production)

**Pros**:
- ✅ Full data control (hosted on your AWS EC2)
- ✅ No cost after setup (except EC2 instance)
- ✅ Custom rules and quality profiles
- ✅ Scales with project growth

**Cons**:
- ⚠️ Requires DevOps setup (Docker + PostgreSQL)
- ⚠️ Maintenance overhead (updates, backups)
- ⚠️ 1-2 hours setup time

**When to Use**: Post-MVP, Sprint 4+, production-ready infrastructure, sustained development

---

## 2. Sprint 0 Setup: SonarCloud (Quick Start)

**Time**: 15 minutes  
**Cost**: Free (public repo) or $10/month (private repo trial)

### Step 1: Create SonarCloud Account

1. Go to [sonarcloud.io](https://sonarcloud.io)
2. Click **"Sign up with GitHub"**
3. Authorize SonarCloud to access your GitHub account
4. Select **"matncb/pescaria-app"** repository

### Step 2: Create Projects

Create **2 projects** in SonarCloud:

#### Backend Project

- **Project Name**: `pescaria-app-backend`
- **Project Key**: `matncb_pescaria-app-backend`
- **Organization**: `matncb`
- **Language**: JavaScript/TypeScript
- **Build Technology**: Node.js
- **Directory**: `backend/`

#### Mobile Project

- **Project Name**: `pescaria-app-mobile`
- **Project Key**: `matncb_pescaria-app-mobile`
- **Organization**: `matncb`
- **Language**: Dart/Flutter
- **Directory**: `mobile/`

### Step 3: Get Tokens

1. Go to **Account → Security → Generate Tokens**
2. Create token: `pescaria-app-ci` (for GitHub Actions)
3. **Copy token** (only shown once!)

### Step 4: Add GitHub Secret

1. Go to GitHub repo → **Settings → Secrets and variables → Actions**
2. Click **"New repository secret"**
3. Name: `SONAR_TOKEN`
4. Value: [paste token from Step 3]
5. Click **"Add secret"**

### Step 5: Configure Backend (NestJS)

Create `backend/sonar-project.properties`:

```properties
# SonarCloud Configuration - Backend
sonar.projectKey=matncb_pescaria-app-backend
sonar.organization=matncb

# Source code directory
sonar.sources=src
sonar.tests=test,src/**/*.spec.ts

# Exclude files from analysis
sonar.exclusions=**/node_modules/**,**/dist/**,**/coverage/**,**/*.spec.ts,**/*.e2e-spec.ts

# TypeScript settings
sonar.typescript.lcov.reportPaths=coverage/lcov.info
sonar.javascript.lcov.reportPaths=coverage/lcov.info

# Coverage exclusions
sonar.coverage.exclusions=**/*.spec.ts,**/*.e2e-spec.ts,**/migrations/**,**/main.ts

# Test settings
sonar.testExecutionReportPaths=test-report.xml

# Quality gate
sonar.qualitygate.wait=true
sonar.qualitygate.timeout=300
```

Add to `backend/package.json`:

```json
{
  "scripts": {
    "sonar": "sonar-scanner",
    "test:sonar": "npm test -- --coverage --coverageReporters=lcov"
  },
  "devDependencies": {
    "sonarqube-scanner": "^3.3.0"
  }
}
```

### Step 6: Configure Mobile (Flutter)

Create `mobile/sonar-project.properties`:

```properties
# SonarCloud Configuration - Mobile
sonar.projectKey=matncb_pescaria-app-mobile
sonar.organization=matncb

# Source code directory
sonar.sources=lib
sonar.tests=test

# Exclude files from analysis
sonar.exclusions=**/*.g.dart,**/*.freezed.dart,**/*.config.dart,**/generated/**,**/*.mocks.dart

# Dart settings
sonar.dart.lcov.reportPaths=coverage/lcov.info

# Coverage exclusions
sonar.coverage.exclusions=**/*.g.dart,**/*.freezed.dart,**/*.config.dart,**/generated/**

# Quality gate
sonar.qualitygate.wait=true
sonar.qualitygate.timeout=300
```

### Step 7: Update GitHub Actions Workflow

Update `.github/workflows/ci.yml`:

```yaml
name: CI/CD Pipeline

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

jobs:
  backend-test-and-scan:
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
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0  # Fetch all history for SonarCloud analysis
      
      - name: Setup Node.js
        uses: actions/setup-node@v4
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
      
      - name: Run tests with coverage
        working-directory: backend
        run: npm test -- --coverage --coverageReporters=lcov
        env:
          DATABASE_URL: postgresql://pescaria:pescaria_test@localhost:5432/pescaria_test
          JWT_SECRET: test-secret
      
      - name: SonarCloud Scan (Backend)
        uses: SonarSource/sonarcloud-github-action@master
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
        with:
          projectBaseDir: backend
  
  mobile-test-and-scan:
    runs-on: ubuntu-latest
    
    steps:
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0  # Fetch all history for SonarCloud analysis
      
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
      
      - name: SonarCloud Scan (Mobile)
        uses: SonarSource/sonarcloud-github-action@master
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          SONAR_TOKEN: ${{ secrets.SONAR_TOKEN }}
        with:
          projectBaseDir: mobile
```

### Step 8: Test Locally (Optional)

Install SonarScanner CLI:

```bash
# macOS
brew install sonar-scanner

# Linux
wget https://binaries.sonarsource.com/Distribution/sonar-scanner-cli/sonar-scanner-cli-5.0.1.3006-linux.zip
unzip sonar-scanner-cli-5.0.1.3006-linux.zip
export PATH="$PATH:$(pwd)/sonar-scanner-5.0.1.3006-linux/bin"

# Verify installation
sonar-scanner --version
```

Run scan locally:

```bash
# Backend
cd backend
npm test -- --coverage
sonar-scanner \
  -Dsonar.login=$SONAR_TOKEN \
  -Dsonar.host.url=https://sonarcloud.io

# Mobile
cd mobile
flutter test --coverage
sonar-scanner \
  -Dsonar.login=$SONAR_TOKEN \
  -Dsonar.host.url=https://sonarcloud.io
```

---

## 3. Self-Hosted SonarQube Setup (Post-MVP)

**Time**: 2 hours  
**Cost**: AWS EC2 t3.medium ($30/month)

### Step 1: Launch EC2 Instance

1. **Instance Type**: t3.medium (2 vCPU, 4GB RAM)
2. **OS**: Ubuntu 22.04 LTS
3. **Storage**: 50GB gp3 SSD
4. **Security Group**:
   - Port 22 (SSH) from your IP
   - Port 9000 (SonarQube web) from anywhere
   - Port 5432 (PostgreSQL) from localhost only

### Step 2: Install Docker

```bash
# SSH into EC2
ssh -i pescaria-key.pem ubuntu@<EC2_PUBLIC_IP>

# Install Docker
sudo apt-get update
sudo apt-get install -y docker.io docker-compose
sudo usermod -aG docker ubuntu
newgrp docker
```

### Step 3: Create Docker Compose Stack

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  sonarqube:
    image: sonarqube:10.3-community
    container_name: sonarqube
    depends_on:
      - db
    environment:
      SONAR_JDBC_URL: jdbc:postgresql://db:5432/sonar
      SONAR_JDBC_USERNAME: sonar
      SONAR_JDBC_PASSWORD: sonar_password
    volumes:
      - sonarqube_data:/opt/sonarqube/data
      - sonarqube_extensions:/opt/sonarqube/extensions
      - sonarqube_logs:/opt/sonarqube/logs
    ports:
      - "9000:9000"
    restart: unless-stopped
    ulimits:
      nofile:
        soft: 65536
        hard: 65536
  
  db:
    image: postgres:15-alpine
    container_name: sonarqube-db
    environment:
      POSTGRES_USER: sonar
      POSTGRES_PASSWORD: sonar_password
      POSTGRES_DB: sonar
    volumes:
      - sonarqube_db:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  sonarqube_data:
  sonarqube_extensions:
  sonarqube_logs:
  sonarqube_db:
```

### Step 4: Start SonarQube

```bash
# Increase system limits (required for SonarQube)
sudo sysctl -w vm.max_map_count=524288
sudo sysctl -w fs.file-max=131072
echo "vm.max_map_count=524288" | sudo tee -a /etc/sysctl.conf
echo "fs.file-max=131072" | sudo tee -a /etc/sysctl.conf

# Start services
docker-compose up -d

# Check logs
docker logs -f sonarqube

# Wait for "SonarQube is operational" message (2-3 minutes)
```

### Step 5: Configure SonarQube

1. Open browser: `http://<EC2_PUBLIC_IP>:9000`
2. Login with default credentials:
   - Username: `admin`
   - Password: `admin`
3. **Change password immediately** (required on first login)
4. Create 2 projects:
   - `pescaria-app-backend` (JavaScript/TypeScript)
   - `pescaria-app-mobile` (Dart)
5. Generate tokens for CI/CD (same as SonarCloud Step 3)

### Step 6: Configure Custom Quality Gate

1. Go to **Quality Gates → Create**
2. Name: `Pescaria Quality Gate`
3. Set conditions:
   - Coverage on New Code: ≥80%
   - Duplicated Lines on New Code: <3%
   - Bugs: 0 (Blocker, Critical)
   - Vulnerabilities: 0 (Blocker, Critical)
   - Code Smells: 0 (Blocker, Critical)
   - Security Hotspots Reviewed: 100%
4. Set as **default** quality gate

### Step 7: Install Plugins (Optional)

Go to **Administration → Marketplace**:

- **SonarTS** (TypeScript deep analysis)
- **SonarDart** (Dart/Flutter support)
- **SonarSecurity** (OWASP Top 10 rules)
- **SonarJS** (JavaScript advanced rules)

### Step 8: Backup Strategy

```bash
# Backup script (run daily via cron)
#!/bin/bash
DATE=$(date +%Y%m%d)
docker exec sonarqube-db pg_dump -U sonar sonar > sonarqube_backup_$DATE.sql
aws s3 cp sonarqube_backup_$DATE.sql s3://pescaria-backups/sonarqube/
```

---

## 4. Daily Workflow

### Developer Workflow

1. **Before coding**: Pull latest `develop` branch
2. **While coding**: Run tests locally (`npm test`, `flutter test`)
3. **Before committing**: Run linter (`npm run lint`, `flutter analyze`)
4. **After pushing**: GitHub Actions runs SonarQube scan automatically
5. **If quality gate fails**: Check SonarCloud PR comments, fix issues
6. **After fixing**: Push again, verify quality gate passes

### PR Review Checklist

- [ ] SonarCloud badge shows "Passed" (green)
- [ ] Coverage ≥80% on new code
- [ ] No new bugs (rated Blocker or Critical)
- [ ] No new vulnerabilities (rated Blocker or Critical)
- [ ] All code smells addressed or justified in PR description

---

## 5. Monitoring and Alerts

### SonarCloud Dashboard

View at: `https://sonarcloud.io/organizations/matncb/projects`

**Key Metrics to Watch**:
- **Bugs**: Should always be 0
- **Vulnerabilities**: Should always be 0
- **Code Coverage**: Should trend upward (target ≥80%)
- **Technical Debt**: Should not grow faster than codebase
- **Duplications**: Should stay <3%

### Slack Notifications (Optional)

Integrate SonarCloud with Slack:

1. Go to **Administration → Webhooks → Create**
2. Name: `Slack Notification`
3. URL: `https://hooks.slack.com/services/YOUR_WEBHOOK_URL`
4. Trigger: Quality Gate status changed
5. Test webhook

---

## 6. Troubleshooting

### Issue: Quality Gate Fails (Coverage <80%)

**Solution**:
```bash
# Check coverage report
npm test -- --coverage
cat coverage/lcov-report/index.html

# Identify uncovered lines
# Write tests for uncovered code
```

### Issue: SonarCloud Scan Times Out

**Solution**:
```yaml
# Increase timeout in sonar-project.properties
sonar.qualitygate.timeout=600  # 10 minutes (default 5)
```

### Issue: False Positives (Code Smell)

**Solution**:
1. Add `// sonar-disable-next-line` comment above line
2. Or mark as "Won't Fix" in SonarCloud UI
3. Add justification comment

```typescript
// sonar-disable-next-line: cognitive-complexity
// This function's complexity is justified because it handles 7 fraud validation layers
async validateCatchFraud(catchData: Catch): Promise<FraudScore> {
  // Complex logic here
}
```

### Issue: Self-Hosted SonarQube Out of Memory

**Solution**:
```bash
# Increase Java heap size
# Edit docker-compose.yml:
environment:
  SONAR_WEB_JAVAOPTS: "-Xmx2g -Xms1g"
  SONAR_CE_JAVAOPTS: "-Xmx2g -Xms1g"

# Restart
docker-compose restart sonarqube
```

---

## 7. Sprint 0 Acceptance Criteria

Before completing Sprint 0, verify:

- [ ] SonarCloud account created
- [ ] 2 projects created (backend, mobile)
- [ ] `SONAR_TOKEN` added to GitHub Secrets
- [ ] `sonar-project.properties` files created
- [ ] GitHub Actions workflows updated
- [ ] Test commit pushed, SonarCloud scan runs successfully
- [ ] Quality gate passes (all green)
- [ ] SonarCloud badge added to README.md

**Badge Markdown** (add to README.md):

```markdown
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=matncb_pescaria-app-backend&metric=alert_status)](https://sonarcloud.io/dashboard?id=matncb_pescaria-app-backend)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=matncb_pescaria-app-backend&metric=coverage)](https://sonarcloud.io/dashboard?id=matncb_pescaria-app-backend)
```

---

## 8. FAQ

**Q: Can I merge if SonarCloud scan is pending?**  
A: No. Wait for scan to complete. If it times out, push again to retrigger.

**Q: What if I disagree with a SonarCloud rule?**  
A: Analyze context. If false positive or technically justified, mark as "Won't Fix" with detailed comment. Document reasoning in PR description.

**Q: Do I need SonarCloud AND Codecov?**  
A: Codecov is redundant if using SonarCloud. Choose one. SonarCloud recommended (includes security + quality).

**Q: Can I skip SonarCloud for hotfixes?**  
A: No. All code must pass quality gate. Hotfixes use same process (just faster review).

**Q: How often are rules updated?**  
A: SonarCloud updates rules quarterly. Review release notes, adjust quality gate if needed.

---

## 9. Resources

- **SonarCloud Docs**: https://docs.sonarcloud.io
- **SonarQube Self-Hosted Docs**: https://docs.sonarqube.org
- **GitHub Action**: https://github.com/SonarSource/sonarcloud-github-action
- **Quality Gates Guide**: https://docs.sonarcloud.io/improving/quality-gates
- **Flutter/Dart Analysis**: https://github.com/insideapp-oss/sonar-flutter

---

**MANDATORY FOR SPRINT 0**  
**Last Updated**: February 13, 2026  
**Questions?** Check [MAIN.md](../../MAIN.md) or ask DevOps Lead
