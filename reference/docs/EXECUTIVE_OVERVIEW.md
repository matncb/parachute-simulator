# Pescaria App - Executive Overview

**Date**: February 13, 2026  
**Version**: 2.7 (LLM-First Local Development Edition)  
**Status**: Planning Complete - 100% LLM-assisted + 100% LOCAL development

---

## 📱 What Is Pescaria App?

**Brazilian fishing social network** that connects amateur anglers, fishing spots, tackle shops, and professional guides. Think "Instagram + Fishbrain + iFood" 100% focused on the Brazilian market.

---

## 🎯 Problem It Solves

### Casual Anglers
❌ **Today**: Hard to find good fishing spots (only outdated blogs), don't know where fish are being caught, foreign apps (Fishbrain) have little Brazil data
✅ **With Pescaria**: See real photos of recent catches on map, book fishing spots online, learn techniques from Brazilian community

### Fishing Spot Owners
❌ **Today**: Low occupancy on weekdays, depend on word-of-mouth, messy WhatsApp bookings
✅ **With Pescaria**: Advertise for free, receive online bookings (they keep 88% of revenue), users see real catches at their location

### Tackle Shops
❌ **Today**: Compete with Mercado Livre (15% commission, generic audience)
✅ **With Pescaria**: 8% commission, sell to engaged audience (active anglers), products appear in feed

### Fishing Guides
❌ **Today**: Hard to promote services, depend on referrals
✅ **With Pescaria**: Professional profile with specialties, reviews, photos from previous trips

---

## 🏗️ How It Works (User Journeys)

### 1️⃣ Registration and Onboarding

**Flow**:
```
Open app → Login with Google/Instagram/Email
         → Choose account type: Angler | Fishing Spot | Shop | Guide
         → Configure profile: name, city, photo
         → Quick tutorial (3 screens): "Register catches", "Explore fishing spots", "Join the community"
         → DONE! Go to feed
```

**Time**: ~2 minutes

---

### 2️⃣ Register a Catch (Core Feature)

**Flow**:
```
Tap on floating "+" button (FAB)
↓
Catch photo (camera or gallery)
↓
Form:
  - Species: [Tucunaré ▼] (autocomplete with 50+ Brazilian species)
  - Weight: [5.2] kg
  - Length: [52] cm (optional)
  - Location: [Pesqueiro Lagoa Azul] (search or pin on map)
    → OR: [Tietê River - Barra Bonita] (community marks rivers/lakes)
    → OR: [Sea - Copacabana Beach] (ocean fishing)
  - Caption: "My first tucunaré!" (max 500 chars)
  - Privacy: [Public ▼] | Friends | Private
↓
[SUBMIT]
↓
System automatically:
  1. Extracts GPS and date from photo (EXIF)
  2. Validates if photo has fish (AI via Cloudinary)
  3. Validates if weight/size are compatible
  4. Publishes to feed (if public)
  5. Shows pin on map
```

**Time**: ~1 minute

**Anti-Fraud (behind the scenes)**:
- EXIF GPS must match reported location (±5km)
- EXIF date must be recent (up to 7 days ago)
- If photo without EXIF = suspicious (might be from internet)
- AI detects if there's fish in photo
- AI estimates size vs reported weight
- Community can report (3+ reports = automated AI review)

---

### 3️⃣ Explore the Feed

**Flow**:
```
Open app → Initial feed (mix of algorithm + chronological)
↓
See catch cards:
  [Photo]
  @joao_pescador • 2 hours ago • São Paulo, SP
  "5.2kg Tucunaré at Pesqueiro Lagoa Azul! 🎣"
  [❤️ 24] [💬 5] [↗️ Share]
↓
Can:
  - Like (tap on heart)
  - Comment ("What a fish! What bait did you use?")
  - Share (WhatsApp, Instagram Stories)
  - Save (bookmark to see later)
  - Report (if suspected fraud)
↓
Infinite scroll (loads 20 more posts each scroll)
```

**Feed Algorithm** (hybrid):
- 50% of posts: people you follow (chronological)
- 30% of posts: catches near you (geolocation)
- 20% of posts: viral catches (many likes/comments)

