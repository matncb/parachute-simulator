# Executive Summary - Pescaria App

**Project**: Pescaria App - Rede Social de Pesca do Brasil  
**Version**: 2.7 (LLM-First Local Development Edition)  
**Date**: February 13, 2026  
**Status**: Planning Complete, Ready for Sprint 0
**Funding**: ZERO external investment (bootstrap strategy)
**Development**: 100% LLM-assisted (MANDATORY) + 100% LOCAL first (no cloud until MVP ready)
**Quality Assurance**: 12-layer testing + 5 quality guardrails + observability avançada + zero-downtime migrations + smart ML roadmap

---

## 1. Vision

**Mission**: Become Brazil's #1 fishing social network by empowering anglers to discover, share, and improve their fishing experiences through a trusted, accessible, and locally-focused platform.

**Target**: 500K users by Year 3, R$6.9M revenue, profitable by Month 20.

**Development Model**: 100% AI-developed (LLMs), zero human developers, minimal operational costs.

**Funding Strategy**: **Bootstrap** (zero external funding). Self-funded through early revenue, then seek sponsorship AFTER proving traction (10K+ users, R$100K+ revenue).

---

## 2. Market Opportunity

### Market Size

- **TAM**: R$750M/year (15M Brazilian anglers × R$50/year avg spend)
- **SAM**: R$250M/year (5M urban anglers, Class A/B, smartphone users)
- **SOM Year 3**: R$6.93M/year (500K users, ~3% of SAM)

### Competitive Gap

| Competitor | Users | Weakness | Our Advantage |
|------------|-------|----------|---------------|
| **Fishbrain** | 20M | Aggressive paywall ($120/year), no Brazil focus | 100% functional free tier, Portuguese-first |
| **ANGLR** | 500K trips | Hardware dependency ($50-150), no Brazil | App-only, no device required |
| **Fishidy** | 1M | North America only | Brazil-exclusive, 200+ local species, pesqueiros |

**Differentiation**: First dedicated Brazilian fishing social network with free tier parity, anti-fraud validation, and commission-based revenue model.

---

## 3. Product Strategy

### Core Features (MVP - 6 months)

1. **Catch Logging**: Photo upload, species, weight, location, 7-layer fraud validation
2. **Social Feed**: Follow anglers, like, comment, share catches
3. **Map View**: Discover pesqueiros, public catches, heatmaps (premium)
4. **Pesqueiro Profiles**: Listings with photos, pricing, amenities, booking
5. **Booking System**: Reserve fishing spots online, PagBank payment
6. **Product Catalog**: Tackle shops list products (contact only, no integrated purchase)
7. **Competitions**: Sponsored tournaments, video proof required

### Gamification (OPTIONAL)

**Key Decision**: Gamification is **opt-in**, not mandatory.

- **Default**: OFF (no leaderboards, no XP bars, no forced competition)
- **Opt-In**: User enables "Competitive Mode" in settings
- **Rankings Tab**: Separate tab, only visible if opted-in
- **Badges**: Unlock achievements (10 catches, 100kg total, 20 species)

**Rationale**: Respects casual anglers who don't want pressure, reduces fatigue, increases retention.

---

## 4. Business Model

### Revenue Streams (Year 3: R$6.93M)

| Stream | % | Details |
|--------|---|---------||
| **Bookings** | 51% (R$3.5M) | 12% commission on pesqueiro reservations |
| **B2B Subscriptions** | 25% (R$1.75M) | R$199/month for pesqueiros/shops (premium features) |
| **User Premium** | 13% (R$900K) | R$19.90/month for anglers (advanced stats, unlimited predictions) |
| **Ads** | 11% (R$800K) | Non-intrusive sponsored posts in feed |

**Note**: Integrated marketplace (purchase/payment/shipping) moved to Phase 2 (post-MVP). MVP includes product catalog only (shops list products, users contact directly via WhatsApp/phone).

### Free Tier vs Premium

**Critical Decision**: Free tier is **100% functional** (not crippled like Fishbrain).

