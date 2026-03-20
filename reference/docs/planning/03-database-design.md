# Database Design - Pescaria App

**Database**: PostgreSQL 15.4+ with PostGIS 3.3+  
**Schema Version**: 2.0  
**Last Updated**: February 13, 2026

---

## 1. Design Principles

### 1.1 Naming Conventions

**CRITICAL**: All database objects (tables, columns, indexes, constraints) use **ENGLISH NAMES ONLY**.

- **Tables**: `snake_case`, plural nouns (`users`, `fishing_trips`, `catches`)
- **Columns**: `snake_case` (`user_id`, `created_at`, `location_geo`)
- **Indexes**: `idx_<table>_<column>` (`idx_users_email`, `idx_catches_fishing_trip_id`)
- **Foreign Keys**: `fk_<table>_<referenced_table>` (`fk_catches_users`)
- **Constraints**: `chk_<table>_<condition>` (`chk_users_email_format`)

**Rationale**: International standards, easier for LLM code generation, avoids Portuguese special characters in code.

### 1.2 Data Types

- **IDs**: `UUID` (not `SERIAL`) for security, distributed systems, no sequential leaks
- **Geospatial**: `GEOGRAPHY(Point, 4326)` for lat/lng (PostGIS)
- **Timestamps**: `TIMESTAMP WITH TIME ZONE` (stored as UTC, displayed in user's timezone)
- **JSON**: `JSONB` (not `JSON`) for indexable, queryable flexible data
- **Text**: `VARCHAR(n)` for constrained fields, `TEXT` for unlimited (descriptions, comments)
- **Enums**: PostgreSQL `ENUM` types for fixed value sets (user_type, validation_status)

### 1.3 Indexing Strategy

- **Primary Keys**: Automatic B-tree index on `id` (UUID)
- **Foreign Keys**: B-tree index on all FK columns (`user_id`, `fishing_trip_id`, etc.)
- **Geospatial**: GiST index on `GEOGRAPHY` columns (`location_geo`)
- **JSONB**: GIN index for JSONB columns with frequent queries
- **Arrays**: GIN index for array columns (`alternative_names`, `tags`)
- **Full-Text Search**: GIN index on `tsvector` columns (species search, pesqueiro names)

### 1.4 Partitioning

**High-Volume Tables** partitioned by time for performance:
- **catches**: Partition by year (`catches_2026`, `catches_2027`, etc.)
- **notifications**: Partition by month (auto-purge old data)
- **fraud_validations**: Partition by quarter

---

## 2. Core Schema

### 2.1 Users

```sql
CREATE TYPE user_type AS ENUM ('angler', 'fishing_spot', 'tackle_shop', 'influencer', 'guide');

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_type user_type NOT NULL DEFAULT 'angler',
    
    -- Authentication
    email VARCHAR(255) UNIQUE NOT NULL,
    email_verified BOOLEAN DEFAULT FALSE,
    password_hash VARCHAR(255), -- NULL if OAuth only
    
    -- Profile
    username VARCHAR(50) UNIQUE NOT NULL,
    display_name VARCHAR(100) NOT NULL,
    bio TEXT,
    profile_photo_url TEXT,
    cover_photo_url TEXT,
    
    -- Location
    city VARCHAR(100),
    state VARCHAR(2), -- BR state code (SP, RJ, MG, etc.)
    location_geo GEOGRAPHY(Point, 4326), -- Lat/lng for map
    
    -- Gamification
    competitive_mode_enabled BOOLEAN DEFAULT FALSE, -- Opt-in
    reputation_score INTEGER DEFAULT 0, -- 0-1000 scale
    total_catches INTEGER DEFAULT 0,
    total_weight_grams BIGINT DEFAULT 0, -- Sum of all catches
    
    -- Business Accounts
    business_name VARCHAR(200), -- For fishing_spot, tackle_shop, guide
    business_phone VARCHAR(20),
    business_cnpj VARCHAR(18), -- Brazilian company ID (or CPF for individual guides)
    
    -- Professional Guides (user_type = 'guide')
    guide_specialties TEXT[], -- ['tucunare', 'peacock_bass', 'fly_fishing', 'boat_fishing', 'river_fishing']
    guide_hourly_rate INTEGER, -- BRL per hour
    guide_certifications TEXT[], -- ['licensed_captain', 'first_aid', 'fishing_instructor']
    guide_languages VARCHAR(50)[], -- ['pt-BR', 'en', 'es']
    guide_available_for_booking BOOLEAN DEFAULT FALSE
    
    -- Social
    follower_count INTEGER DEFAULT 0,
    following_count INTEGER DEFAULT 0,
    
    -- Moderation
    is_verified BOOLEAN DEFAULT FALSE, -- Blue checkmark for influencers
    is_banned BOOLEAN DEFAULT FALSE,
    ban_reason TEXT,
    banned_at TIMESTAMP WITH TIME ZONE,
    
    -- Privacy
    is_private BOOLEAN DEFAULT FALSE, -- Requires follow approval
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_active_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    -- LGPD Compliance
    data_export_requested_at TIMESTAMP WITH TIME ZONE,
    deletion_requested_at TIMESTAMP WITH TIME ZONE
);

-- Indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_user_type ON users(user_type);
CREATE INDEX idx_users_location_geo ON users USING GIST(location_geo);
CREATE INDEX idx_users_competitive_mode ON users(competitive_mode_enabled) WHERE competitive_mode_enabled = TRUE;

-- Constraints
ALTER TABLE users ADD CONSTRAINT chk_users_email_format CHECK (email ~* '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$');
ALTER TABLE users ADD CONSTRAINT chk_users_username_format CHECK (username ~* '^[a-z0-9_]{3,50}$');
ALTER TABLE users ADD CONSTRAINT chk_users_reputation_score CHECK (reputation_score BETWEEN 0 AND 1000);
```

---

### 2.2 Fish Species

```sql
CREATE TABLE fish_species (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    
    -- Names
    common_name VARCHAR(100) NOT NULL, -- Tucunaré, Dourado, Pacu
    scientific_name VARCHAR(150), -- Cichla spp., Salminus brasiliensis
    alternative_names TEXT[], -- [Tucunaré-amarelo, Tucunaré-azul]
    
    -- Classification
    family VARCHAR(100), -- Cichlidae
    habitat VARCHAR(50), -- freshwater, saltwater, brackish
    
    -- Physical Characteristics
    average_weight_grams INTEGER, -- Typical adult weight
    max_weight_grams INTEGER, -- Record weight
    average_length_cm INTEGER,
    max_length_cm INTEGER,
    
    -- Behavior
    best_bait JSONB, -- {"natural": ["lambari", "minhoca"], "artificial": ["jigs", "spinnerbaits"]}
    best_season TEXT[], -- [summer, winter] or [year-round]
    feeding_times TEXT[], -- [dawn, dusk]
    
    -- Media
    photo_url TEXT,
    icon_url TEXT, -- Small icon for map pins
    
    -- Conservation
    is_endangered BOOLEAN DEFAULT FALSE,
    conservation_status VARCHAR(50), -- Least Concern, Vulnerable, Endangered
    catch_and_release_recommended BOOLEAN DEFAULT FALSE,
    
    -- Metadata
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_fish_species_common_name ON fish_species(common_name);
CREATE INDEX idx_fish_species_scientific_name ON fish_species(scientific_name);
CREATE INDEX idx_fish_species_alternative_names ON fish_species USING GIN(alternative_names);
CREATE INDEX idx_fish_species_habitat ON fish_species(habitat);

-- Full-text search
ALTER TABLE fish_species ADD COLUMN search_vector tsvector;
CREATE INDEX idx_fish_species_search ON fish_species USING GIN(search_vector);

-- Trigger to auto-update search_vector
CREATE TRIGGER tg_fish_species_search_vector 
BEFORE INSERT OR UPDATE ON fish_species
FOR EACH ROW EXECUTE FUNCTION 
tsvector_update_trigger(search_vector, 'pg_catalog.portuguese', common_name, scientific_name, alternative_names);
```

---

### 2.3 Fishing Trips

**Design Note**: A `fishing_trip` is a **container** for multiple catches on the same day/location. Users can post individual catches OR group them in a trip.

```sql
CREATE TABLE fishing_trips (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    -- Trip Details
    trip_date DATE NOT NULL, -- Date of fishing trip
    start_time TIME,
    end_time TIME,
    duration_hours DECIMAL(5,2), -- Auto-calculated from start/end times
    
    -- Location
    location_name VARCHAR(200), -- User-provided name (e.g., "Rio Tietê - Barra Bonita")
    location_geo GEOGRAPHY(Point, 4326) NOT NULL,
    fishing_spot_id UUID REFERENCES fishing_spots(id) ON DELETE SET NULL, -- If at pesqueiro
    
    -- Conditions
    weather_data JSONB, -- {"temp": 28, "sky": "sunny", "wind": "5km/h"}
    water_data JSONB, -- {"temp": 24, "clarity": "clear", "level": "normal"}
    
    -- Equipment
    equipment JSONB, -- {"rod": "Shimano 6'", "reel": "Daiwa BG 3000", "line": "20lb mono"}
    
    -- Summary
    total_catches INTEGER DEFAULT 0, -- Count of linked catches
    total_weight_grams INTEGER DEFAULT 0,
    
    -- Privacy
    visibility VARCHAR(20) DEFAULT 'public', -- public, friends_only, private
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_fishing_trips_user_id ON fishing_trips(user_id);
CREATE INDEX idx_fishing_trips_trip_date ON fishing_trips(trip_date DESC);
CREATE INDEX idx_fishing_trips_location_geo ON fishing_trips USING GIST(location_geo);
CREATE INDEX idx_fishing_trips_fishing_spot_id ON fishing_trips(fishing_spot_id);
```

---

### 2.4 Catches

**The core table**: Each row is one fish caught.

```sql
CREATE TYPE validation_level AS ENUM ('casual', 'verified', 'competition');
CREATE TYPE validation_status AS ENUM ('pending', 'validated', 'rejected', 'under_review');

CREATE TABLE catches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    fishing_trip_id UUID REFERENCES fishing_trips(id) ON DELETE SET NULL, -- NULL if standalone catch
    
    -- Fish Details
    fish_species_id UUID REFERENCES fish_species(id) ON DELETE SET NULL,
    weight_grams INTEGER, -- User-reported
    length_cm DECIMAL(5,1), -- User-reported
    
    -- Media
    photos JSONB NOT NULL, -- [{"url": "s3://...", "order": 1, "exif": {...}}, ...]
    video_url TEXT, -- Required for competition catches
    
    -- Location
    location_name VARCHAR(200),
    location_geo GEOGRAPHY(Point, 4326) NOT NULL,
    fishing_spot_id UUID REFERENCES fishing_spots(id) ON DELETE SET NULL,
    
    -- Content
    caption TEXT, -- Max 500 chars enforced in app
    tags TEXT[], -- [tucunaré, pantanal, catch_and_release]
    
    -- Validation (Anti-Fraud)
    validation_level validation_level DEFAULT 'casual',
    validation_status validation_status DEFAULT 'pending',
    fraud_score DECIMAL(5,2) DEFAULT 0, -- 0-100 (higher = more suspicious)
    eligible_for_competition BOOLEAN DEFAULT FALSE, -- TRUE only if validation_status = 'validated' AND validation_level = 'competition'
    
    -- Privacy
    visibility VARCHAR(20) DEFAULT 'public',
    
    -- Engagement
    like_count INTEGER DEFAULT 0,
    comment_count INTEGER DEFAULT 0,
    share_count INTEGER DEFAULT 0,
    
    -- Timestamps
    caught_at TIMESTAMP WITH TIME ZONE, -- When fish was caught (user-reported or EXIF)
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_catches_user_id ON catches(user_id);
CREATE INDEX idx_catches_fishing_trip_id ON catches(fishing_trip_id);
CREATE INDEX idx_catches_fish_species_id ON catches(fish_species_id);
CREATE INDEX idx_catches_location_geo ON catches USING GIST(location_geo);
CREATE INDEX idx_catches_fishing_spot_id ON catches(fishing_spot_id);
CREATE INDEX idx_catches_validation_status ON catches(validation_status);
CREATE INDEX idx_catches_eligible_for_competition ON catches(eligible_for_competition) WHERE eligible_for_competition = TRUE;
CREATE INDEX idx_catches_created_at ON catches(created_at DESC);
CREATE INDEX idx_catches_tags ON catches USING GIN(tags);

-- Partitioning by year (for scalability)
CREATE TABLE catches_2026 PARTITION OF catches FOR VALUES FROM ('2026-01-01') TO ('2027-01-01');
CREATE TABLE catches_2027 PARTITION OF catches FOR VALUES FROM ('2027-01-01') TO ('2028-01-01');
-- Add new partitions annually via migration
```

---

### 2.5 Fraud Validations

**7-layer anti-fraud system** results stored here.

```sql
CREATE TABLE fraud_validations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    catch_id UUID NOT NULL REFERENCES catches(id) ON DELETE CASCADE,
    
    -- Layer 1: EXIF Validation
    exif_location_match BOOLEAN, -- GPS in EXIF matches reported location (±5km)
    exif_timestamp_match BOOLEAN, -- EXIF timestamp within 7 days of catch_date
    exif_data JSONB, -- Raw EXIF metadata
    
    -- Layer 2: AI Image Analysis
    ai_fish_detected BOOLEAN, -- Cloudinary/Rekognition detected fish
    ai_species_match BOOLEAN, -- Detected species matches reported species
    ai_size_estimate_grams INTEGER, -- AI estimated weight
    ai_environment_score DECIMAL(5,2), -- 0-100 (water vs fake background)
    ai_confidence DECIMAL(5,2), -- 0-100
    ai_response JSONB, -- Full API response
    
    -- Layer 3: Consistency Checks
    weight_length_ratio_valid BOOLEAN, -- Weight × length vs species average
    consistency_score DECIMAL(5,2), -- 0-100
    
    -- Layer 4: Behavioral Analysis
    user_pattern_score DECIMAL(5,2), -- 0-100 (flags users with many "records")
    user_catch_history JSONB, -- Summary of user's past catches
    
    -- Layer 5: Community Reports
    community_reports_count INTEGER DEFAULT 0,
    community_report_details JSONB, -- [{"user_id": "...", "reason": "...", "timestamp": "..."}]
    
    -- Layer 6: Video Proof (for competitions)
    video_reviewed BOOLEAN,
    video_shows_measurement BOOLEAN,
    video_shows_release BOOLEAN,
    video_reviewer_notes TEXT,
    
    -- Layer 7: Automated AI Review
    ai_review_required BOOLEAN DEFAULT FALSE,
    ai_review_completed BOOLEAN DEFAULT FALSE,
    ai_review_confidence_score NUMERIC(3, 2), -- 0.00 to 1.00
    ai_review_notes TEXT,
    ai_review_decision VARCHAR(20), -- approved, rejected, escalate_to_admin
    admin_escalation_required BOOLEAN DEFAULT FALSE,
    admin_escalation_reason TEXT,
    
    -- Final Score
    overall_fraud_score DECIMAL(5,2), -- Weighted average 0-100
    
    -- Timestamps
    validated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    ai_reviewed_at TIMESTAMP WITH TIME ZONE,
    admin_escalated_at TIMESTAMP WITH TIME ZONE
);

-- Indexes
CREATE INDEX idx_fraud_validations_catch_id ON fraud_validations(catch_id);
CREATE INDEX idx_fraud_validations_ai_review_required ON fraud_validations(ai_review_required) WHERE ai_review_required = TRUE;
CREATE INDEX idx_fraud_validations_overall_fraud_score ON fraud_validations(overall_fraud_score DESC);
```

---

### 2.6 Fishing Spots (Pesqueiros, Rios, Lagos, Mar, Mangues)

```sql
CREATE TYPE spot_type AS ENUM (
    'commercial',      -- Pesqueiro comercial (pay-to-fish)
    'public',          -- Pesqueiro público gratuito
    'private',         -- Pesqueiro particular (acesso restrito)
    'river',           -- Rio (pesca de água doce)
    'lake',            -- Lake/reservoir (freshwater)
    'sea',             -- Sea/ocean (oceanic/offshore fishing)
    'brackish_water',  -- Brackish water (estuaries, freshwater-saltwater transition)
    'mangrove'         -- Mangrove (coastal ecosystem)
);

CREATE TABLE fishing_spots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    owner_id UUID REFERENCES users(id) ON DELETE SET NULL, -- NULL if unclaimed
    
    -- Basic Info
    name VARCHAR(200) NOT NULL,
    description TEXT,
    spot_type spot_type NOT NULL DEFAULT 'public',
    
    -- Water Type Details (JSONB for flexibility)
    water_type_details JSONB, -- {"salinity": "fresh|brackish|salt", "depth_avg_meters": 15, "tide_info": "high_tide_best", "current_strength": "moderate", "bottom_type": "rocky|sandy|muddy"}
    
    -- Location
    address TEXT,
    city VARCHAR(100),
    state VARCHAR(2),
    location_geo GEOGRAPHY(Point, 4326) NOT NULL,
    
    -- Contact
    phone VARCHAR(20),
    email VARCHAR(255),
    website TEXT,
    
    -- Amenities
    amenities JSONB, -- {"restaurant": true, "bathrooms": true, "parking": true, "cabins": false, "boat_rental": true, "hotel": false, "inn": false, "camping": false, "wifi": false, "fish_cleaning": true, "bait_shop": true}
    
    -- Fish Available
    available_species UUID[], -- Array of fish_species.id
    
    -- Pricing
    accepts_bookings BOOLEAN DEFAULT FALSE,
    pricing_info JSONB, -- {"day_pass": 150, "half_day": 100, "currency": "BRL"}
    
    -- Operating Hours
    operating_hours JSONB, -- {"monday": {"open": "06:00", "close": "18:00"}, ...}
    
    -- Media
    photos JSONB, -- [{"url": "...", "caption": "...", "order": 1}, ...]
    cover_photo_url TEXT,
    
    -- Stats
    average_rating DECIMAL(3,2), -- 0-5 (updated via trigger)
    review_count INTEGER DEFAULT 0,
    total_catches INTEGER DEFAULT 0, -- Count of catches at this spot
    
    -- Premium Features
    is_premium BOOLEAN DEFAULT FALSE, -- R$199/month tier
    premium_expires_at TIMESTAMP WITH TIME ZONE,
    
    -- Moderation
    is_verified BOOLEAN DEFAULT FALSE, -- AI-verified listing (fraud checks passed)
    is_active BOOLEAN DEFAULT TRUE, -- Owner can deactivate
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_fishing_spots_owner_id ON fishing_spots(owner_id);
CREATE INDEX idx_fishing_spots_location_geo ON fishing_spots USING GIST(location_geo);
CREATE INDEX idx_fishing_spots_spot_type ON fishing_spots(spot_type);
CREATE INDEX idx_fishing_spots_accepts_bookings ON fishing_spots(accepts_bookings) WHERE accepts_bookings = TRUE;
CREATE INDEX idx_fishing_spots_is_premium ON fishing_spots(is_premium) WHERE is_premium = TRUE;
CREATE INDEX idx_fishing_spots_available_species ON fishing_spots USING GIN(available_species);

-- Full-text search
ALTER TABLE fishing_spots ADD COLUMN search_vector tsvector;
CREATE INDEX idx_fishing_spots_search ON fishing_spots USING GIN(search_vector);

CREATE TRIGGER tg_fishing_spots_search_vector 
BEFORE INSERT OR UPDATE ON fishing_spots
FOR EACH ROW EXECUTE FUNCTION 
tsvector_update_trigger(search_vector, 'pg_catalog.portuguese', name, description, city);
```

---

### 2.7 Bookings

```sql
CREATE TYPE booking_status AS ENUM ('pending', 'confirmed', 'cancelled', 'completed');

CREATE TABLE bookings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    fishing_spot_id UUID NOT NULL REFERENCES fishing_spots(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    -- Booking Details
    booking_date DATE NOT NULL,
    number_of_anglers INTEGER NOT NULL CHECK (number_of_anglers > 0),
    total_price_brl DECIMAL(10,2) NOT NULL,
    commission_brl DECIMAL(10,2) NOT NULL, -- 12% to platform
    
    -- Payment
    payment_method VARCHAR(50), -- pix, credit_card
    payment_status VARCHAR(50), -- pending, paid, refunded
    pagbank_transaction_id VARCHAR(100),
    pagbank_split_transaction_id VARCHAR(100), -- Split payment (88% to spot, 12% to platform)
    
    -- Status
    booking_status booking_status DEFAULT 'pending',
    
    -- Cancellation
    cancelled_at TIMESTAMP WITH TIME ZONE,
    cancellation_reason TEXT,
    refund_amount_brl DECIMAL(10,2),
    
    -- Check-in
    checked_in_at TIMESTAMP WITH TIME ZONE,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_bookings_fishing_spot_id ON bookings(fishing_spot_id);
CREATE INDEX idx_bookings_user_id ON bookings(user_id);
CREATE INDEX idx_bookings_booking_date ON bookings(booking_date);
CREATE INDEX idx_bookings_booking_status ON bookings(booking_status);
CREATE INDEX idx_bookings_payment_status ON bookings(payment_status);
```

---

### 2.8 Competitions

```sql
CREATE TYPE competition_status AS ENUM ('draft', 'active', 'ended', 'cancelled');

CREATE TABLE competitions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    sponsor_fishing_spot_id UUID NOT NULL REFERENCES fishing_spots(id) ON DELETE CASCADE,
    
    -- Competition Details
    name VARCHAR(200) NOT NULL,
    description TEXT,
    rules TEXT NOT NULL, -- Full rules (must fish at sponsor's spot, video required, etc.)
    
    -- Dates
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    
    -- Entry
    entry_fee_brl DECIMAL(10,2) DEFAULT 0, -- MUST be 0 per Law 5.768/1971
    age_requirement INTEGER DEFAULT 18, -- Legal requirement
    
    -- Categories
    categories JSONB, -- [{"name": "Biggest Tucunaré", "prize": "R$500 voucher"}, ...]
    
    -- Prizes (MUST be vouchers, not cash per Law 5.768/1971)
    prizes JSONB, -- [{"rank": 1, "type": "voucher", "value_brl": 500, "sponsor": "Pesqueiro Lagoa Azul"}, ...]
    
    -- Participation
    required_fishing_spot_id UUID REFERENCES fishing_spots(id), -- Usually same as sponsor
    participant_count INTEGER DEFAULT 0,
    
    -- Status
    competition_status competition_status DEFAULT 'draft',
    
    -- Payment
    setup_fee_paid BOOLEAN DEFAULT FALSE, -- R$199 to create competition
    setup_fee_transaction_id VARCHAR(100),
    
    -- Moderation
    is_approved BOOLEAN DEFAULT FALSE, -- Automated approval (quality checks passed)
    approval_notes TEXT,
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_competitions_sponsor_fishing_spot_id ON competitions(sponsor_fishing_spot_id);
CREATE INDEX idx_competitions_start_date ON competitions(start_date);
CREATE INDEX idx_competitions_competition_status ON competitions(competition_status);
CREATE INDEX idx_competitions_is_approved ON competitions(is_approved) WHERE is_approved = TRUE;
```

---

### 2.9 Competition Entries

```sql
CREATE TABLE competition_entries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    competition_id UUID NOT NULL REFERENCES competitions(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    catch_id UUID NOT NULL REFERENCES catches(id) ON DELETE CASCADE,
    
    -- Ranking
    category VARCHAR(100), -- Which category (biggest fish, most catches, etc.)
    rank INTEGER, -- Final rank (1st, 2nd, 3rd, etc.)
    score DECIMAL(10,2), -- Depends on category (weight, count, etc.)
    
    -- Prize
    won_prize BOOLEAN DEFAULT FALSE,
    prize_details JSONB, -- {"type": "voucher", "code": "VOUCHER123", "value_brl": 500}
    prize_claimed BOOLEAN DEFAULT FALSE,
    prize_claimed_at TIMESTAMP WITH TIME ZONE,
    
    -- Timestamps
    submitted_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_competition_entries_competition_id ON competition_entries(competition_id);
CREATE INDEX idx_competition_entries_user_id ON competition_entries(user_id);
CREATE INDEX idx_competition_entries_catch_id ON competition_entries(catch_id);
CREATE UNIQUE INDEX idx_competition_entries_unique ON competition_entries(competition_id, user_id, catch_id);
```

---

### 2.10 Marketplace Items (Product Catalog)

**Note**: MVP = Product catalog only. No integrated purchase/payment/shipping. Users contact shops directly via WhatsApp/phone.

```sql
CREATE TYPE item_status AS ENUM ('active', 'out_of_stock', 'inactive');

CREATE TABLE marketplace_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    seller_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE, -- Must be tackle_shop user_type
    
    -- Product Details
    name VARCHAR(200) NOT NULL,
    description TEXT,
    category VARCHAR(50) NOT NULL, -- rods, reels, lures, line, accessories, etc.
    brand VARCHAR(100),
    model VARCHAR(100),
    
    -- Pricing (informative only, no payment processing in MVP)
    price_brl DECIMAL(10,2) NOT NULL,
    original_price_brl DECIMAL(10,2), -- For showing discounts
    
    -- Inventory (availability indicator)
    stock_available BOOLEAN DEFAULT TRUE, -- Simple in stock / out of stock
    
    -- Location (for "pickup available at shop" info)
    pickup_location GEOGRAPHY(Point, 4326),
    
    -- Media
    photos JSONB NOT NULL, -- [{"url": "...", "order": 1}, ...]
    
    -- Stats
    view_count INTEGER DEFAULT 0,
    contact_count INTEGER DEFAULT 0, -- Track how many times "Contact Shop" button clicked
    
    -- Status
    item_status item_status DEFAULT 'active',
    
    -- Timestamps
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_marketplace_items_seller_id ON marketplace_items(seller_id);
CREATE INDEX idx_marketplace_items_category ON marketplace_items(category);
CREATE INDEX idx_marketplace_items_item_status ON marketplace_items(item_status);
CREATE INDEX idx_marketplace_items_price_brl ON marketplace_items(price_brl);
CREATE INDEX idx_marketplace_items_pickup_location ON marketplace_items USING GIST(pickup_location);

-- Full-text search
ALTER TABLE marketplace_items ADD COLUMN search_vector tsvector;
CREATE INDEX idx_marketplace_items_search ON marketplace_items USING GIN(search_vector);

CREATE TRIGGER tg_marketplace_items_search_vector 
BEFORE INSERT OR UPDATE ON marketplace_items
FOR EACH ROW EXECUTE FUNCTION 
tsvector_update_trigger(search_vector, 'pg_catalog.portuguese', name, description, brand, model);
```

**Removed Fields (Phase 2 - Integrated Purchase System)**:
- `commission_rate` (no commission in MVP, shops list for free/premium tiers)
- `stock_quantity` (simplified to boolean `stock_available`)
- `shipping_included`, `shipping_cost_brl` (no shipping in MVP, contact-based sales)
- `save_count` / wishlist (deferred to Phase 2)
- `sold_at` (no order tracking in MVP)

---

## 3. Supporting Tables

### 3.1 Follows

```sql
CREATE TABLE follows (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    follower_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    followed_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(follower_id, followed_id),
    CHECK (follower_id != followed_id)
);

CREATE INDEX idx_follows_follower_id ON follows(follower_id);
CREATE INDEX idx_follows_followed_id ON follows(followed_id);
```

---

### 3.2 Likes

```sql
CREATE TABLE likes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    catch_id UUID NOT NULL REFERENCES catches(id) ON DELETE CASCADE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(user_id, catch_id)
);

CREATE INDEX idx_likes_user_id ON likes(user_id);
CREATE INDEX idx_likes_catch_id ON likes(catch_id);
```

---

### 3.3 Comments

```sql
CREATE TABLE comments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    catch_id UUID NOT NULL REFERENCES catches(id) ON DELETE CASCADE,
    parent_comment_id UUID REFERENCES comments(id) ON DELETE CASCADE, -- NULL if top-level
    
    content TEXT NOT NULL CHECK (LENGTH(content) <= 300),
    
    like_count INTEGER DEFAULT 0,
    
    -- Moderation
    is_deleted BOOLEAN DEFAULT FALSE,
    deleted_at TIMESTAMP WITH TIME ZONE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_comments_user_id ON comments(user_id);
CREATE INDEX idx_comments_catch_id ON comments(catch_id);
CREATE INDEX idx_comments_parent_comment_id ON comments(parent_comment_id);
```

---

### 3.4 Notifications

```sql
CREATE TYPE notification_type AS ENUM ('like', 'comment', 'follow', 'competition_winner', 'booking_confirmed', 'fraud_alert');

CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    notification_type notification_type NOT NULL,
    
    -- Related Objects
    actor_id UUID REFERENCES users(id) ON DELETE SET NULL, -- Who triggered notification
    catch_id UUID REFERENCES catches(id) ON DELETE SET NULL,
    comment_id UUID REFERENCES comments(id) ON DELETE SET NULL,
    competition_id UUID REFERENCES competitions(id) ON DELETE SET NULL,
    booking_id UUID REFERENCES bookings(id) ON DELETE SET NULL,
    
    -- Content
    title VARCHAR(200) NOT NULL,
    body TEXT,
    
    -- Status
    is_read BOOLEAN DEFAULT FALSE,
    read_at TIMESTAMP WITH TIME ZONE,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read) WHERE is_read = FALSE;
CREATE INDEX idx_notifications_created_at ON notifications(created_at DESC);

-- Partitioning by month (auto-purge after 90 days)
CREATE TABLE notifications_2026_01 PARTITION OF notifications FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
-- Add new partitions monthly via cron job
```

---

### 3.5 Reviews

```sql
CREATE TABLE reviews (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    fishing_spot_id UUID NOT NULL REFERENCES fishing_spots(id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    booking_id UUID REFERENCES bookings(id) ON DELETE SET NULL, -- Must have booked to review
    
    -- Ratings (1-5 stars each)
    overall_rating INTEGER NOT NULL CHECK (overall_rating BETWEEN 1 AND 5),
    cleanliness_rating INTEGER CHECK (cleanliness_rating BETWEEN 1 AND 5),
    admin_rating INTEGER CHECK (admin_rating BETWEEN 1 AND 5), -- Optional admin override rating
    facilities_rating INTEGER CHECK (facilities_rating BETWEEN 1 AND 5),
    fish_availability_rating INTEGER CHECK (fish_availability_rating BETWEEN 1 AND 5),
    
    -- Review Text
    review_text TEXT,
    
    -- Response
    owner_response TEXT,
    owner_responded_at TIMESTAMP WITH TIME ZONE,
    
    -- Photos
    photos JSONB, -- [{"url": "...", "caption": "..."}, ...]
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    UNIQUE(user_id, fishing_spot_id, booking_id)
);

CREATE INDEX idx_reviews_fishing_spot_id ON reviews(fishing_spot_id);
CREATE INDEX idx_reviews_user_id ON reviews(user_id);
CREATE INDEX idx_reviews_overall_rating ON reviews(overall_rating);
```

---

### 3.6 Refresh Tokens (Authentication)

```sql
CREATE TABLE refresh_tokens (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    
    token_hash VARCHAR(255) NOT NULL UNIQUE, -- SHA-256 hash of refresh token
    
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
    revoked BOOLEAN DEFAULT FALSE,
    revoked_at TIMESTAMP WITH TIME ZONE,
    
    -- Device Info
    user_agent TEXT,
    ip_address INET,
    
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_refresh_tokens_user_id ON refresh_tokens(user_id);
CREATE INDEX idx_refresh_tokens_token_hash ON refresh_tokens(token_hash);
CREATE INDEX idx_refresh_tokens_expires_at ON refresh_tokens(expires_at);
```

---

## 4. Materialized Views (Performance)

### 4.1 User Statistics (Cached)

```sql
CREATE MATERIALIZED VIEW user_stats AS
SELECT 
    u.id AS user_id,
    COUNT(DISTINCT c.id) AS total_catches,
    SUM(c.weight_grams) AS total_weight_grams,
    MAX(c.weight_grams) AS biggest_catch_weight,
    COUNT(DISTINCT c.fish_species_id) AS species_caught_count,
    COUNT(DISTINCT DATE_TRUNC('day', c.caught_at)) AS fishing_days_count,
    AVG(c.weight_grams) AS avg_catch_weight
FROM users u
LEFT JOIN catches c ON c.user_id = u.id AND c.validation_status = 'validated'
GROUP BY u.id;

CREATE UNIQUE INDEX idx_user_stats_user_id ON user_stats(user_id);

-- Refresh daily via cron
```

---

## 5. Database Maintenance

### 5.1 Cleanup Jobs (Cron)

```sql
-- Delete soft-deleted catches after 30 days (LGPD compliance)
DELETE FROM catches WHERE deleted_at < NOW() - INTERVAL '30 days';

-- Purge old notifications (>90 days)
DELETE FROM notifications WHERE created_at < NOW() - INTERVAL '90 days';

-- Expire old refresh tokens
DELETE FROM refresh_tokens WHERE expires_at < NOW() OR revoked = TRUE AND revoked_at < NOW() - INTERVAL '7 days';

-- Refresh materialized views
REFRESH MATERIALIZED VIEW CONCURRENTLY user_stats;
```

### 5.2 Backup Strategy

- **Daily backups**: Full PostgreSQL dump at 2am UTC
- **Retention**: 30 days rolling backups
- **Testing**: Monthly restore test to staging environment
- **Storage**: AWS S3 with versioning enabled

---

## 6. Migration Strategy

All schema changes managed via **TypeORM migrations** (NestJS):

```bash
npm run migration:generate -- src/database/migrations/CreateUsersTable
npm run migration:run
npm run migration:revert # If needed
```

**Naming Convention**: `{timestamp}-{description}` (e.g., `1704300000000-CreateUsersTable.ts`)

---

## Summary

**Total Tables**: 20  
**Total Indexes**: 100+ (B-tree, GiST, GIN)  
**Partitioned Tables**: 2 (catches, notifications)  
**Materialized Views**: 1 (user_stats, refreshed daily)  
**Foreign Keys**: 40+  
**JSONB Columns**: 18 (flexible data, indexed where needed)  
**PostGIS Geography**: 6 columns (user location, catch location, spot location, item pickup)

**Storage Estimate (Year 3, 500K users)**:
- Users: 500K rows × 5KB = 2.5GB
- Catches: 5M rows × 10KB = 50GB
- Fishing Spots: 10K rows × 20KB = 200MB
- Marketplace Items: 50K rows × 5KB = 250MB
- Total: ~60GB (fits comfortably in AWS RDS db.t3.large with 100GB storage)
