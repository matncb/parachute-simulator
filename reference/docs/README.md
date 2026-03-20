# Documentation - Pescaria App

**Version**: 2.7 (LLM-First Local Development Edition)  
**Date**: February 13, 2026  
**Status**: ✅ Complete Planning - 100% LLM-assisted + 100% LOCAL development

---

## 📋 Index

### 🤖 LLM Configuration (MANDATORY)

**✅ Required files (already created):**
- **[../.github/copilot-instructions.md](../.github/copilot-instructions.md)** - GitHub Copilot project instructions
- **[../.vscode/settings.json](../.vscode/settings.json)** - VS Code + Copilot configuration
- **[../.cursor/config.json](../.cursor/config.json)** - Cursor AI configuration
- **[../.cursor/instructions.md](../.cursor/instructions.md)** - Cursor AI project instructions
- **[standards/LLM_AGENTS_GUIDE.md](standards/LLM_AGENTS_GUIDE.md)** - Complete LLM setup guide (982 lines)

**Setup**: Install GitHub Copilot ($10/mo) OR Cursor AI ($20/mo) - MANDATORY for 3-5x development speed.

---

### 📖 Overview

- **[EXECUTIVE_OVERVIEW.md](EXECUTIVE_OVERVIEW.md)** - Complete user journeys (711 lines, all flows)
- **[planning/EXECUTIVE_SUMMARY.md](planning/EXECUTIVE_SUMMARY.md)** - Executive summary (costs, DR, LGPD, projections)
- **[../MAIN.md](../MAIN.md)** - Master reference document (tech stack, standards, Sprint 0)

---

## 📁 Structure

```
docs/
├── EXECUTIVE_OVERVIEW.md                (711 lines) Detailed user journeys
├── README.md                            (This file - index)
│
├── planning/                            Technical planning
│   ├── 01-market-analysis.md            TAM/SAM/SOM, competitor analysis
│   ├── 02-prd.md                        Product Requirements Document (NFRs + features)
│   ├── 03-database-design.md            Complete schema (20 PostgreSQL + PostGIS tables)
│   └── EXECUTIVE_SUMMARY.md             Executive summary (operational costs, DR, LGPD)
│
└── standards/                           Mandatory technical standards
    ├── LLM_AGENTS_GUIDE.md              **MANDATORY** LLM setup (982 lines)
    ├── CODING_STANDARDS.md              100% English nomenclature, ESLint, Prettier
    ├── DOCKER.md                        Mandatory Docker Compose (dev environment)
    ├── E2E_TESTING_GUIDE.md             Playwright, Flutter Integration Tests, Maestro
    ├── TESTING_PROTOCOL.md              Unit, Integration, E2E, Security, Load, A11y
    ├── SONARQUBE_SETUP.md               Mandatory quality gate (≥80% coverage)
    └── DESIGN_SYSTEM.md                 Flutter UI/UX components
```

---

## 🚀 Quick Start

### For Planning Review

1. Read: [EXECUTIVE_OVERVIEW.md](EXECUTIVE_OVERVIEW.md) - Complete user journeys (711 lines)
2. Then: [planning/EXECUTIVE_SUMMARY.md](planning/EXECUTIVE_SUMMARY.md) - Executive summary (costs, DR, LGPD)
3. Technical: [planning/02-prd.md](planning/02-prd.md) - Product Requirements Document

### For Development (Sprint 0)

1. **Mandatory LLM tools**:
   - [standards/LLM_AGENTS_GUIDE.md](standards/LLM_AGENTS_GUIDE.md) - Setup GitHub Copilot OR Cursor AI

2. **Mandatory standards**:
   - [standards/DOCKER.md](standards/DOCKER.md) - Everything dockerized (100% local)
   - [standards/SONARQUBE_SETUP.md](standards/SONARQUBE_SETUP.md) - Blocking quality gate
   - [standards/CODING_STANDARDS.md](standards/CODING_STANDARDS.md) - 100% English nomenclature

3. **Database**:
   - [planning/03-database-design.md](planning/03-database-design.md) - Complete schema

4. **Features**:
   - [planning/02-prd.md](planning/02-prd.md) - Functional Requirements

---

## 🎯 MVP Scope

### Must-Have (Launch)
- ✅ Catch logging (7-layer anti-fraud)
- ✅ Feed (hybrid algorithm)
- ✅ Map (pesqueiros + rivers/lakes/sea)
- ✅ Pesqueiro profiles
- ✅ Search (species, locations)

### Should-Have (Launch +1-3 months)
- ✅ Booking system (PagBank)
- ✅ Fishing guides (direct contact)
- ✅ Product catalog (stores)
- ✅ Advanced stats
- ✅ Short videos

### Nice-to-Have (Launch +4-6 months)
- ⏳ Sponsored competitions
- ⏳ Transactional marketplace (integrated purchase)
- ⏳ ML predictions
- ⏳ Weather integration
- ⏳ DMs
- ⏳ Opt-in gamification

---

## 💰 Revenue Model (Year 3: R$6.93M)

| Stream | % | Value |
|--------|---|-------|
| **Bookings** | 51% | R$3.5M (12% commission) |
| **Subscriptions** | 38% | R$2.6M (R$19-199/month) |
| **Ads** | 11% | R$800K (R$5 CPM) |

**Note**: Transactional marketplace (integrated purchase) postponed to Phase 2.

---

## 📊 Success Metrics (Year 1)

| Metric | Target |
|---------|------|
| **MAU** | 50K |
| **Catches** | 500K |
| **Bookings** | 5K/month |
| **Revenue** | R$693K |
| **Retention D30** | >25% |
| **NPS** | >50 |

---

## ✅ Validation Status

- [x] Mandatory Docker - Everything dockerized
- [x] Mandatory SonarQube - Blocking quality gate
- [x] 100% English nomenclature - user_id, fishing_trip
- [x] Complete flows - 5 documented user types
- [x] Database design - 20 PostgreSQL + PostGIS tables
- [x] E2E testing - Playwright, Flutter, Maestro
- [x] Anti-fraud - 7 documented layers
- [x] MVP scope - Simplified and realistic

**Result**: ✅ **READY FOR SPRINT 0**

---

## 📝 Changelog

**v2.0** (February 2026):
- Simplified marketplace (catalog only, no integrated purchase)
- Revenue Year 3: R$8.75M → R$6.93M
- Fishing guides added
- Rivers/lakes/sea/brackish/mangroves (6 location types)
- Lodging at pesqueiros (advertise-only)
- Clean documentation (no intermediate files)
- Old branches deleted
