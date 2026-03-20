# Pescaria App - Planning v2.7 (LLM-First Local Development Edition)

**Status**: ✅ Planning Complete - **100% LLM-assisted development MANDATORY** + 100% LOCAL development + Bootstrap + Quality + Observability  
**Date**: February 13, 2026  
**Branch**: planning-v2  
**Funding**: ZERO external investment (organic growth)
**Development**: 100% LOCAL first (no cloud until MVP ready)
**Quality**: 12 testing layers + 5 quality guardrails + 6 advanced controls + 9 automation layers 24/7

---

## 🎯 What Is This Repository?

This `planning-v2` branch contains the **complete planning v2.7** for Pescaria App - Brazil's first fishing social network with:

- ✅ **100% LLM-assisted development (MANDATORY)** - GitHub Copilot/Cursor required
- ✅ **100% LOCAL development first** - Zero cloud costs until MVP ready (R$0/month)
- ✅ 100% functional on free tier (no aggressive paywall)
- ✅ Robust anti-fraud (7 validation layers)
- ✅ Optional gamification (opt-in competitive mode)
- ✅ Focus on Brazilian market (200+ local species)
- ✅ Sustainable revenue model (commissions + subscriptions)

---

## 📊 Target Market

| Metric | Value |
|---------|-------|
| **TAM** | R$750M (15M Brazilian anglers) |
| **SAM** | R$250M (5M urban class A/B) |
| **SOM Year 3** | R$6.93M (500K users) |
| **ARPU Year 3** | R$13.86 |

---

## 🏗️ Tech Stack

| Layer | Technology | Environment | Justification |
|--------|-----------|-------------|---------------|
| **Mobile** | Flutter 3.16+ | Local | Single codebase, native performance |
| **Backend** | NestJS 10+ (TypeScript 5+) | Local | Modular, type-safe, testable, LLM-friendly |
| **Database** | PostgreSQL 15+ + PostGIS (Docker) | Local → AWS RDS | Native geospatial, JSONB, ACID |
| **Cache** | Redis 7+ (Docker) | Local → ElastiCache | Self-hosted until needed |
| **Storage** | MinIO (Docker, S3-compatible) | Local → S3 | Local development, deploy to S3 later |
| **Email** | Mailpit (Docker) | Local → SES | SMTP testing locally |
| **LLM Tools** | GitHub Copilot / Cursor | Local | **MANDATORY** for 3-5x dev speed |
| **Maps** | Mapbox + Google Maps | Cloud | Mapbox visualization, Google geocoding |
| **Payment** | PagBank | Cloud | Native split payment (88% business / 12% app) |
| **Auth** | Firebase Auth | Cloud | OAuth Google, Apple, Instagram |
| **Quality** | SonarQube (Docker) | Local | Mandatory quality gate (≥80% coverage) |
| **Monitoring** | Grafana + Prometheus (Docker) | Local → Cloud | Performance monitoring, observability |

---

## 📁 Documentação

### 📖 Read First

1. **[MAIN.md](MAIN.md)** - Master document (complete overview) - **START HERE**
2. **[DEVELOPMENT_WORKFLOW.md](DEVELOPMENT_WORKFLOW.md)** - **HOW TO START CODING** - Step-by-step guide for LLM-assisted development
3. **[docs/standards/LLM_AGENTS_GUIDE.md](docs/standards/LLM_AGENTS_GUIDE.md)** - **MANDATORY** LLM setup (GitHub Copilot/Cursor)
4. **[docs/EXECUTIVE_OVERVIEW.md](docs/EXECUTIVE_OVERVIEW.md)** - Detailed user journeys (711 lines)
5. **[docs/planning/EXECUTIVE_SUMMARY.md](docs/planning/EXECUTIVE_SUMMARY.md)** - Executive summary

### 🤖 LLM Configuration (MANDATORY)

**✅ Required files (already created):**
- **[.github/copilot-instructions.md](.github/copilot-instructions.md)** - GitHub Copilot project instructions
- **[.vscode/settings.json](.vscode/settings.json)** - VS Code + Copilot configuration
- **[.cursor/config.json](.cursor/config.json)** - Cursor AI configuration
- **[.cursor/instructions.md](.cursor/instructions.md)** - Cursor AI project instructions

**Setup**: Install GitHub Copilot ($10/mo) OR Cursor AI ($20/mo). See LLM_AGENTS_GUIDE.md for details.

### 📂 Complete Structure