| Feature | Free Tier | Premium (R$19.90/month) |
|---------|-----------|------------------------|
| Catch Logging | ✅ Unlimited | ✅ Unlimited |
| Feed | ✅ Full access | ✅ Full access |
| Map | ✅ Full map | ✅ + Heatmaps |
| Stats | ✅ Last 90 days | ✅ Lifetime |
| Predictions | ✅ 3/week | ✅ Unlimited |
| Booking | ✅ Unlimited | ✅ Priority support |

**Rationale**: Lower barrier to entry, faster user growth, commission revenue doesn't depend on subscriptions.

---

## 5. Technical Architecture

### Tech Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Mobile** | Flutter 3.16+ | Single codebase (iOS/Android/Web), native performance, excellent maps support |
| **Backend** | NestJS 10+ (TypeScript 5+) | Modular architecture, type safety, testability |
| **Database** | PostgreSQL 15+ + PostGIS | Geospatial native, ACID compliance, JSONB flexibility |
| **Cloud** | AWS | RDS, S3, CloudFront, ECS, ElastiCache, Rekognition |
| **Maps** | Mapbox + Google Maps | Mapbox ($4/1000) for viz, Google ($7/1000) for geocoding |
| **Payment** | PagBank | 3.99% fees, native split payment (88/12) |
| **Auth** | Firebase Auth | Google, Apple, Instagram OAuth |
| **ML/AI** | Phased approach | MVP: SQL stats → Post-MVP: scikit-learn → Year 2+: TensorFlow |

### Naming Convention (CRITICAL)

**All code/database names in ENGLISH**:
- ✅ `user_id`, `fishing_trip`, `catches`, `createCatch()`, `FishSpecies`
- ❌ `usuario_id`, `pescaria`, `capturas`, `criarCaptura()`, `EspeciePeixe`

**Rationale**: International standards, no special characters, easier for LLM code generation, future scalability.

**Portuguese only** in user-facing strings via i18n files.

---

## 6. Database Design

### Key Decisions

- **20 Tables**: users, fishing_trips, catches, fish_species, fishing_spots, bookings, competitions, fraud_validations, marketplace_items, etc.
- **Geospatial**: PostGIS `GEOGRAPHY(Point, 4326)` for lat/lng, GiST indexes
- **JSONB**: Flexible data (equipment, amenities, photos, EXIF) with GIN indexes
- **Partitioning**: catches by year, notifications by month (scalability)
- **UUIDs**: All primary keys (security, distributed systems)

### Data Model (Hybrid Approach)

**Question**: Individual catches or grouped trips?  
**Answer**: **Both** (hybrid model).

- **fishing_trips**: Container for multiple catches on same day/location
- **catches**: Individual fish, can belong to trip OR standalone
- **Flexibility**: Users post grouped (trip with 5 catches) OR individual (1 big catch highlight)

---

## 7. Anti-Fraud System (7 Layers)

**Goal**: Ensure catch data trustworthy for competitions, statistics, community trust.

| Layer | Check | Score Impact |
|-------|-------|--------------|
| **1. EXIF** | GPS matches location (±5km), timestamp within 7 days | 20% |
| **2. AI Image** | Cloudinary/Rekognition detects fish, species, size, environment | 30% |
| **3. Consistency** | Weight × length vs species average, location plausibility | 15% |
| **4. Behavioral** | User pattern (flags >80% "record catches"), frequency | 15% |
| **5. Community** | User reports (3+ reports trigger automated escalation) | 10% |
| **6. Video Proof** | Competition catches require 30-60s video (fish + measurement + release) | Required |
| **7. Automated Review** | AI-powered fraud detection + automated flagging system | Final decision |

**Validation Status**:
- ✅ **Validated**: Passed Layers 1-5, fraud score <30
- ✓ **Verified**: Passed Layers 1-5 + automated review, fraud score <50
- 🏆 **Competition-Certified**: Passed ALL 7 layers including video

**Penalties**:
1. Warning + catch removed
2. 30-day competitive mode ban
3. Permanent competitive mode ban
4. Permanent platform ban (severe fraud: deepfakes, stolen photos)