---

### 4️⃣ Discover Fishing Spots on Map

**Flow**:
```
Tap on "Explore" tab
↓
Brazil map (Mapbox)
↓
Colored pins:
  🟢 Green = Commercial fishing spot
  🟢📅 Green + calendar = Fishing spot with online booking
  🟢🏨 Green + hotel = Fishing spot with lodging
  🔵 Blue = River (marked by community)
  🔷 Cyan = Lake
  🌊 Dark blue = Sea/Ocean
  🟡 Yellow = Brackish water (estuaries)
  🌴 Brown = Mangrove
  🟠 Orange = Tackle shop
↓
Tap on fishing spot pin
↓
Preview card:
  [Cover photo]
  Pesqueiro Lagoa Azul ⭐ 4.8 (124 reviews)
  R$150 day pass | 📅 Accepts booking | 🏨 Has lodging
  Ibiúna, SP - 45km from you
↓
Tap on card → Complete fishing spot profile
↓
See:
  - Photos (10+ photos of location)
  - Description
  - Amenities: Restaurant ✅ | Restrooms ✅ | Parking ✅ | Cabanas ✅ | Hotel/Inn ✅
  - Available species: Tucunaré, Tilápia, Carp, Pacu
  - Prices: Day pass R$150, Half day R$100
  - Hours: Mon-Sun, 6am-6pm
  - Reviews (users who fished there)
  - [BOOK ONLINE] button (if accepts booking)
  - Contact: WhatsApp, Phone, Website
```

**Map Filters**:
- "Show only with online booking"
- "Show only with lodging"
- "Show only rivers" / "lakes" / "sea"
- Distance: <10km, <50km, <100km
- Price: up to R$100, R$100-200, R$200+

---

### 5️⃣ Book a Fishing Spot

**Flow**:
```
Fishing spot profile → [BOOK ONLINE]
↓
Calendar:
  - Available days (green)
  - Full days (gray)
  - Capacity: 20 spots/day
↓
Select date: Saturday, February 15
Select number of anglers: [2 people]
↓
Summary:
  Pesqueiro Lagoa Azul
  15/02/2026 - 2 people
  R$150 × 2 = R$300
  App fee (12%): R$36
  TOTAL: R$336
↓
Payment: [PIX] or [Credit Card] (via PagBank)
↓
[CONFIRM BOOKING]
↓
✅ Booking confirmed!
  - Confirmation email
  - In-app notification
  - QR Code (show at fishing spot entrance)
↓
Automatic split:
  - Fishing spot receives: R$264 (88%)
  - Pescaria App keeps: R$36 (12%)
```

**Cancellation Policy**:
- 48h before = 100% refund
- <48h = 50% refund
- No-show = no refund

---

### 6️⃣ Hire a Fishing Guide

**Flow**:
```
"Explore" tab → [Fishing Guides]
↓
List of nearby guides:
  [Profile photo]
  Carlos Mendes - Professional Guide ⭐ 4.9 (87 reviews)
  Specialties: Tucunaré, Fly Fishing, Boat Fishing
  R$120/hour | Manaus, AM
  Languages: Portuguese, English
↓
Tap on guide → Complete profile
↓
See:
  - Bio
  - Specialties: Tucunaré, Peacock Bass, Fly Fishing
  - Service area: 100km radius from Manaus
  - Hourly rate: R$120/hour
  - Certifications: Licensed Captain ✅ | First Aid ✅
  - Languages: Portuguese, English, Spanish
  - Gallery: 15 photos from previous trips
  - Reviews (previous clients)
↓
[CONTACT VIA WHATSAPP] or [CALL]
↓
(User arranges directly with guide - no booking system in MVP)
```

**Monetization (Guides)**:
- Free tier: Basic profile
- Premium tier (R$99/month): Highlighted in searches, "Premium Guide" badge, sponsored posts

---

### 7️⃣ View Tackle Shop Products (Catalog)