```
pescaria-app/
├── MAIN.md                              Master document (v2.7 - LLM-first local dev)
├── README.md                            This file (main index)
│
├── .github/                             GitHub configuration
│   └── copilot-instructions.md          **MANDATORY** Copilot instructions
│
├── .vscode/                             VS Code configuration
│   └── settings.json                    **MANDATORY** Copilot + editor settings
│
├── .cursor/                             Cursor AI configuration
│   ├── config.json                      **MANDATORY** Cursor settings
│   └── instructions.md                  **MANDATORY** Cursor instructions
│
└── docs/                                Complete documentation
    ├── EXECUTIVE_OVERVIEW.md            User journeys (711 lines)
    ├── README.md                        Documentation index
    │
    ├── planning/                        Technical planning
    │   ├── 01-market-analysis.md        TAM/SAM/SOM, competitors
    │   ├── 02-prd.md                    Product Requirements Document
    │   ├── 03-database-design.md        20 PostgreSQL tables + PostGIS
    │   └── EXECUTIVE_SUMMARY.md         Executive summary (costs, DR, LGPD)
    │
    └── standards/                       Mandatory standards
        ├── CODING_STANDARDS.md          100% English naming
        ├── LLM_AGENTS_GUIDE.md          **MANDATORY** LLM setup (1000+ lines)
        ├── DOCKER.md                    Everything dockerized (mandatory)
        ├── SONARQUBE_SETUP.md           Quality gate (mandatory)
        ├── E2E_TESTING_GUIDE.md         Playwright, Flutter Integration, Maestro
        ├── TESTING_PROTOCOL.md          Unit, Integration, E2E, Security, Load
        └── DESIGN_SYSTEM.md             Flutter UI/UX components
```

---

## 🚀 Next Steps

### 1. Setup LLM Tools (MANDATORY)
```bash
# Option A: GitHub Copilot
# Install VS Code extension: GitHub.copilot
# Configure: Already done in .vscode/settings.json

# Option B: Cursor AI  
# Download from https://cursor.sh
# Configure: Already done in .cursor/config.json
```

### 2. Review Planning
- [ ] Read [MAIN.md](MAIN.md) 
- [ ] Read [LLM_AGENTS_GUIDE.md](docs/standards/LLM_AGENTS_GUIDE.md)
- [ ] Setup GitHub Copilot OR Cursor AI
- [ ] Confirm MVP scope (marketplace = catalog only, guides = direct contact)
- [ ] Approve revenue model (R$6.93M Year 3)

### 3. Local Development Setup (Sprint 0)
```bash
# 1. Install Docker
sudo apt-get install docker.io docker-compose

# 2. Start local services
docker-compose up -d  # PostgreSQL, Redis, MinIO, Mailpit

# 3. Backend setup (with LLM assistance)
cd backend
npm install
npm run migration:run
npm run seed
npm run dev

# 4. Mobile setup (with LLM assistance)
cd mobile
flutter pub get
flutter run
```

### 4. Merge para Main
```bash
git checkout main
git merge planning-v2 --no-ff -m "feat: complete planning v2.7 (LLM-first local dev)"
```
- [ ] Database migrations + E2E tests (Playwright + Flutter Integration)

**Important**: All development will be done by LLMs, therefore MCP is critical from Sprint 0 (ROI: 28h investment, 192h savings over 6 months).

---

## 💰 Budget and Funding

**Strategy**: **Bootstrap** (ZERO external investment)

| Phase | Budget | Expected Revenue | Status |
|------|-----------|------------------|--------|
| **MVP (6 months)** | R$240-600 (R$40-100/month FREE tier) | R$10-30K | Self-funded |
| **Validation (12 months)** | R$600-2.4K (R$50-200/month FREE tier) | R$100-200K | Self-funded |
| **Growth (18 months)** | R$94K-174K/year (AFTER revenue) | R$693K+ | Revenue-funded |

**Cost Reduction Strategy**:
- **Months 1-12 (MVP+Validation)**: R$0.84K-3K total (FREE tier aggressive usage)
- **Year 2+ (after revenue)**: R$94K-174K/year (all paid services, scaled infrastructure)
- **Total savings**: 98% reduction in bootstrap phase vs traditional startup

| Stream | % | Value | Details |
|--------|---|-------|----------|
| **Bookings** | 51% | R$3.5M | 12% commission on reservations |
| **Subscriptions** | 38% | R$2.6M | R$19-199/month (anglers, fishing spots, guides, shops) |
| **Ads** | 11% | R$800K | R$5 CPM (sponsored posts) |

**Transactional marketplace** (integrated purchase) deferred to Phase 2 (post-MVP).

---

## 📊 Success Metrics

### Year 1

| Metric | Target |
|---------|------|
| **MAU** | 50K |
| **Registered catches** | 500K |
| **Bookings/month** | 5K |
| **Listed products** | 5K+ |
| **Revenue** | R$693K |
| **Retention D30** | >25% |
| **NPS** | >50 |