---

## 8. Compliance

### LGPD (Brazilian GDPR)

- ✅ Explicit consent for data processing (checkbox on signup)
- ✅ Right to data export (JSON format, 24-hour delivery)
- ✅ Right to deletion (30-day soft delete, then purge)
- ✅ DPO (Data Protection Officer) designated (founder/developer assumes legal role)
- ✅ Privacy Policy + Terms in Portuguese

### Competition Law (Law 5.768/1971)

**Requirements for Legal Competitions**:
- ✅ **Skill-based** (not lottery) - Biggest fish, most catches
- ✅ **No entry fee** (free to participate)
- ✅ **Voucher prizes only** (not cash) - Pesqueiro vouchers, tackle gear
- ✅ **18+ age requirement**
- ✅ **Public rules** displayed before entry
- ✅ **No SECAP authorization needed** (because skill-based)

**Implementation**: Form enforces R$0 entry fee, prizes must be "voucher" type (blocks cash).

---

## 9. Go-to-Market Strategy

### Launch Plan (6 months)

**Phase 1: Soft Launch (Month 1-2)**
- Beta with 500 invited anglers (São Paulo region)
- Partner with 5-10 pesqueiros for initial listings
- Goal: <5% crash rate, >70% D7 retention, NPS >40

**Phase 2: Public Launch (Month 3-4)**
- Open registration: SP, RJ, MG, PR (4 states)
- Target: 10K users
- Marketing: Instagram ads (R$40K), influencer partnerships (5 micro-influencers)

**Phase 3: National Rollout (Month 5-6)**
- All Brazil states
- Target: 50K users by end of Year 1
- Marketing: PR campaign, fishing expo booths, tackle shop partnerships

### User Acquisition

| Channel | CAC | Year 1 Budget | Target Users |
|---------|-----|---------------|--------------|
| Instagram Ads | R$8 | R$120K | 15K |
| Google Ads | R$12 | R$60K | 5K |
| Influencers | R$5 | R$50K | 10K |
| Expos | R$10 | R$50K | 5K |
| Organic (SEO) | R$0 | - | 15K |
| **Total** | **R$5.60** | **R$280K** | **50K** |

**LTV/CAC**: 7.4x (R$41.58 LTV ÷ R$5.60 CAC) - healthy target >3x

---

## 10. Financial Projections

| Metric | Year 1 | Year 2 | Year 3 |
|--------|--------|--------|--------|
| **Total Users** | 50K | 200K | 500K |
| **MAU** | 50K | 200K | 500K |
| **DAU** | 12.5K | 50K | 125K |
| **Booking Revenue** | R$353K | R$1.41M | R$3.53M |
| **B2B Revenue** | R$173K | R$693K | R$1.73M |
| **Premium Revenue** | R$90K | R$360K | R$900K |
| **Ads Revenue** | R$77K | R$305K | R$763K |
| **Total Revenue** | **R$693K** | **R$2.77M** | **R$6.93M** |
| **ARPU** | R$13.86 | R$13.85 | R$13.86 |
| **Gross Margin** | 70% | 75% | 80% |
| **Net Profit** | -R$250K | R$400K | R$1.8M |

**Profitability**: Month 20 (Q3 Year 2)

**Note on Marketplace**: Integrated marketplace (purchase/payment/shipping) added in Year 2+ Phase 2 (estimated +R$500K-2M additional revenue). MVP focuses on lower-investment features to accelerate time-to-market and reduce operational complexity.

---

## 11. Key Risks & Mitigation

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| **Fraud ruins trust** | High | Medium | 7-layer validation, AI-powered fraud detection, video proof for competitions |
| **Fishbrain enters Brazil** | High | Low | First-mover (6-month head start), local partnerships, Portuguese-first UX |
| **Low pesqueiro adoption** | High | Medium | Free listings, 88% revenue share, automated onboarding flows, proven ROI |
| **Seasonal usage drops** | Medium | High | Push notifications (optimal fishing times), year-round content (tutorials) |
| **LGPD non-compliance fine** | High | Low | Automated compliance checks, consent flows validated, data export automated |
| **Payment fraud** | Medium | Medium | PagBank fraud detection, 7-day hold, AI review >R$500 |