**Flow**:
```
"Shop" tab
↓
Categories:
  - Rods
  - Reels/Baitcasters
  - Artificial Lures
  - Lines
  - Hooks
  - Accessories
↓
Search: "tucunaré lure"
↓
Results (products advertised by shops):
  [Photo]
  Artificial Lure Jig Head 14g - Tucunaré Color
  R$45.00
  Loja Pesca Total - São Paulo, SP (12km)
  ⭐ 4.7 (234 reviews)
  📍 Pick up at store | 📞 Direct contact
↓
Tap on product → Details
↓
See:
  - Product photos (up to 5 photos)
  - Complete description
  - Price (informative)
  - Available stock (yes/no)
  - Store information (address, hours)
↓
[CONTACT STORE VIA WHATSAPP] or [CALL] or [VIEW ON MAP]
↓
(User arranges purchase/pickup/delivery directly with store)
```

**Note**: Integrated purchase/payment/shipping system **out of MVP scope** (similar to lodging). Shops advertise products, users contact directly via WhatsApp/phone.

---

### 8️⃣ Participate in Competitions (Optional)

**Flow**:
```
Banner on feed: "🏆 Tucunaré Championship - R$5,000 in prizes!"
↓
Tap on banner → Competition details
↓
See:
  - Organizer: Pesqueiro Lagoa Azul
  - Date: February 15-28
  - Rules: Largest tucunaré caught
  - Prizes: 1st place R$2,000 (voucher), 2nd R$1,500, 3rd R$1,000
  - Requirements: 
    * Fish at Pesqueiro Lagoa Azul
    * Photo + mandatory video (showing measurement + release)
    * 18+ years
↓
[PARTICIPATE] (accept terms)
↓
During competition:
  - Register catch normally
  - Mark as "Competition Catch"
  - Upload 30-60s video (showing fish + measurement + release)
↓
System validates (7 anti-fraud layers):
  1. Photo/video EXIF
  2. AI detects fish + species
  3. AI estimates size
  4. Video shows clear measurement
  5. Behavioral analysis (is user already trustworthy?)
  6. Community can report
  7. Automated AI review (if necessary)
↓
✅ Catch validated → Appears in ranking
↓
End of competition:
  - Top 3 announced
  - Prizes (vouchers) sent via app
  - Winners appear on feed with 🏆 badge
```

**Brazilian Law**: Prizes can only be vouchers/products (not cash) according to Lei 5.768/1971

---

## 🎮 Gamification (Competitive Mode - OPTIONAL)

**Default = OFF** (respects casual anglers)

If user activates "Competitive Mode" in settings:

- ⭐ Reputation Points (0-1000)
  - +10 points per validated catch
  - +5 points per fishing spot review
  - +2 points per helpful comment
  - -50 points if catch rejected for fraud

- 🏅 Badges (achievements):
  - "First Catch"
  - "10 Different Species"
  - "Tucunaré Master" (50 tucunarés caught)
  - "Explorer" (fished in 20 different locations)
  - "100kg Accumulated"

- 📊 Monthly Rankings:
  - Biggest fish of the month
  - Most catches of the month
  - Most active (comments, likes)

**If Competitive Mode is off**: Badges/rankings/points don't appear (app becomes casual social network)

---

## 🛡️ Anti-Fraud System (7 Layers)

**Why is it important?**: Fake catches destroy credibility (Fishbrain problem)

### Layer 1: Photo EXIF
- Photo GPS must match reported location (±5km)
- Photo date must be recent (up to 7 days ago)
- If photo without EXIF = suspicious (might be from internet)

### Layer 2: Artificial Intelligence
- Cloudinary Rekognition detects: "Is there a fish in the photo?"
- Detects species: "Is it really a tucunaré?"
- Estimates size: "Does reported weight (5kg) match visual size?"
- Detects environment: "Is photo in real water or fake background?"

### Layer 3: Weight/Length Consistency
- Each species has typical weight×length ratio
- Example: Tucunaré 5kg ≈ 50-55cm
- If reporting 5kg and 30cm = SUSPICIOUS (wrong proportion)