---

## ✅ Validation Status

- [x] **Docker mandatory** - All services dockerized
- [x] **SonarQube mandatory** - Blocking quality gate (≥80% coverage)
- [x] **100% English naming** - user_id, fishing_trip, catches
- [x] **Database design** - 20 PostgreSQL tables + PostGIS
- [x] **Complete flows** - 5 user types (angler, fishing_spot, tackle_shop, guide, influencer)
- [x] **E2E testing** - Playwright (backend), Flutter Integration (mobile), Maestro
- [x] **Anti-fraud** - 7 layers (EXIF, AI, consistency, behavioral, community, video, automated AI)
- [x] **MVP scope** - Simplified and realistic (no transactional marketplace)

**Result**: ✅ **READY FOR SPRINT 0**

---

## 🔗 Useful Links

- **[MAIN.md](MAIN.md)** - Master document (complete reference)
- **[docs/README.md](docs/README.md)** - Complete documentation index
- **[docs/EXECUTIVE_OVERVIEW.md](docs/EXECUTIVE_OVERVIEW.md)** - Detailed user journeys
- **[docs/planning/EXECUTIVE_SUMMARY.md](docs/planning/EXECUTIVE_SUMMARY.md)** - Executive summary (costs, DR)
- **[docs/planning/02-prd.md](docs/planning/02-prd.md)** - Product Requirements Document

---

## 📝 Changelog

**v2.6** (February 12, 2026 - Final Quality Assurance Edition):
- ✅ **Snapshot Testing** - Prevenir API breaking changes com Jest `toMatchSnapshot()` + Flutter Goldens
- ✅ **Regression Testing Database** - Historical bug = permanent test (GitHub Issues workflow)
- ✅ **Performance Budgets** - PR blocked se bundle >5MB, queries >100ms, memory >512MB
- ✅ **Automated Dependency Audits** - Snyk + dependabot + OWASP (scans diários/semanais, block critical CVEs)
- ✅ **API Versioning** - /api/v1 → /api/v2, 6 meses deprecation cycle, backward compatibility tests
- ✅ **UAT Automation** - 2 cenários reais (João books trip, Carlos views analytics) rodando semanalmente
- ✅ **A/B Testing Framework** - Unleash self-hosted + analytics (algorithmic feed vs chronological)
- ✅ **Observability Avançada** - Logs estruturados JSON, distributed tracing (Jaeger), error enrichment (Sentry), RED metrics (Grafana)
- ✅ **Zero-Downtime Database Migrations** - Expand-Migrate-Contract pattern (3-deploy strategy, safe breaking changes)
- ✅ **Smart Features & ML Roadmap** - Phase 1: SQL intelligence (FREE) → Phase 2: scikit-learn → Phase 3: TensorFlow
- ✅ **Complete Test Automation Strategy** - **9 automation layers 24/7**: Pre-commit hooks, pre-push hooks, CI on all branches, full CI on PRs, scheduled tests (nightly/weekly/monthly), post-deploy validation, continuous synthetic monitoring. **LLM NEVER needs to ask to run tests manually - everything automatic**.
- ✅ **6 Advanced Quality Controls** 🆕:
  - **Offline-First Testing** - Mobile funciona sem internet (connectivity mocks, sync queue validation)
  - **Security Scanning** - OWASP ZAP automated (100+ vulnerability checks weekly)
  - **Code Complexity Limits** - Cyclomatic complexity ≤10, max 50 lines/function (prevent spaghetti code)
  - **Memory Leak Detection** - iOS/Android profiling automated (fail if growth >20% after GC)
  - **Cost Monitoring** - AWS budget R$250/month (alerts at 50%, auto-disable services at 100%)
  - **Incident Response Playbook** - Automated runbooks (rollback, scale, cache) - MTTR <30 min
- ✅ **12 testing layers + 5 quality guardrails + 6 advanced controls** - Maximum protection against LLM bugs
- ✅ **Budget**: R$0-50/month (Bootstrap Phase 1-12 months), R$94K-174K/year (Year 2+ with revenue)

