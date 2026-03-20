# Product Requirements Document (PRD) - Pescaria App

**Document Version**: 2.7 (LLM-First Local Development Edition)  
**Last Updated**: February 13, 2026  
**Development Model**: 100% LLM-assisted (MANDATORY) + 100% LOCAL development first  
**Target Launch**: Q3 2026 (6-month MVP)

---

## 1. Product Vision

**Mission**: Empower Brazilian anglers to discover, share, and improve their fishing experiences through a trusted, accessible, and locally-focused social platform.

**Vision Statement**: Become Brazil's #1 fishing social network by 2028 with 2M+ users, connecting anglers with pesqueiros, tackle shops, and each other while promoting sustainable fishing practices.

**Core Values**:
- 🇧🇷 **Brazil-First**: Portuguese language, local species, pesqueiros
- 🆓 **Accessible**: 100% functional free tier (no paywalls for basics)
- ✅ **Trustworthy**: 7-layer anti-fraud validation
- 🎮 **Optional Competition**: Gamify if you want, share casually if you don't
- 🌱 **Sustainable**: Promote catch & release, conservation awareness

---

## 2. Target Users (Personas)

### 2.1 Persona: Pescador Casual (Casual Angler)

**Profile**:
- **Name**: João Silva
- **Age**: 32
- **Location**: São Paulo, SP
- **Occupation**: IT Professional
- **Fishing Frequency**: 2-4x/month (weekends)
- **Tech Savvy**: High (uses Instagram, iFood, Uber daily)

**Goals**:
- Find good pesqueiros near São Paulo
- Share catches with friends without pressure
- Learn techniques from experienced anglers
- Book fishing spots online (avoid phone calls)

**Pain Points**:
- Can't find pesqueiro reviews (only outdated blogs)
- Fishbrain has limited Brazilian species/spots
- Doesn't want mandatory leaderboards/XP systems
- Distrusts fake record catches on social media

**Pescaria App Solution**:
- ✅ 1000+ pesqueiro listings with photos, reviews, pricing
- ✅ Casual sharing mode (no forced gamification)
- ✅ 7-layer fraud validation (trust the data)
- ✅ One-tap booking with PagBank/PIX

---

### 2.2 Persona: Dono de Pesqueiro (Fishing Spot Owner)

**Profile**:
- **Name**: Carlos Mendes
- **Age**: 48
- **Location**: Ibiúna, SP
- **Business**: Pesqueiro Lagoa Azul (20-year-old family business)
- **Challenge**: Low weekday occupancy, hard to reach new customers

**Goals**:
- Attract more customers (especially weekdays)
- Showcase facility (5 lakes, restaurant, cabins)
- Manage online bookings (reduce phone chaos)
- Prove quality with real customer catches

**Pain Points**:
- Relies on word-of-mouth (limited reach)
- Facebook ads expensive (R$500/month, low ROI)
- Manual booking via WhatsApp = errors, double bookings
- Can't showcase catches (customers forget to tag pesqueiro)

**Pescaria App Solution**:
- ✅ Free listing with photos, pricing, amenities
- ✅ Integrated booking system (88% revenue to pesqueiro)
- ✅ Auto-tagged catches when users fish at location
- ✅ Sponsored competitions (R$199 setup fee, drive traffic)

---

### 2.3 Persona: Lojista de Pesca (Tackle Shop Owner)

**Profile**:
- **Name**: Ana Costa
- **Age**: 35
- **Location**: Rio de Janeiro, RJ
- **Business**: Pesca & Cia (tackle shop, 10 years)
- **Challenge**: Online marketplaces (Mercado Livre) charge 15% commission

**Goals**:
- Sell more tackle/gear to engaged anglers
- Lower marketplace fees (8% vs 15% Mercado Livre)
- Target local anglers (80% customers live <10km from shop)
- Build brand loyalty (repeat customers)