---

## 12. Success Metrics (KPIs)

### Product Metrics (Year 1)

| Metric | Target | Measurement |
|--------|--------|-------------|
| **MAU** | 50K | Firebase Analytics |
| **DAU/MAU Ratio** | >25% (12.5K DAU) | Firebase Analytics |
| **Catch Upload Rate** | >60% post ≥1 catch/month | PostgreSQL query |
| **Session Duration** | 15min average | Firebase Analytics |
| **D1/D7/D30 Retention** | 60% / 40% / 25% | Cohort analysis (Mixpanel) |
| **NPS** | >50 | In-app survey (quarterly) |
| **Fraud Accuracy** | >95% validated correct | Manual audit (100 samples/month) |

### Business Metrics (Year 1)

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Total Revenue** | R$693K | PagBank reports |
| **Booking Conversion** | >5% users book | Bookings ÷ MAU |
| **CAC** | <R$6 | Marketing spend ÷ new users |
| **LTV** | >R$41 (3-year) | ARPU × 3 years × retention |
| **LTV/CAC** | >7x | LTV ÷ CAC |

---

## 13. Development Plan

### Sprint 0: Infrastructure (2 weeks)
- Docker Compose setup (PostgreSQL, Redis, MinIO, Mailpit)
- Backend boilerplate (NestJS + TypeORM)
- Mobile boilerplate (Flutter + Riverpod)
- LLM configuration mandatory (GitHub Copilot OR Cursor)

### Sprints 1-3: Core Features (6 weeks)
- Auth (Firebase OAuth)
- Catch logging (photo upload, EXIF)
- Feed (chronological + algorithmic)
- Basic map (Mapbox)

### Sprints 4-6: Business Features (6 weeks)
- Pesqueiro profiles + booking
- Marketplace (tackle shops)
- Fraud validation (Layers 1-4)

### Sprints 7-10: Advanced Features (8 weeks)
- Competitions (sponsored tournaments)
- Video proof validation (Layer 6)
- Automated fraud review dashboard (Layer 7)
- Stats + basic predictions (SQL-based)

**Total MVP**: 6 months (24 weeks)

---

## 14. AI Development Infrastructure

**This project is 100% developed by AI agents (LLMs)**. No human developers, no salaries, no team management overhead.

### Quality Assurance for AI-Generated Code

**Critical tooling** (all automated, no human intervention):
1. **SonarQube**: Code quality gate, ≥80% coverage, 0 critical issues (PR blocking)
2. **E2E Tests**: Playwright (backend), Flutter Integration (mobile), Maestro (smoke tests)
3. **Visual Regression**: Percy (web) or Flutter Goldens (mobile) - catches UI breakage
4. **Lighthouse CI**: Performance ≥90, Accessibility ≥95, SEO ≥90 (PR blocking)
5. **Contract Testing**: Pact - ensures API compatibility (PR blocking)
6. **Git Hooks**: Husky + lint-staged - auto-format, lint, type-check before commit
7. **MCP Integration**: Docker + PostgreSQL + SonarQube servers for natural language queries

### Budget (12-month Bootstrap) - Aggressive FREE Tier Usage

**Critical Context**: This is a bootstrap project with **zero initial funding**. First 12 months MUST stay on FREE tier as much as possible.