**v2.5** (February 12, 2026 - Complete Quality & Growth Edition):
- ✅ **Mutation Testing** - Stryker (TS) + molto_mutants (Dart) to test if tests are good (≥70% kill score)
- ✅ **Property-Based Testing** - fast-check to test functions with thousands of random inputs
- ✅ **Load Testing** - k6 + Artillery to ensure API handles 1K+ RPS (P95 <500ms)
- ✅ **Smoke Testing** - Quick post-deploy validation (2 minutes) before canary promotion
- ✅ **Automated Code Review** - CodeRabbit + DeepSource + Snyk (all FREE tier)
- ✅ **Growth & Engagement Strategy** - 15 new features: interactive onboarding, strategic notifications, referral program, seasonal campaigns, progressive disclosure, habit loops, content strategy, social proof, B2B analytics
- ✅ **Removed "teams" references** - E2E_TESTING_GUIDE, EXECUTIVE_OVERVIEW ("Pending Approval")
- ✅ **Quality Gates rename** - "Approval" → "Quality Gates Validation" (zero humans)
- ✅ **10 testing layers** - Unit, Integration, E2E, Visual Regression, Performance, A11y, Contract, Mutation, Property-Based, Load

**v2.4** (February 12, 2026 - Advanced Quality & Final Cleanup):
- ✅ **Mandatory canary deployments** - Gradual deploy (5% → 25% → 50% → 100%)
- ✅ **Automated rollback** - Automatically reverts if error rate >1% or latency >500ms
- ✅ **Synthetic monitoring** - 24/7 automated tests (detects bugs before users)
- ✅ **Session replay** - Records user sessions for debugging (opt-in, LGPD compliant)
- ✅ **Chaos engineering** - Monthly resilience tests (kill pods, inject latency)
- ✅ **Removed last team remnants** - "Sprint planning", "stakeholder approval", "3 FTE", "DPO hired"
- ✅ **Zero quality compromise** - 7 testing layers + defensive deploy

**v2.3** (February 12, 2026 - Bootstrap Edition):
- ✅ **Bootstrap strategy** - ZERO external investment, organic growth
- ✅ **98% bootstrap cost reduction** - R$439K → R$0.84K-3K Year 1 (FREE tier maximized)
- ✅ **Mandatory free tools** - Flutter Goldens, Grafana, Unleash (vs Percy $99/month, New Relic, LaunchDarkly)
- ✅ **Organic marketing** - R$280K → R$30K (SEO, partnerships, communities vs paid ads)
- ✅ **Organic growth guide** - When to seek sponsors (after 10K users, R$100K revenue)
- ✅ **Removed all team references** - Product Owner, Tech Lead, QA Engineer (100% LLM)
- ✅ **Traction metrics documented** - CAC, LTV, LTV/CAC, D30 retention, NPS

**v2.2** (February 12, 2026 - Refactor for 100% LLM Development):
- ✅ **Removed human team references** - Project 100% developed by LLMs
- ✅ **MANDATORY Visual Regression** - Percy (web) or Flutter Goldens (mobile)
- ✅ **MANDATORY Lighthouse CI** - Performance ≥90, Accessibility ≥95
- ✅ **MANDATORY Contract Testing** - Pact to ensure API compatibility
- ✅ **Automated Quality Gates** - All checks automated, no human approval
- ✅ **Layer 7 Fraud Detection** - Changed from "manual review" to "automated AI review"
- ✅ **Budget recalculated** - R$439K → R$0.84K-1.8K Year 1 (vs R$830K with human team) = 99.8% savings
- ✅ **Mandatory Git Hooks** - Husky + lint-staged to prevent bad code
- ✅ **LLM Development Workflow** - Complete development guide for AI agents

**v2.1** (February 12, 2026):
- ✅ Rate limiting integrado (@nestjs/throttler + Redis) - proteção contra abuso
- ✅ Feature flags (LaunchDarkly/Unleash) - toggle features, A/B testing
- ✅ APM (New Relic/Datadog) - proactive performance monitoring
- ✅ **Complete MCP integration** (Docker + PostgreSQL + SonarQube, 28h Sprint 0)
- ✅ Detailed operational costs (R$0.84K-3K Year 1 FREE tier → R$94K Year 2+ → R$862K Year 3)
- ✅ Backup & DR strategy (RPO 1h, RTO 4h, cross-region replication)
- ✅ LGPD data export schema (JSON with signed URLs)
- ✅ Clean documentation (removed intermediate analysis files)

**v2.0** (February 1, 2026):
- ✅ Simplified marketplace (catalog only in MVP, Phase 2 = integrated checkout)
- ✅ Year 3 revenue: R$6.93M (transactional marketplace deferred)
- ✅ Fishing guides (professional profiles, WhatsApp contact)
- ✅ 6 location types (fishing spot, river, lake, sea, brackish water, mangrove)
- ✅ Hosting at fishing spots (advertise-only)
- ✅ 100% English naming (user_id, fishing_trip)
- ✅ Mandatory Docker
- ✅ Mandatory SonarQube quality gate (≥80% coverage)

---

**Maintained by**: 100% AI Development (LLMs) + Automated Quality Gates  
**License**: Proprietary  
**Contact**: [Coming soon]