### Layer 4: Behavioral Analysis
- Does user already have history of realistic catches? (trustworthy)
- Does user always post "records"? (suspicious)
- First post is already a world record? (very suspicious)

### Layer 5: Community Reports
- Any user can report
- 3+ reports = mandatory automated AI review
- Anonymous reporter (avoids retaliation)

### Layer 6: Mandatory Video (Competitions)
- For competitions: mandatory 30-60s video
- Video must show: fish + measurement + release
- AI/ML reviewer watches video

### Layer 7: Automated AI Review
- If fraud_score >70 = automated AI review queue
- AI moderator decides: Approve | Reject | Request more info
- Final decision within 48h

**Result**: Fraud score 0-100
- 0-30 = Trustworthy (automatically approved)
- 31-70 = Suspicious (automated AI review)
- 71-100 = Very suspicious (rejected or requires additional video)

---

## 💰 Revenue Model

### 1. Commission on Bookings (60% of revenue)
- 12% commission on each fishing spot booking
- Example: Booking R$300 → App keeps R$36, Fishing Spot R$264
- Year 1 Projection: 5,000 bookings/month × R$36 = R$180k/month

### 2. Premium Subscriptions (25% of revenue)
- **Premium Anglers** (R$19.90/month):
  - Ad-free feed
  - Advanced statistics (weight charts over time)
  - 365-day heatmap (free = 7 days)
  - "Premium" badge
- **Premium Fishing Spots** (R$199/month):
  - Highlighted on map (appears first)
  - Sponsored competitions
  - Analytics (how many people viewed profile)
- **Premium Guides** (R$99/month):
  - Highlighted in searches
  - "Premium Guide" badge
  - Sponsored posts on feed
- Year 1 Projection: 500 subscriptions × R$50 average = R$25k/month

### 4. Native Ads (15% of revenue)
- Equipment brands can sponsor posts
- Appear on feed (clearly marked as "Sponsored")
- R$5 CPM (cost per thousand impressions)
- Year 1 Projection: 10M impressions/month × R$5 CPM = R$50k/month

**Total Year 1 Projection**: R$266k/month = R$3.2M/year

**Note on Marketplace**: Purchase/payment/shipping system **postponed to Phase 2** (post-MVP). In MVP, shops only advertise products (catalog), users contact directly. This reduces technical complexity, infrastructure costs (no additional payment gateway), and operational risks (disputes, chargebacks, logistics).

---

## 🗺️ Types of Fishing Locations

### 🟢 Commercial Fishing Spots (Commercial)
- Paid locations, owner registers
- Has online booking (optional)
- May have lodging (hotel/inn)
- Example: Pesqueiro Lagoa Azul, Ibiúna/SP

### 🔵 Rivers (River)
- Marked by community
- Freshwater
- No owner (public)
- Example: Tietê River - Barra Bonita, Paraná River

### 🔷 Lakes/Reservoirs (Lake)
- Marked by community
- Freshwater
- No owner (public)
- Example: Paranoá Lake (Brasília), Billings Reservoir (SP)

### 🌊 Sea/Ocean (Sea)
- Ocean, coastal, offshore fishing
- Saltwater
- Extra information: depth, tide, current
- Example: Copacabana Beach, Angra dos Reis

### 🟡 Brackish Water (Brackish Water)
- Estuaries, river mouths
- Mix of freshwater + saltwater
- Example: Amazon River Estuary, Patos Lagoon (RS)

### 🌴 Mangroves (Mangrove)
- Coastal ecosystem
- Important for conservation
- Example: Guaratiba Mangrove (RJ), Suape (PE)

### 🟠 Tackle Shops (Tackle Shop)
- Marking where the shop is located
- User can buy/pick up products

---

## 👥 User Types

### 🎣 Angler (Angler) - Majority
- Uses app to register catches, explore fishing spots, participate in community
- Profile has: catches, followers, statistics

### 🏞️ Fishing Spot (Fishing Spot)
- Commercial fishing spot owner
- Profile has: photos, amenities, prices, booking calendar