| Category | Months 1-12 (Bootstrap) | Year 2+ (After Revenue) | Notes |
|----------|-------------------------|-------------------------|-------|
| **Infrastructure** | **R$0** | R$50K/year | 100% LOCAL (Docker): PostgreSQL, Redis, MinIO, Mailpit. Deploy to AWS ONLY after MVP complete |
| **LLM Tools** | R$0.12K-0.24K | R$0.12K-0.24K | GitHub Copilot $10/month OR Cursor $20/month (MANDATORY) |
| **External APIs** | R$0.6K-1.2K | R$94K/year | Minimize usage: defer Mapbox (use free tier), Cloudinary free tier 10K/month |
| **Marketing** | **R$0** | **R$30K/year** | 100% organic: SEO, fishing communities, partnerships - ZERO paid ads in bootstrap |
| **Tooling** | **R$0** | **R$0** | **Percy → Flutter Goldens (free)**, **New Relic → Grafana/Prometheus self-hosted**, **LaunchDarkly → Unleash self-hosted**, SonarQube self-hosted |
| **Total** | **R$0.72K-1.44K** | **R$174K/year** | **99% cost reduction during bootstrap, scale costs ONLY after revenue** |

**Cost Savings Strategies**:
1. **Visual Regression**: Use Flutter Goldens (mobile) + Playwright screenshots (backend) instead of Percy ($99/month = R$6K/year saved)
2. **APM**: Self-host Grafana + Prometheus on existing AWS EC2 instead of New Relic/Datadog (R$3-5K/year saved)
3. **Feature Flags**: Self-host Unleash (open-source) instead of LaunchDarkly (R$2-3K/year saved)
4. **Marketing**: Focus on organic growth (SEO, pesqueiro partnerships, fishing communities) instead of aggressive paid ads (R$250K → R$30K = R$220K saved)
5. **AWS Free Tier**: Maximize 12-month free tier (RDS 750h/month, S3 5GB, Lambda 1M requests)

**Revenue Before Investment**:
- Month 6-12: Target R$50-100K revenue from bookings + subscriptions
- Month 12-18: Target R$693K Year 1 revenue
- **Only seek sponsorship/investment AFTER proving traction** (10K+ users, R$100K+ revenue)

---

## 15. Why This Will Succeed

### Sustainable Competitive Moats

1. **First-Mover in Brazil**: No dedicated Brazilian fishing social network (all competitors foreign)
2. **Network Effects**: More users → more pesqueiro data → better predictions → more users
3. **Two-Sided Marketplace**: Anglers + Pesqueiros/Shops creates lock-in
4. **Data Moat**: Brazilian fish species data, pesqueiro locations, seasonal patterns (hard to replicate)
5. **Commission Model**: Lower barrier vs Fishbrain's paywall = faster growth
6. **Anti-Fraud Trust**: 7-layer validation = premium positioning

### Learnings from v1.0 (Rejected Decisions)

| v1.0 Decision | Why Rejected | v2.0 Decision |
|---------------|--------------|---------------|
| Mandatory gamification | User fatigue, excludes casual anglers | **Optional** (default OFF) |
| Aggressive freemium (paywall for map) | Slow growth, copy of Fishbrain | **Free tier 100% functional** |
| Subscription-first revenue | High churn, limits growth | **Commission-based** (bookings, marketplace) |
| Portuguese database names | International standards violation | **English names ONLY** |
| Individual catches only | Users want to post trips | **Hybrid** (trips + individual catches) |

---

## 16. Next Steps

### Immediate Actions (Week 1)

1. ✅ Planning v2.7 complete (LLM-first local development)
2. ✅ Committed & pushed to GitHub (branch: `planning-v2`)
3. ✅ LLM configuration files mandatory & automatic
4. ⏳ Begin Sprint 0 (Docker setup, LLM tools, Backend/Mobile boilerplate)

### Sprint 0 Deliverables (Week 2-3)

- [ ] Docker Compose running (PostgreSQL, Redis, MinIO, Mailpit)
- [ ] LLM tools configured (GitHub Copilot OR Cursor)
- [ ] Backend boilerplate (NestJS + TypeORM)
- [ ] Mobile app boilerplate (Flutter + Riverpod)
- [ ] Local development fully functional (R$0/month infrastructure)
- [ ] Monitoring (Sentry, CloudWatch, PagerDuty)

### Sprint 1 Kickoff (Week 4)

- [ ] Automated task prioritization (based on dependencies and ROI)
- [ ] Begin feature development (Auth, Catch logging)

---