**Pain Points**:
- Mercado Livre/Shopee too generic (anglers don't browse there for fishing)
- High commission fees eat profit margins
- Can't target ads to anglers specifically
- Competitors offer same products (price war)

**Pescaria App Solution**:
- ✅ Dedicated fishing marketplace (engaged audience)
- ✅ 8% commission (vs 15% Mercado Livre)
- ✅ Geotargeted listings (show to anglers in your region)
- ✅ Sponsored products (boost visibility in feed)

---

### 2.4 Persona: Influencer de Pesca (Fishing Influencer)

**Profile**:
- **Name**: Pedro "Tucuna" Santos
- **Age**: 28
- **Location**: Manaus, AM
- **Following**: 50K Instagram followers
- **Content**: Weekly fishing videos (Amazônia region)

**Goals**:
- Monetize content (sponsorships, affiliate sales)
- Build credibility (verified catches)
- Engage community (Q&A, tips, challenges)
- Cross-post to Instagram without effort

**Pain Points**:
- Hard to prove catches are real (followers question big fish)
- Sponsorship deals require proof of engagement
- Managing comments across multiple platforms
- Instagram algorithm unpredictable (reach drops)

**Pescaria App Solution**:
- ✅ Verified badge (7-layer fraud validation)
- ✅ Tackle shop partnerships (earn commission on sales)
- ✅ Competition prizes (sponsored by brands)
- ✅ One-tap cross-post to Instagram Stories

---

## 3. Core Features

### MVP Feature Roadmap (6 months)

**Must-Have (Launch Blockers)**:
- [x] User authentication (Firebase: Google, Apple, Instagram OAuth)
- [x] Catch logging (photo, species, weight, length, location)
- [x] Feed (chronological + algorithmic mix)
- [x] Map view (pesqueiros + public catch locations)
- [x] Pesqueiro profiles (listings with photos, pricing, booking)
- [x] Basic search (species, locations, users)
- [x] Anti-fraud (EXIF, AI, consistency checks)

**Should-Have (Post-Launch Month 1-3)**:
- [ ] Booking system (pesqueiro reservations with PagBank)
- [ ] Fishing guide profiles (search, contact)
- [ ] Product catalog (tackle shops list products, contact only)
- [ ] Advanced stats (personal dashboards, trends)
- [ ] Video uploads (short clips <60s)

**Nice-to-Have (Post-Launch Month 4-6)**:
- [ ] Competitions (sponsored tournaments)
- [ ] Integrated marketplace (purchase/payment/shipping system)
- [ ] ML predictions (best fishing times, species likelihood)
- [ ] Weather integration (forecasts, barometric pressure)
- [ ] Social features (DMs, groups)
- [ ] Gamification (optional leaderboards, badges)

---

## 4. Functional Requirements

### FR-AUTH: Authentication

**FR-AUTH-001**: User Registration
- **Description**: Users can create accounts using email, Google, Apple ID, or Instagram OAuth
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - User provides email + password OR OAuth provider
  - Email verification sent (6-digit code)
  - Profile setup: name, username, profile photo, location (city)
  - Terms of Service + Privacy Policy acceptance required
  - LGPD consent for data processing

**FR-AUTH-002**: Login/Logout
- **Priority**: P0
- **Acceptance Criteria**:
  - JWT tokens (access token 15min, refresh token 7 days)
  - Biometric login (fingerprint/Face ID) optional
  - "Remember me" keeps user logged in for 30 days
  - Logout clears tokens, redirects to login

**FR-AUTH-003**: Password Reset
- **Priority**: P0
- **Acceptance Criteria**:
  - "Forgot password" sends reset link to email
  - Link valid for 1 hour
  - New password must meet requirements (8+ chars, uppercase, number, special char)

---

### FR-CATCH: Catch Logging

**FR-CATCH-001**: Create Catch Post
- **Description**: Users log fish catches with photos, details, and location
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - Upload 1-5 photos (JPEG/PNG, max 10MB each)
  - Select species from 200+ Brazilian fish list
  - Enter weight (kg/g) and length (cm) - optional but encouraged
  - Add location (auto-detect GPS OR manual pin on map OR select pesqueiro)
  - Add caption (max 500 chars), tags (#tucunaré, #pantanal)
  - Choose validation level: Casual (no validation) OR Verified (fraud checks) OR Competition (video proof)
  - Privacy: Public / Friends Only / Private

**FR-CATCH-002**: Edit/Delete Catch
- **Priority**: P1
- **Acceptance Criteria**:
  - Users can edit caption, tags, privacy within 24 hours of posting
  - Cannot edit species, weight, length, location after posting (fraud prevention)
  - Delete removes catch from feed, keeps record for fraud tracking (30-day soft delete)

**FR-CATCH-003**: Catch Validation (Anti-Fraud)
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - **Layer 1 - EXIF**: Check GPS coordinates match reported location (±5km tolerance), timestamp within 7 days
  - **Layer 2 - AI Image**: Cloudinary AI detects fish species, size estimation, environment (water vs fake background)
  - **Layer 3 - Consistency**: Weight × length vs species average (flags outliers >2 std deviations)
  - **Layer 4 - Behavioral**: User history (flags users with >80% "record catches")
  - **Layer 5 - Community**: Other users can report suspicious catches (requires 3+ reports for automated escalation)
  - **Layer 6 - Video Proof**: For competition catches, 30-60s video required showing fish + measurement + release
  - **Layer 7 - Automated Review**: AI-powered system reviews flagged catches within 24 hours, escalates to admin dashboard only if confidence <80%
  - Validation status: ✅ Validated / ✓ Verified / 🏆 Competition-Certified / ⚠️ Under Review / ❌ Rejected

---

### FR-FEED: Social Feed

**FR-FEED-001**: View Feed
- **Description**: Users browse catches from followed users + recommended content
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - Default view: Mixed (50% following, 50% algorithmic recommendations)
  - Algorithmic ranking: engagement (likes, comments), recency, location proximity, species interest
  - Infinite scroll (load 20 posts per page)
  - Filters: Following Only / Nearby (<50km) / Species (select from list)

**FR-FEED-002**: Interact with Posts
- **Priority**: P0
- **Acceptance Criteria**:
  - Like (tap heart icon, counts visible)
  - Comment (max 300 chars, nested replies 1 level deep)
  - Share (copy link, share to Instagram/WhatsApp)
  - Report (spam, fraud, inappropriate content)
  - Save (bookmark for later)

**FR-FEED-003**: Notifications
- **Priority**: P1
- **Acceptance Criteria**:
  - Push notifications: new follower, like, comment, competition winner
  - In-app notification center (mark as read/unread)
  - Email digest (daily summary, user can opt-out)

---

### FR-MAP: Map View

**FR-MAP-001**: Pesqueiro Map
- **Description**: Users discover fishing spots on interactive map
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - Map shows pesqueiros within visible bounds (Mapbox GL)
  - Pesqueiro pins: color-coded by type (commercial/public/private/river/lake/sea/brackish/mangrove)
    - 🟢 Green: Commercial pesqueiros (basic)
    - 🔵 Blue: Rivers (community-marked, freshwater)
    - 🔷 Cyan: Lakes (community-marked, freshwater)
    - 🌊 Dark Blue: Sea/Ocean (saltwater, offshore fishing)
    - 🟡 Yellow: Brackish Water (estuaries, mixed salinity)
    - 🌴 Brown: Mangroves (coastal ecosystem)
    - 🟠 Orange: Tackle shops
  - **Pin badges** (overlay on green pesqueiro pins):
    - 📅 Calendar badge: Pesqueiro accepts online booking (`accepts_bookings = TRUE`)
    - 🏨 Hotel badge: Pesqueiro has accommodation (`amenities.hotel = TRUE` OR `amenities.inn = TRUE`)
    - Both badges can appear together on same pin
  - Tap pin shows preview card: name, photo, average rating, price, badges ("Accepts Booking", "Has Accommodation"), water type
  - Tap card opens full pesqueiro profile
  - **Search filters**:
    - By name
    - By amenities (restaurant, cabins, boat rental, hotel, camping)
    - "Only pesqueiros with online booking"
    - "Only pesqueiros with accommodation"
    - By spot type (pesqueiros, rivers, lakes, sea, brackish water, mangroves, tackle shops)
    - By water type (freshwater, saltwater, brackish)

**FR-MAP-002**: Catch Heatmap
- **Description**: Users see where fish are being caught
- **Priority**: P2 (Nice-to-Have, Post-Launch)
- **Acceptance Criteria**:
  - Heatmap layer shows catch density (last 30 days)
  - Filter by species (e.g., show only Tucunaré catches)
  - Filter by location type (pesqueiros, rivers, lakes, all)
  - Free tier: last 7 days, Premium tier: last 365 days
  - Heatmap includes catches from pesqueiros, rivers, and lakes

---

### FR-PESQUEIRO: Pesqueiro Listings

**FR-PESQUEIRO-001**: Create Pesqueiro Profile
- **Description**: Pesqueiro owners claim/create their spot listing
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - Free tier: basic profile (name, address, phone, 5 photos, description)
  - Premium tier (R$199/month): booking integration, highlighted listing, sponsored competitions
  - Location on map (GPS coordinates, auto-populated from address)
  - Pricing info: day pass, fishing modalities (fly, spinning, etc.), species available
  - Amenities checklist: restaurant, bathrooms, parking, cabins, boat rental, **hotel/inn/pousada** (accommodation), camping, WiFi, fish cleaning station, bait shop
  - Operating hours (days of week, open/close times)
  - **Note**: Accommodation booking system out of scope (MVP), but pesqueiros can advertise hotel/pousada services with external booking links (WhatsApp, website)

**FR-PESQUEIRO-002**: Booking System
- **Description**: Users book fishing spots online
- **Priority**: P1 (Should-Have, Launch +1 month)
- **Acceptance Criteria**:
  - Calendar shows available dates (pesqueiro owner sets capacity)
  - User selects date, number of anglers, payment method (PIX/Credit Card via PagBank)
  - 12% commission to Pescaria App, 88% to pesqueiro (split payment automatic)
  - Confirmation email + in-app notification
  - Cancellation policy: 48h before = full refund, <48h = 50% refund, no-show = no refund

**FR-PESQUEIRO-003**: Reviews and Ratings
- **Priority**: P1
- **Acceptance Criteria**:
  - Users who booked + checked-in can leave review (1-5 stars + text)
  - Rating categories: cleanliness, staff, facilities, fish availability
  - Pesqueiro owner can respond to reviews (1 response per review)
  - Average rating displayed on profile (min 3 reviews to show)

**FR-PESQUEIRO-004**: Mark Catches on Rivers and Lakes
- **Description**: Users can mark catches on natural water bodies (rivers, lakes, sea, estuaries, mangroves) beyond commercial pesqueiros
- **Priority**: P0 (Must-Have)
- **Acceptance Criteria**:
  - When logging a catch, user can select location type:
    - "Pesqueiro" (commercial fishing spot)
    - "River" (freshwater river)
    - "Lake" (freshwater lake/reservoir)
    - "Sea/Ocean" (saltwater, offshore, beach fishing)
    - "Brackish Water" (estuaries, river mouths, mixed salinity)
    - "Mangrove" (coastal mangrove ecosystem)
    - "Tackle Shop" (store location)
  - User pins exact location on map (GPS coordinates) and optionally names it:
    - River: "Rio Tietê - Barra Bonita"
    - Lake: "Lago Paranoá"
    - Sea: "Praia de Copacabana - Offshore", "Angra dos Reis - Ilha Grande"
    - Brackish: "Estuário do Rio Amazonas", "Lagoa dos Patos"
    - Mangrove: "Mangue de Guaratiba", "Manguezal de Suape"
  - Community-contributed spots: If multiple users mark same area (±500m), app suggests existing spot name
  - Spots without owners: Natural water bodies are public, no single owner (unlike pesqueiros)
  - Map view shows: 
    - Commercial pesqueiros (green pins)
    - Rivers (blue pins)
    - Lakes (cyan pins)
    - Sea/Ocean (dark blue pins)
    - Brackish water (yellow pins)
    - Mangroves (brown pins)
    - Tackle shops (orange pins)
  - Filter map by spot type: "Show only rivers", "Show only sea", "Show only pesqueiros", etc.
  - Additional info for sea/brackish/mangrove spots:
    - Tide info (best time: high tide, low tide, slack tide)
    - Salinity level (fresh, brackish, salt)
    - Average depth (meters)
    - Current strength (calm, moderate, strong)
    - Bottom type (rocky, sandy, muddy)

---

### FR-GUIDES: Professional Fishing Guides

**FR-GUIDES-001**: Create Guide Profile
- **Description**: Professional fishing guides can create profiles to advertise services
- **Priority**: P1 (Should-Have, Launch +1 month)
- **Acceptance Criteria**:
  - User selects account type "Fishing Guide" during registration (or upgrade later)
  - Profile includes:
    - Business name (or personal name)
    - Bio (up to 500 chars)
    - Specialties (multi-select: tucunaré, peacock bass, fly fishing, boat fishing, river fishing, lake fishing, offshore, etc.)
    - Service area (city/state or GPS radius - "I guide in 50km radius from Manaus")
    - Hourly rate (BRL, displayed on profile)
    - Certifications (optional: licensed captain, first aid, fishing instructor, etc.)
    - Languages (pt-BR, English, Spanish)
    - Photos: profile photo, cover photo, gallery (up to 10 photos of past trips/catches)
    - Contact: phone (WhatsApp link), email, website/Instagram
  - Free tier: basic profile listing
  - Premium tier (R$99/month): highlighted in guide search, badge "Premium Guide", sponsored catch posts

**FR-GUIDES-002**: Browse and Book Guides
- **Description**: Users can search for guides by location/specialty
- **Priority**: P1 (Should-Have, Launch +1 month)
- **Acceptance Criteria**:
  - "Find a Guide" section in Explore tab
  - Search filters: location (city or "near me"), specialty (tucunaré, fly fishing, etc.), price range, rating
  - Guide listing shows: name, rating (1-5 stars), hourly rate, distance from user, specialties
  - Tap guide profile → see full details, reviews, contact button (WhatsApp/phone)
  - **Note**: Booking/payment system out of scope (MVP). Users contact guides directly via WhatsApp/phone. Future: integrate booking calendar + payment.

**FR-GUIDES-003**: Guide Reviews
- **Description**: Users can review guides they hired
- **Priority**: P2 (Nice-to-Have, Launch +3 months)
- **Acceptance Criteria**:
  - Users can leave review for guide (1-5 stars + text)
  - Rating categories: knowledge, professionalism, equipment quality, value for money
  - Guide can respond to reviews (1 response per review)
  - Average rating displayed on profile (min 3 reviews to show)
  - **Anti-Fraud**: Only users who contacted guide (via in-app WhatsApp link) can review (track link clicks)

---

### FR-MARKETPLACE: Tackle Shop Product Catalog

## 🛒 Marketplace Roadmap (CRITICAL CLARIFICATION)

**Important Decision**: Marketplace functionality is phased to reduce MVP complexity and operational overhead.

### Phase 1: MVP (Months 1-6) - CATALOG ONLY

**What's Included**:
- ✅ Tackle shops create product listings
- ✅ Products displayed with photos, prices, descriptions
- ✅ Users contact shops directly via WhatsApp/phone
- ✅ Shops pay R$149/month for premium listing (100 products)

**What's NOT Included (MVP)**:
- ❌ **NO integrated checkout flow** (add to cart, payment in app)
- ❌ **NO payment processing** (no PagBank integration for marketplace)
- ❌ **NO commission on sales** (0% commission model in Phase 1)
- ❌ **NO order tracking** (no order management system)
- ❌ **NO shipping integration** (no Correios API)

**Business Model Phase 1**: Subscription revenue only (R$149/month premium tier)  
**Similar to**: OLX, Facebook Marketplace (catalog + direct contact)

### Phase 2: Year 2 (Months 7-12+) - INTEGRATED E-COMMERCE

**What's Added** (if Phase 1 shows traction):
- ✅ Integrated checkout (cart, payment via PagBank)
- ✅ Commission model: 8% on each sale
- ✅ Order tracking (order status, shipping updates)
- ✅ Shipping integration (Correios API, freight calculation)
- ✅ In-app customer support (order issues, refunds)

**Business Model Phase 2**: Subscription (R$149/month) + 8% commission  
**Estimated Additional Revenue (Year 2)**: R$500K-2M depending on adoption

**Rationale for Phased Approach**:
1. **Lower MVP cost**: No payment processing = 6 fewer weeks of development
2. **Lower operational risk**: No order management = less customer support burden
3. **Faster time-to-market**: Focus on core features (catches, bookings)
4. **Validate demand first**: See if shops/users adopt catalog before building full e-commerce

---

**FR-MARKETPLACE-001**: Product Listings (Catalog Only)
- **Description**: Tackle shops list products in catalog (no integrated purchase)
- **Priority**: P2 (Nice-to-Have, Launch +3 months)
- **Acceptance Criteria**:
  - Product form: name, category (rods, reels, lures, line, etc.), price, stock status (available/out of stock), photos (1-5), description
  - Free tier: Up to 20 products
  - Premium tier (R$149/month): Up to 100 products, highlighted listings, badge "Verified Shop"
  - Contact buttons: WhatsApp link, phone, "View on Map" (shows shop location)
  - **Note**: No integrated checkout/payment/shipping system (Phase 1 MVP)

**FR-MARKETPLACE-002**: Browse Products (Catalog Only)
- **Priority**: P2
- **Acceptance Criteria**:
  - Browse by category, search by keyword
  - Filter: price range, location (<10km, <50km, all), shop rating
  - Tap product → See details, photos, shop info
  - [CONTACT SHOP] button → Opens WhatsApp or phone dialer
  - User arranges purchase/pickup/delivery directly with shop
  - **Note**: No cart, no checkout, no order tracking in MVP Phase 1

**FR-MARKETPLACE-003**: Shop Reviews
- **Priority**: P3 (Post-MVP)
- **Acceptance Criteria**:
  - Users can leave review for shops (1-5 stars + text)
  - Rating categories: product quality, service, location convenience
  - Shop owner can respond to reviews
  - Average rating displayed on shop profile (min 3 reviews)

---

### FR-COMP: Competitions

**FR-COMP-001**: Create Competition
- **Description**: Pesqueiros sponsor fishing tournaments
- **Priority**: P2 (Nice-to-Have, Launch +3 months)
- **Acceptance Criteria**:
  - Setup fee: R$199 (pesqueiro pays)
  - Competition details: name, start/end date, rules, prizes (vouchers only, no cash per Law 5.768/1971)
  - Entry requirements: 18+ age, video proof mandatory, must fish at sponsor's pesqueiro
  - Categories: biggest fish (by species), most catches, longest fight time
  - Prizes: pesqueiro vouchers, tackle shop products (donated by sponsors)

**FR-COMP-002**: Participate in Competition
- **Priority**: P2
- **Acceptance Criteria**:
  - User opts-in to competition (accepts rules)
  - Submit competition catch: photo + 30-60s video showing fish + measurement + release
  - 7-layer fraud validation (automated AI review within 24h)
  - Leaderboard updates real-time (verified catches only)
  - Winners announced at competition end date, prizes distributed via app (voucher codes)

---

### FR-STATS: Statistics and Analytics

**FR-STATS-001**: Personal Dashboard
- **Description**: Users see their fishing stats over time
- **Priority**: P2 (Nice-to-Have, Launch +4 months)
- **Acceptance Criteria**:
  - Total catches, total weight, biggest fish, most-caught species
  - Charts: catches per month, weight trend, species breakdown
  - Milestones: 10 catches, 50 catches, 100 catches (unlocks badges)
  - Free tier: last 90 days, Premium tier: lifetime stats

**FR-STATS-002**: ML Predictions (Phase 2)
- **Description**: AI predicts best fishing times/locations
- **Priority**: P3 (Post-MVP, Year 2+)
- **Acceptance Criteria**:
  - Input: weather, barometric pressure, moon phase, historical catch data
  - Output: "Best time to fish: Tomorrow 6-9am, species: Tucunaré, confidence: 75%"
  - Free tier: 3 predictions/week, Premium tier: unlimited

---

### FR-SOCIAL: Social Features

**FR-SOCIAL-001**: Follow/Unfollow Users
- **Priority**: P1
- **Acceptance Criteria**:
  - Tap "Follow" button on user profile
  - Following list visible on profile page
  - Feed shows posts from followed users

**FR-SOCIAL-002**: Direct Messages (Phase 2)
- **Priority**: P3 (Post-MVP)
- **Acceptance Criteria**:
  - 1-on-1 text messages (no group chats in MVP)
  - Max 10 new conversations/day (anti-spam)
  - Block/report users

---

### FR-GAMIFICATION: Optional Competitive Mode

**FR-GAMIFICATION-001**: Opt-In to Competitive Mode
- **Description**: Users choose to enable rankings/badges
- **Priority**: P2 (Nice-to-Have, Launch +5 months)
- **Acceptance Criteria**:
  - Default: OFF (no leaderboards, no XP)
  - User can toggle ON in settings (enables rankings, badges)
  - Separate "Rankings" tab (not visible unless opted-in)
  - Rankings: monthly leaderboard (biggest fish, most catches, most active)
  - Badges: unlock achievements (first catch, 10 species, 100kg total weight)

---

## 4.5 Growth & Engagement Strategy

**Context**: For a project developed 100% by LLMs with no initial funding, organic growth and engagement are critical for viability.

### Optimized Onboarding

**GR-ONBOARD-001**: Interactive Tutorial (3 Steps)
- **Description**: New users go through a guided tutorial when opening the app for the first time
- **Priority**: P0 (Must-Have)
- **Steps**:
  1. **"Log Your Catch"**: Animation showing photo → species → save (15s)
  2. **"Explore Fishing Spots"**: Map demo with pesqueiro pins and filters (15s)
  3. **"Join the Community"**: Feed example with likes/comments (15s)
- **Skip Option**: Can skip tutorial, but remains available in Settings → "View Tutorial Again"
- **Completion Reward**: "Beginner Angler" badge after completing tutorial

**GR-ONBOARD-002**: Gamified First Steps
- **Description**: Simple task checklist for new users
- **Priority**: P1
- **Tasks**:
  - ✅ Complete profile (photo + bio) → +50 XP (if competitive mode ON)
  - ✅ Post first catch → "First Catch" badge
  - ✅ Follow 5 anglers → "Sociable" badge
  - ✅ Explore 10 pesqueiros on map → "Explorer" badge
  - ✅ Give 10 likes → "Community" badge
- **Progress Bar**: Shows 0-5 tasks completed with visual incentive
- **Benefits**: Users who complete 80%+ of tasks have 3x better D30 retention

---

### Strategic Push Notifications

**GR-NOTIF-001**: Behavior-Based Notifications
- **Description**: Smart push notifications to bring users back
- **Priority**: P1 (Launch +2 months)
- **Types**:
  - **Fishing Reminders**: "Best time to fish today: 6am-9am 🌅" (based on prediction)
  - **Social**: "João liked your Tucunaré catch" (real-time)
  - **Weekly Summary**: "You got 15 likes this week! 🎣" (Sunday 6pm)
  - **Inactive Users**: "We miss you! See what you've been missing..." (after 7 days inactive)
  - **Nearby Activity**: "3 recent catches at Pesqueiro Lagoa Azul (5km from you)" (location-based)
  - **Seasonal**: "Pirarucu season has started! 🐟" (based on fish calendar)
- **Opt-Out**: User can disable each notification type in Settings
- **Best Practices**: Max 3 notifications/week to avoid spam

**GR-NOTIF-002**: Weekly Email Digest
- **Description**: Summary email sent Sunday 6pm
- **Priority**: P2
- **Content**:
  - Top 3 catches of the week (most liked)
  - 3 recommended fishing spots (based on location)
  - Your progress: X catches, Y likes, Z followers
  - Call-to-action: "Post your next catch"
- **Opt-Out**: "Unsubscribe" link in footer (LGPD compliance)

---

### Referral Program

**GR-REFER-001**: Invite Friends, Get Premium
- **Description**: Referral program for viral growth
- **Priority**: P1 (Launch +3 months)
- **Mechanics**:
  - User shares unique link: `pescaria.app/r/joao123`
  - Friend signs up via link → Both get **1 week of Premium free**
  - Invite 3 friends who post ≥1 catch → **1 month of Premium free**
  - Invite 10 friends → **3 months of Premium free**
- **Tracking**: Unique UUID per user, tracking via Firebase Dynamic Links
- **Fraud Prevention**: IP verification (can't refer themselves), device fingerprinting
- **Display**: "Ambassador" badge for users with 10+ referrals

**GR-REFER-002**: Referral Leaderboard (Optional)
- **Description**: Ranking of top "ambassadors"
- **Priority**: P3 (Nice-to-Have)
- **Incentive**: Top 10 ambassadors of the month get featured in feed + special badge

---

### Seasonal Campaigns

**GR-SEASON-001**: Seasonal Events
- **Description**: Themed campaigns for engagement
- **Priority**: P2
- **Examples**:
  - **Dia do Pescador (June 29)**: Special competition, prizes, exclusive badge "Dia do Pescador 2026"
  - **Pirarucu Season (May-October)**: In-app banner, guide on where to fish for pirarucus
  - **Black Friday**: 50% off annual Premium (R$119 → R$59)
  - **New Year**: "2026 Retrospective": Your catches, species, pesqueiros visited (Spotify Wrapped style)
- **Notification**: Push notification 1 day before event

**GR-SEASON-002**: Monthly Challenges
- **Description**: Optional challenges for engagement
- **Priority**: P2
- **Examples**:
  - "Diversity Month": Catch 10 different species → "Versatile Angler" badge
  - "Exploring SP": Visit 5 pesqueiros in São Paulo → "São Paulo Pioneer" badge
  - "Sustainable Mode": Post 10 catches with catch & release → "Conservationist" badge
- **Display**: Progress visible in "Challenges" tab (if competitive mode ON)

---

### Progressive Disclosure

**GR-UX-001**: Progressive Feature Disclosure
- **Description**: Don't show all features at once (avoid overwhelm)
- **Priority**: P1
- **Strategy**:
  - **Day 1**: Focus on catch logging + feed (core loop)
  - **Day 3**: Introduce map (tooltip: "Discover fishing spots near you 📍")
  - **Day 7**: Introduce booking (tooltip: "Book pesqueiros online 📅")
  - **Day 14**: Introduce competitive mode (tooltip: "Want to compete? Enable competitive mode ⚙️")
- **Implementation**: Feature flags + user cohort tracking

---

### Content Strategy (SEO & Community)

**GR-CONTENT-001**: Educational Content Blog
- **Description**: 200+ SEO-optimized articles to attract organic traffic
- **Priority**: P2 (Launch +4 months)
- **Topics**:
  - **Species Guides**: "How to Fish for Tucunaré: Complete Guide" (200 species)
  - **Techniques**: "10 Fly Fishing Techniques for Beginners"
  - **Pesqueiros**: "Top 20 Fishing Spots in São Paulo (2026)"
  - **Regulations**: "Minimum Fish Size by State (IBAMA)"
- **SEO Target**: Long-tail keywords ("how to fish traíra in pantanal", "fishing spots near Campinas")
- **Traffic Goal**: 100K organic visits/month by Year 2

**GR-CONTENT-002**: Educational Videos (YouTube)
- **Description**: YouTube channel with tutorials and reviews
- **Priority**: P3
- **Content Ideas**:
  - "How to Use Pescaria App (Complete Tutorial)"
  - "Top 10 Catches of the Week"
  - "Review: Pesqueiro Lagoa Azul in Ibiúna"
- **Monetization**: Google Ads + affiliate links to tackle shops

---

### Social Proof

**GR-PROOF-001**: Public Metrics Display
- **Description**: Show numbers for social validation
- **Priority**: P1
- **Where**:
  - Homepage (pre-login): "Join 50,000 anglers" (updated monthly)
  - Feed: "1.2 million catches logged"
  - Pesqueiro Profile: "324 anglers visited this month"
- **Psychology**: Social proof increases conversion by 15-30%

**GR-PROOF-002**: Verified Badges
- **Description**: Badges for trusted users/pesqueiros
- **Priority**: P2
- **Types**:
  - ✅ **Verified User**: More than 50 validated catches
  - 🏆 **Competition Winner**: Won ≥1 official competition
  - 🌟 **Trusted Pesqueiro**: 4.5+ rating, 50+ reviews
  - 🎣 **Fishing Guide Pro**: Verified professional guide (CNPJ validated)

---

### Habit Loops (Retention)

**GR-HABIT-001**: Optimal Timing Notifications
- **Description**: Send notifications when user is most likely to engage
- **Priority**: P2
- **Strategy**:
  - Analyze history: João usually opens app Saturday 7am (before going fishing)
  - Send notification Friday 8pm: "Forecast for tomorrow: Perfect day for fishing! 🌤️"
  - **ML Model** (Post-MVP): Predict best time based on individual history

**GR-HABIT-002**: Streaks
- **Description**: Encourage daily usage
- **Priority**: P2 (Nice-to-Have, if competitive mode ON)
- **Mechanics**:
  - 🔥 Streak counts consecutive days with ≥1 catch posted
  - Display: "🔥 7 days" on profile
  - Milestone badges: 7 days, 30 days, 100 days, 365 days
  - **Caution**: Don't force (optional), to avoid excessive pressure

---

### B2B Features (Pesqueiros & Lojas)

**GR-B2B-001**: Dashboard Analytics for Pesqueiros
- **Description**: Metrics panel for pesqueiro owners
- **Priority**: P2 (Launch +4 months)
- **Metrics**:
  - **Occupancy**: Occupancy rate (bookings / capacity) by day/week/month
  - **Revenue**: Total booking revenue, split by PagBank/PIX
  - **Demographics**: Age, city of origin of visitors
  - **Peak Times**: Times/days with most bookings
  - **Catch Stats**: Most caught species, average weight
- **Export**: Monthly PDF/CSV download (automatic email delivery)
- **Access**: Premium pesqueiros only (R$199/month)

**GR-B2B-002**: Automated Reports
- **Description**: Monthly email report delivery
- **Priority**: P3
- **Content**:
  - "September 2026 Summary: 45 bookings, R$6,750 revenue, 4.7★ rating"
  - Charts: Occupancy trend, reviews sentiment, competitor comparison
- **Benefit**: Pesqueiro sees Premium ROI (justifies R$199/month)

**GR-B2B-003**: Affiliate Program (Anglers Refer Pesqueiros)
- **Description**: Anglers earn commission for bringing new pesqueiros
- **Priority**: P3 (Year 2)
- **Mechanics**:
  - Angler shares link: "Register your pesqueiro: pescaria.app/b/joao123"
  - Pesqueiro signs up via link + subscribes to Premium (R$199/month)
  - Angler earns **5% recurring commission** (R$10/month while pesqueiro is active)
  - Top referrers: "Pescaria Partner" badge
- **Goal**: Accelerate B2B acquisition without paid marketing

---

### Community Building

**GR-COMM-001**: Local Groups
- **Description**: Regional communities (future - Phase 2)
- **Priority**: P4 (Year 2+)
- **Examples**: "São Paulo Anglers", "Pantanal Fishing Club", "Rio de Janeiro Sea Fishing"
- **Features**: Group-exclusive posts, local events, marketplace

**GR-COMM-002**: Discussion Forums
- **Description**: Reddit-style Q&A (future - Phase 2)
- **Priority**: P4
- **Topics**: Techniques, equipment, regulations, species identification

---

### Growth Metrics (KPIs)

| Metric | Target Year 1 | Target Year 3 | Tool |
|---------|---------------|---------------|------------|
| **CAC (Customer Acquisition Cost)** | <R$6 | <R$4 | Marketing spend ÷ new users |
| **Viral Coefficient (k-factor)** | 0.5 (each user brings 0.5 new users) | 1.2 (viral growth) | Referrals / Total users |
| **D1/D7/D30 Retention** | 60%/40%/25% | 70%/50%/35% | Cohort analysis |
| **Engagement (DAU/MAU)** | 25% | 35% | Firebase Analytics |
| **NPS (Net Promoter Score)** | 50+ | 70+ | In-app survey |
| **Organic Traffic** | 50K visits/month | 300K visits/month | Google Analytics |
| **Referral Rate** | 10% users refer friends | 25% users refer friends | Referral tracking |

---

## 5. Non-Functional Requirements (NFRs)

### NFR-PERFORMANCE

**NFR-PERF-001**: App Launch Time
- **Requirement**: Cold start <3s on mid-range Android (Samsung A53) with 4G connection
- **Measurement**: Firebase Performance Monitoring

**NFR-PERF-002**: Feed Load Time
- **Requirement**: Initial 20 posts load <2s, infinite scroll next page <1s
- **Measurement**: Lighthouse, Firebase Performance

**NFR-PERF-003**: Image Upload
- **Requirement**: 5MB photo uploads complete <10s on 4G, <5s on WiFi
- **Measurement**: AWS CloudWatch (S3 upload times)

---

### NFR-SCALABILITY

**NFR-SCALE-001**: Database
- **Requirement**: PostgreSQL handles 500K users, 10M catches, 100K concurrent connections
- **Strategy**: Read replicas (3x), partitioning by year (catches table), Redis caching (hot data)

**NFR-SCALE-002**: API
- **Requirement**: NestJS backend handles 10K requests/second at p99 latency <500ms
- **Strategy**: Horizontal scaling (AWS ECS), Load Balancer (ALB), CloudFront CDN

---

### NFR-SECURITY

**NFR-SEC-001**: Data Encryption
- **Requirement**: All data encrypted at rest (AES-256) and in transit (TLS 1.3)
- **Implementation**: AWS RDS encryption, S3 encryption, HTTPS only

**NFR-SEC-002**: Authentication
- **Requirement**: JWT tokens with RS256 signing, refresh tokens rotated every 7 days
- **Implementation**: Firebase Auth + custom JWT validator

**NFR-SEC-003**: Privacy (LGPD Compliance)
- **Requirement**: Users can export data (JSON), delete account (30-day retention for fraud), opt-out of tracking
- **Implementation**: GDPR-compliant data export API, soft delete with purge job

**NFR-SEC-004**: Rate Limiting
- **Requirement**: API rate limits prevent abuse, control external API costs, mitigate DDoS
- **Implementation**: @nestjs/throttler with Redis backend
- **Limits**:
  - Auth endpoints: 5 requests/minute per IP (brute force protection)
  - Catch upload: 10 uploads/hour per user (anti-spam)
  - Feed: 100 requests/minute per user (prevent scraping)
  - Map: 50 requests/minute per user (control Mapbox costs)
  - Search: 30 requests/minute per user

---

### NFR-OPERATIONS

**NFR-OPS-001**: Feature Flags
- **Requirement**: Toggle features without deployment, gradual rollout, instant kill switch
- **Implementation**: Unleash (self-hosted, open-source, FREE)
- **Use Cases**:
  - Toggle competitive mode globally (if causes issues)
  - A/B test feed algorithms (chronological vs algorithmic)
  - Gradual rollout of competitions (10% → 50% → 100% users)
  - Kill switch for marketplace if bugs detected

**NFR-OPS-002**: Application Performance Monitoring (APM)
- **Requirement**: Detect performance bottlenecks before users complain, optimize slow queries proactively
- **Implementation**: Grafana + Prometheus (self-hosted, open-source, FREE)
- **Metrics Tracked**:
  - API endpoint latency (p50, p95, p99)
  - Database query performance (slow queries >1s)
  - Error rates by endpoint
  - External API latency (Mapbox, PagBank, Cloudinary)
  - Memory/CPU usage per service

**NFR-OPS-003**: Developer Tooling (MCP Integration)
- **Requirement**: Accelerate troubleshooting, enable natural language queries for AI agents
- **Implementation**: Model Context Protocol servers for infrastructure management (Sprint 0 - OBRIGATÓRIO)
- **MCP Servers**:
  - Docker: Manage containers via natural language ("show backend logs", "restart service")
  - PostgreSQL: Query database via natural language ("count users registered today", "show fraud cases")
  - SonarQube: Monitor code quality ("what's current coverage?", "list critical issues")
  - AWS (future): Infrastructure management via natural language
- **Benefits**: 60% faster troubleshooting, easier onboarding, natural language DevOps
- **Setup Time**: 28 hours total in Sprint 0 (Docker 4h + PostgreSQL 16h + SonarQube 8h)
- **ROI**: Investment 28h, savings 192h over 6-month project (8h/week × 24 weeks)
- **Rationale**: Since all work will be done by LLMs, MCP is essential from day 1

---

### NFR-AVAILABILITY

**NFR-AVAIL-001**: Uptime
- **Requirement**: 99.9% uptime (8.76 hours downtime/year max)
- **Measurement**: AWS CloudWatch, PagerDuty alerts

**NFR-AVAIL-002**: Disaster Recovery
- **Requirement**: RTO <4 hours, RPO <1 hour (max 1 hour data loss)
- **Strategy**: Automated daily backups (RDS), multi-AZ deployment, CloudFormation IaC

---

### NFR-USABILITY

**NFR-UX-001**: Accessibility
- **Requirement**: WCAG 2.1 AA compliance (color contrast, screen reader support, font scaling)
- **Implementation**: Flutter Semantics, high-contrast mode

**NFR-UX-002**: Localization
- **Requirement**: 100% Portuguese (pt-BR) strings, date/number formatting (R$ currency)
- **Implementation**: Flutter Intl package, separate en_US for Phase 2 expansion

---

### NFR-MONITORING

**NFR-MON-001**: Error Tracking
- **Requirement**: 100% crashes logged, alerts for >1% crash rate
- **Tools**: Sentry (backend), Firebase Crashlytics (mobile)

**NFR-MON-002**: Analytics
- **Requirement**: Track user flows (signup→first catch→first like), retention cohorts, revenue metrics
- **Tools**: Firebase Analytics, Mixpanel, custom dashboard (Metabase)

---

## 6. Success Metrics (KPIs)

### Product Metrics

| Metric | Target (Year 1) | Measurement |
|--------|----------------|-------------|
| **DAU (Daily Active Users)** | 12.5K (25% of 50K MAU) | Firebase Analytics |
| **Catch Upload Rate** | 60% users post ≥1 catch/month | PostgreSQL query |
| **Session Duration** | 15min average | Firebase Analytics |
| **Retention D1/D7/D30** | 60% / 40% / 25% | Cohort analysis (Mixpanel) |
| **NPS (Net Promoter Score)** | >50 | In-app survey (quarterly) |
| **Fraud Detection Accuracy** | >95% validated catches accurate | Manual audit (100 samples/month) |

### Business Metrics

| Metric | Target (Year 1) | Measurement |
|--------|----------------|-------------|
| **Total Users** | 50K | PostgreSQL user count |
| **Total Revenue** | R$693K | PagBank transaction reports |
| **ARPU** | R$13.86/year | Revenue ÷ MAU |
| **Booking Conversion** | 5% users book pesqueiro | Bookings ÷ MAU |
| **CAC (Customer Acquisition Cost)** | <R$6/user | Marketing spend ÷ new users |
| **LTV (Lifetime Value)** | >R$41 (3-year) | ARPU × 3 years × retention |
| **LTV/CAC Ratio** | >7x | LTV ÷ CAC |

---

## 7. Out of Scope (Not in MVP)

The following features are explicitly **NOT** included in the 6-month MVP:

- ❌ Group chats / Forums
- ❌ Live streaming (fishing streams)
- ❌ E-commerce for physical goods (tackle shop ships, we don't warehouse)
- ❌ Tournament organization tools (bracket management, scoring)
- ❌ Weather widgets (integrated in Phase 2)
- ❌ Tackle box inventory management
- ❌ Trip planning / itinerary builder
- ❌ Fishing license verification (legal complexity)
- ❌ Boat rentals / guides marketplace (focus on pesqueiros first)
- ❌ iOS Watch / Android Wear apps
- ❌ Desktop web app (mobile-first only in MVP)

---

## 8. Technical Constraints

### Platform Requirements

- **Mobile**: iOS 14+, Android 10+ (API 29+)
- **Backend**: Node.js 20 LTS, NestJS 10+, TypeScript 5+
- **Database**: PostgreSQL 15+ with PostGIS 3.3+
- **Cloud**: AWS only (no multi-cloud in MVP for cost reasons)
- **Payment**: PagBank only (no international payments in MVP)

### Compliance Requirements

- **LGPD** (Brazilian GDPR): Data processing consent, right to deletion, DPO designated
- **Law 5.768/1971**: Competitions must be skill-based (not lottery), no entry fee, prizes must be vouchers (not cash)
- **App Store Guidelines**: No gambling, adult content, fake reviews

---

## 9. Release Plan

### Phase 1: Private Beta (Month 1-2)
- **Goal**: Validate core features, fix critical bugs
- **Users**: 500 invited testers (São Paulo region)
- **Features**: Auth, catch logging, feed, basic map
- **Success Criteria**: <5% crash rate, >70% D7 retention, NPS >40

### Phase 2: Public Launch (Month 3-4)
- **Goal**: Scale to 10K users, validate product-market fit
- **Regions**: SP, RJ, MG, PR (4 states)
- **Features**: + Pesqueiro profiles, basic booking, marketplace beta
- **Marketing**: Instagram ads (R$40K), influencer partnerships (5 micro-influencers)
- **Success Criteria**: 10K users, >60% D7 retention, NPS >50

### Phase 3: National Rollout (Month 5-6)
- **Goal**: Hit 50K users by end of Year 1
- **Regions**: All Brazil
- **Features**: + Competitions, advanced stats, ML predictions (basic)
- **Marketing**: PR campaign, fishing expo booths, tackle shop partnerships
- **Success Criteria**: 50K users, R$693K revenue, profitable month (revenue > costs)

---

## 10. Dependencies and Risks

### Critical Dependencies

| Dependency | Risk Level | Mitigation |
|------------|-----------|------------|
| **Firebase Auth** | Medium | Fallback: Auth0 or custom JWT (2-week migration) |
| **PagBank API** | High | No fallback in MVP, sign backup contract with Mercado Pago for Phase 2 |
| **Mapbox Maps** | Low | Fallback: Google Maps (more expensive but viable) |
| **AWS RDS** | Low | Multi-AZ deployment, automated backups |
| **Cloudinary AI** | Medium | Fallback: AWS Rekognition (requires custom model training) |

### Top Risks

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| **Fraud ruins trust** | High | Medium | 7-layer validation, automated AI fraud detection, permanent bans |
| **Fishbrain enters Brazil** | High | Low | First-mover advantage, local partnerships, 6-month head start |
| **Low pesqueiro adoption** | High | Medium | Free listings, 88% revenue share, automated onboarding flows (email sequences, video tutorials) |
| **Seasonal usage drops** | Medium | High | Push notifications, year-round content (tutorials, species guides) |
| **LGPD non-compliance fine** | High | Low | Automated compliance checks, consent flows validated, data export automated |
| **Payment fraud (chargebacks)** | Medium | Medium | PagBank fraud detection, 7-day hold on payouts, AI review >R$500 |

---

## Quality Gates Validation

**Validation Method**: Automated Quality Gates (zero human approval required)  
**Last Validated**: February 13, 2026  
**Quality Checks**: SonarQube ≥80% coverage + E2E tests pass + Visual regression approved + Lighthouse CI ≥90 performance + Mutation testing ≥70% + Load tests pass

---

**Next Steps**:
1. ✅ PRD Approved → Proceed to Database Design (03-database-design.md)
2. ⏳ Create MAIN.md (master reference document)
3. ⏳ Sprint 0 Planning (infrastructure setup)