### 🛍️ Tackle Shop (Tackle Shop)
- Sells equipment on marketplace
- Profile has: products for sale, buyer reviews

### 🧭 Guide (Guide)
- Professional offering guide services
- Profile has: specialties, hourly rate, certifications, languages, gallery

### 🌟 Influencer
- Angler with many followers
- Verified badge ✓
- Can earn with shop partnerships (sales commission)

---

## 🔐 Privacy and Security

### Catch Privacy
- **Public**: Everyone sees (appears on feed and map)
- **Friends**: Only followers see
- **Private**: Only you see

### Location Privacy
- Exact GPS **never** shown (only city/region)
- User can mark "Secret Location" (doesn't appear on map)
- Commercial fishing spots show exact location (that's their goal)

### Data Protection (LGPD)
- Explicit consent on registration
- User can export data (JSON)
- User can delete account (soft delete, 30 days to recover)
- Data anonymized after 2 years of inactivity

### Platform Security
- JWT tokens (access 15min, refresh 7 days)
- Revocable refresh tokens (if hack suspected)
- Rate limiting (prevents brute force)
- Input validation (prevents SQL injection, XSS)
- CSRF tokens in forms
- Mandatory SSL/TLS (HTTPS)
- Encrypted passwords (bcrypt)

---

## 📱 Technology

### Frontend (Mobile)
- **Flutter 3.16+** (iOS + Android with same code)
- **Dart 3.2+** (language)
- Mapbox for maps
- Firebase Auth for login

### Backend
- **NestJS 10+** (Node.js framework)
- **TypeScript 5+** (type-safe)
- **PostgreSQL 15+** (database)
- **PostGIS** (geolocation)
- **Redis 7** (feed cache)

### Cloud (AWS)
- **RDS** (PostgreSQL)
- **S3 + CloudFront** (photos/videos)
- **ECS** (Docker containers)
- **ElastiCache** (Redis)
- **Rekognition** (photo AI)
- **SES** (emails)

### Payments
- **PagBank** (PIX + card, automatic split)

### Quality
- **SonarQube** (mandatory, ≥80% coverage)
- **E2E Tests** (Playwright backend, Flutter Integration mobile)
- **CI/CD** (GitHub Actions, automatic deploy)

---

## 🚀 Launch Roadmap

### Sprint 0 (2 weeks) - Infrastructure
- ✅ AWS configured (RDS, S3, ECS, ElastiCache, CloudFront)
- ✅ Backup & Disaster Recovery (RDS automated, S3 versioning, cross-region replication)
- ✅ CI/CD pipeline (GitHub Actions)
- ✅ SonarQube configured (mandatory quality gate)
- ✅ Rate limiting (@nestjs/throttler + Redis)
- ✅ Feature flags (LaunchDarkly or Unleash)
- ✅ APM (New Relic or Datadog)
- ✅ Complete MCP setup (Docker 4h + PostgreSQL 16h + SonarQube 8h = 28h)
- ✅ E2E tests running (Playwright + Flutter Integration)
- ✅ Docker mandatory
- ✅ Database design finalized

### Sprint 1-4 (16 weeks) - MVP
**P0 Features (Must-Have)**:
- [ ] Registration/Login (Google, Instagram, Email)
- [ ] Register catch (photo, species, weight, location)
- [ ] Feed (chronological + algorithm)
- [ ] Map (fishing spots, rivers, lakes, sea)
- [ ] Fishing spot profile (photos, amenities, prices)
- [ ] Booking system (calendar, PagBank payment)
- [ ] Anti-fraud (7 layers)
- [ ] Search (species, locations, users)

**MVP Launch**: July 2026 (6 months)

### Sprint 5-8 (Post-Launch +3 months)
**P1 Features (Should-Have)**:
- [ ] Product catalog (shops advertise equipment, direct contact)
- [ ] Fishing guides (professional profiles)
- [ ] Reviews (fishing spots, guides, shops)
- [ ] Advanced statistics (charts)
- [ ] Short videos (<60s)

### Sprint 9-12 (Post-Launch +6 months)
**P2 Features (Nice-to-Have)**:
- [ ] Competitions (sponsored championships)
- [ ] Transactional marketplace (integrated purchase/payment/shipping system)
- [ ] Catch heatmap (where fish are being caught)
- [ ] Gamification (rankings, badges - optional)
- [ ] DMs (direct messages)
- [ ] ML predictions (best time to fish)

---

## 📊 Success Metrics (Year 1)

| Metric | Year 1 Target | How to Measure |
|---------|------------|------------|
| **Active users** | 50,000 | Firebase Analytics |
| **Registered catches** | 500,000 | Database count |
| **Fishing spot bookings** | 5,000/month | Bookings table |
| **Products advertised** | 5,000+ | Product listings (catalog) |
| **Total revenue** | R$3.2M/year | Revenue dashboard |
| **Retention D30** | >40% | Cohort analysis (Mixpanel) |
| **App Store Rating** | >4.5 ⭐ | App Store/Google Play |
| **NPS** | >50 | In-app survey |

---

## 🌍 Future Expansion (Year 2+)

### International
- Expand to Latin America (Argentina, Uruguay, Paraguay)
- Translation: Spanish
- Local species from each country

### New Features
- **Fishing forecast** (ML): "Best time to fish tucunaré tomorrow: 6-9am, 75% confidence"
- **Angler groups**: Create private groups (friends, fishing clubs)
- **Live streaming**: Stream fishing live
- **AR (Augmented Reality)**: Measure fish with camera (no measuring tape)
- **IoT**: Integration with fish finders (show depth, water temperature)

---

## ❓ Frequently Asked Questions (FAQ)

### How does the app differentiate from Fishbrain?
1. **100% Brazil**: Brazilian species, BR fishing spots, prices in R$
2. **Integrated booking**: Fishbrain doesn't have fishing spot booking
3. **Marketplace**: Fishbrain doesn't sell equipment
4. **Robust anti-fraud**: 7 layers (Fishbrain has fake catch problem)
5. **Low commission**: 8% vs 15% from other apps

### How does the app make money?
- 60% commission on fishing spot bookings (12% per booking)
- 25% premium subscriptions (R$19-199/month)
- 15% native ads (brands sponsor posts)
- **Marketplace with integrated purchase postponed to Phase 2** (MVP = catalog only)

### Why is gamification optional?
- Many anglers are casual (don't want to compete)
- Forcing rankings alienates casual users
- Competitive mode = opt-in (user's choice)

### How to avoid fake catches?
- 7 anti-fraud layers (EXIF, AI, behavioral analysis, community, video, automated AI)
- Suspicious catches don't appear in competitions
- Users with fraud history are banned

### Does the app work offline?
- Not fully, but:
  - Photos are saved locally and sync later
  - Offline map (previously downloaded tiles)
  - Catches queue up and upload when internet available

### Is GPS data private?
- Exact GPS **never** shown publicly
- Only city/region appears
- Commercial fishing spots show location (that's the goal)
- User can mark "Secret Location"

---

## 🎯 Next Steps

This is the **complete vision of Pescaria App**. 

**Now you can**:
1. ✅ Approve the planning (start development)
2. 🔄 Suggest general changes (features, flows, revenue model)
3. ❌ Reject specific parts (we'll adjust)

**Questions to consider**:
- Is the registration journey simple enough? (2 min is ok?)
- Does the booking system make sense? (12% commission is fair?)
- Is any fishing location type missing? (we already have fishing spots, rivers, lakes, sea, mangroves, brackish water)
- Is any user type missing? (we already have anglers, fishing spots, shops, guides, influencers)
- Is the anti-fraud model sufficient? (7 layers)
- Does the revenue model make sense? (commissions + subscriptions + ads)

**Document created**: [EXECUTIVE_OVERVIEW.md](EXECUTIVE_OVERVIEW.md)

---

**Version**: 2.7 (LLM-First Local Development Edition)  
**Last Update**: February 13, 2026  
**Status**: ✅ Ready for Sprint 0 - 100% LLM-assisted + 100% LOCAL development