## 16. Operational Costs Breakdown

### API Services (External Dependencies)

**Critical for Budgeting**: External API costs scale with usage and can become significant by Year 2-3.

| Service | Provider | Usage Model | Year 1 Cost | Year 3 Cost (500K users) | Notes |
|---------|----------|-------------|-------------|--------------------------|-------|
| **Maps Rendering** | Mapbox | $4/1000 loads | R$18K | R$180K | 50K users × 10 loads/day × 30 days × 12 months |
| **Geocoding** | Google Maps API | $7/1000 requests | R$6K | R$60K | 10K geocodes/month Year 1 → 100K/month Year 3 |
| **Photo Storage** | AWS S3 | $0.023/GB | R$2.4K | R$72K | 10GB/month Year 1 → 300GB/month Year 3 (1M photos) |
| **CDN (Photos)** | AWS CloudFront | $0.085/GB transfer | R$4.8K | R$144K | 20GB/month Year 1 → 600GB/month Year 3 |
| **AI Image Analysis** | Cloudinary/AWS Rekognition | $1/1000 images | R$3.6K | R$36K | 3K images/month Year 1 → 30K/month Year 3 |
| **Database** | AWS RDS (PostgreSQL) | db.t3.medium → db.r5.large | R$14.4K | R$86.4K | Scales with data volume |
| **Backend Compute** | AWS ECS Fargate | 2 vCPU, 4GB RAM | R$28.8K | R$115.2K | Scales with traffic |
| **Redis Cache** | AWS ElastiCache | cache.t3.micro → cache.r5.large | R$2.4K | R$28.8K | Scales with session volume |
| **Payment Processing** | PagBank | 3.99% per transaction | R$14K | R$140K | On booking revenue (R$353K → R$3.5M) |
| **Total Operational Costs** | - | - | **R$0.84K-1.8K** (FREE tier) | **R$94K** (scaled) | **R$862K** | Bootstrap: ~0.1% of revenue → Year 2+: ~13% revenue → Year 3: ~12% revenue |

### Cost Optimization Strategies

1. **Maps Caching** (Year 2): Implement aggressive Redis caching of map tiles → reduce Mapbox costs by 60%
2. **CDN Optimization** (Year 2): Use image compression (WebP, AVIF) → reduce CloudFront transfer by 40%
3. **Self-Hosted Mapbox** (Year 3): If costs >R$200K/year, migrate to self-hosted Mapbox GL JS
4. **Reserved Instances** (Year 2): AWS RDS/ECS reserved instances → save 30% on compute costs
5. **Cloudinary Alternative** (Year 3): Evaluate AWS Lambda@Edge for image transformation → reduce AI costs by 50%

**Target Gross Margin**: 70%-80% after operational costs

---

## 17. Bootstrap Strategy (Zero External Funding)

**Context**: This project starts with **ZERO external funding**. All decisions prioritize minimizing costs until revenue proves viability.

### Phase 1: Foundation (Month 1-6) - Minimal Spend

**Goal**: Build MVP, prove concept, acquire first 1K-5K users

**Budget**: R$240-600 total (R$20-50/month aggressive FREE tier)
- AWS Infrastructure: R$0.24K-0.6K (RDS Free Tier 750h/month, S3 5GB free, defer CloudFront)
- External APIs: R$0 (use free tiers: Cloudinary 10K/month, defer Mapbox premium)
- Marketing: R$0 (100% organic: SEO, fishing community partnerships)
- Tooling: R$0 (Flutter Goldens, Grafana self-hosted, Unleash self-hosted)

**Revenue Target**: R$10-30K (early pesqueiro subscriptions + small bookings)

**Tactics**:
1. **Organic Growth**:
   - Partner with 10-20 pesqueiros (free listings, win-win)
   - Post educational content on Instagram/YouTube (fishing tips, species guides)
   - Engage in fishing Facebook groups (Pescaria Club SP, Pesca Brasil, etc.)
   - SEO-optimized blog posts (200+ Brazilian fish species guides, pesqueiro reviews)
2. **Word-of-Mouth**:
   - Referral bonuses (invite 3 friends → unlock premium for 1 month)
   - Pesqueiro incentives (first 50 pesqueiros get 0% commission for 3 months)
3. **Minimal Paid Ads**:
   - Google Ads: R$1-2K/month (geotargeted: "pesqueiros perto de mim", "app de pesca brasil")
   - Instagram Ads: SKIP (too expensive, R$5+ CPM)

### Phase 2: Validation (Month 7-12) - Prove Traction

**Goal**: Reach 10K users, R$100K revenue, prove unit economics work

**Budget**: R$80-120K (scale AWS, small marketing increase)
- AWS Infrastructure: R$40K (scale RDS, ECS, S3)
- External APIs: R$30K (usage grows with users)
- Marketing: R$20-30K (if CAC <R$6 proven, increase spend)
- Tooling: R$0 (continue FREE tools)

**Revenue Target**: R$100-200K (10K users × R$10-20 ARPU)

**Metrics to Prove**:
- ✅ CAC <R$6 (customer acquisition cost)
- ✅ LTV >R$40 (lifetime value)
- ✅ LTV/CAC >7x (profitable unit economics)
- ✅ Retention D30 >25% (users stay engaged)
- ✅ NPS >50 (users recommend to friends)

**When to Seek Sponsorship**: ONLY AFTER proving these metrics. Investors want traction, not ideas.

### Phase 3: Growth (Month 13-18) - Seek Patrocinadores

**Goal**: Raise R$500K-1M from angel investors or strategic partners (tackle brands, fishing federations)

**Pitch**:
- ✅ 10K+ users (proven demand)
- ✅ R$100K+ revenue (proven monetization)
- ✅ LTV/CAC >7x (proven unit economics)
- ✅ D30 retention >25% (proven engagement)
- ✅ 100% AI-developed (low operational costs)

**Use of Funds**:
- R$300K Marketing (scale paid ads, influencer partnerships)
- R$100K AWS (scale infrastructure for 50K-100K users)
- R$100K Buffer (cash reserve for 6 months runway)

### Key Principles

1. **Revenue First, Investment Later**: Don't seek funding until you've proven the model works
2. **Organic > Paid**: Word-of-mouth and partnerships cheaper than ads
3. **FREE Tools First**: Use open-source alternatives (Grafana, Unleash, Flutter Goldens) until revenue justifies paid tools
4. **Measure Everything**: Track CAC, LTV, retention weekly - adjust tactics based on data
5. **Conserve Cash**: Aim for profitability by Month 20, not growth at all costs

---

## 18. Disaster Recovery & Backup Strategy

### Critical Data Protection

**RPO (Recovery Point Objective)**: 1 hour (max data loss acceptable)  
**RTO (Recovery Time Objective)**: 4 hours (max downtime acceptable)

| Data Type | Backup Strategy | Frequency | Retention | Recovery Method |
|-----------|-----------------|-----------|-----------|-----------------|
| **PostgreSQL Database** | RDS Automated Backups + Manual Snapshots | Continuous (Point-in-Time) + Daily Snapshots | 30 days | Restore from snapshot (15-30 min) |
| **Photos (S3)** | S3 Versioning + Cross-Region Replication | Real-time | Unlimited | Restore from version or replica bucket |
| **Redis Cache** | Daily RDB Snapshots | Daily 2AM UTC | 7 days | Rebuild cache from PostgreSQL (30 min) |
| **Application Code** | GitHub (private repo) | On every commit | Unlimited history | Redeploy from git tag |
| **Logs (CloudWatch)** | Archived to S3 | Real-time | 90 days | Query via Athena |
| **Secrets (Passwords, Keys)** | AWS Secrets Manager | Versioned | Last 10 versions | Update ECS task definition |

### Disaster Scenarios & Response

| Scenario | Impact | Response Time | Steps |
|----------|--------|---------------|-------|
| **RDS Failure (AZ outage)** | 5-10 min downtime | Automatic failover | RDS Multi-AZ auto-switches to standby |
| **RDS Corruption (bad migration)** | Data loss | 30 min | Restore from snapshot (last known good) |
| **S3 Region Failure** | Photos unavailable | 15 min | Switch CloudFront to replica bucket (us-west-2) |
| **ECS Service Crash** | API unavailable | 2 min | Auto-scaling launches new tasks |
| **Complete AWS Region Failure** | Full outage | 4 hours | Switch Route53 to DR region (requires pre-setup) |

### Backup Verification

- **Weekly**: Restore RDS snapshot to test environment (verify data integrity)
- **Monthly**: Full DR drill (restore entire stack to DR region)
- **Quarterly**: Tabletop exercise (simulate disaster, document learnings)

**Cost**: R$2.4K/year (RDS snapshots + S3 replication + DR region standby)

---

## 19. LGPD - Data Export Format Specification

### User Data Export (Article 18, LGPD)

**Trigger**: User requests data export via Settings → Privacy → "Download My Data"  
**Delivery**: Email with download link (expires in 7 days)  
**Format**: JSON (machine-readable) + CSV (human-readable)  
**Delivery Time**: 24 hours (automated)

### JSON Schema Example

```json
{
  "exportDate": "2026-02-12T10:30:00Z",
  "userId": "123e4567-e89b-12d3-a456-426614174000",
  "profile": {
    "email": "joao@example.com",
    "username": "joao_pescador",
    "displayName": "João Silva",
    "bio": "Pescador amador de SP",
    "city": "São Paulo",
    "state": "SP",
    "createdAt": "2026-01-15T08:20:00Z"
  },
  "catches": [
    {
      "catchId": "abc123...",
      "fishSpecies": "Tucunaré",
      "weightGrams": 5200,
      "lengthCm": 52,
      "caption": "Meu primeiro tucunaré!",
      "location": {"lat": -23.550520, "lng": -46.633308},
      "caughtAt": "2026-01-20T06:45:00Z",
      "photoUrls": [
        "https://s3.amazonaws.com/pescaria-catches/abc123.jpg?X-Amz-Expires=604800&..."
      ],
      "likes": 24,
      "comments": 5
    }
  ],
  "bookings": [
    {
      "bookingId": "def456...",
      "fishingSpotName": "Pesqueiro Lagoa Azul",
      "date": "2026-02-05",
      "totalPriceBRL": 300,
      "status": "completed"
    }
  ],
  "socialInteractions": {
    "following": ["user456", "user789"],
    "followers": ["user111", "user222"],
    "likedCatches": ["catch789", "catch101"]
  }
}
```

**Note**: Photo URLs are **signed S3 URLs** valid for 7 days (604800 seconds)

---

## 20. Quality Gates Validation

**Planning v2.7 Status**: ✅ **Complete** (100% automated validation, zero human approval)  

**Documents**:
- [x] README.md - Project overview
- [x] MAIN.md - Master reference (100K+ chars)
- [x] docs/planning/01-market-analysis.md - Competitive analysis (60K+ chars)
- [x] docs/02-prd.md - Product requirements (62K+ chars)
- [x] docs/03-database-design.md - Database schema (71K+ chars)
- [x] docs/README.md - Documentation index
- [x] EXECUTIVE_SUMMARY.md (this document)

**Approved By**: Automated Quality Gates (SonarQube + E2E + Visual Regression + Lighthouse CI)  
**Date**: February 13, 2026  
**Next Review**: Quarterly automated quality audit

---

## 21. Contact

**Project**: Pescaria App - Rede Social de Pesca do Brasil  
**GitHub**: https://github.com/matncb/pescaria-app  
**Branch**: planning-v2 (documentation-only)  
**Status**: 🟢 Planning Complete, Ready for Sprint 0

**Questions?** Check [MAIN.md](MAIN.md) first. Still stuck? Ask in #pescaria-app Slack.

---

**Last Updated**: February 13, 2026  
**Version**: 2.7 (LLM-First Local Development Edition)  
**Next Milestone**: Sprint 0 Complete (Week 3)
