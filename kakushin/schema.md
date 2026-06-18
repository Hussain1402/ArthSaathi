# ArthSaathi — Database Schema

**Version**: 2.0  
**Database**: PostgreSQL 15 via Supabase  
**Offline Store**: Dexie.js (IndexedDB) — mirrors subset of Supabase tables

---

## 1. Design Principles

- Garden tables track **real-life portfolio** data. Arena tables track **simulation game** data. They are strictly separate.
- `arena_results` is append-only — no updates after write. Arena outcomes do NOT affect garden data.
- `garden_portfolio` is the user's self-reported real investment log — updated only by the user.
- `garden_state` computes Tamagotchi health from `garden_portfolio` entries — never from arena results.
- No PII beyond phone number: no bank details, Aadhaar.
- Real portfolio values are user-entered — never sent to Claude. Only summary stats (score, diversification ratio, idle %) used as coaching context.
- `coach_history` is ephemeral context — no sensitive data stored.

---

## 2. Supabase Tables

### 2.1 `users`

```sql
CREATE TABLE users (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    phone       TEXT UNIQUE NOT NULL,
    created_at  TIMESTAMPTZ DEFAULT now()
);
```

Managed by Supabase Auth. `id` matches Supabase Auth `user.id`.

---

### 2.2 `persona_profile`

> **v2.0 Change**: Replaces `persona_config`. No longer a fixed persona type — now a dynamic profile generated from the benchmark quiz.

```sql
CREATE TABLE persona_profile (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id             UUID REFERENCES users(id) ON DELETE CASCADE,

    -- Income & Livelihood
    income_type         TEXT CHECK (income_type IN ('salary', 'gig', 'business', 'freelance', 'farming', 'mixed')) NOT NULL,
    income_consistency  TEXT CHECK (income_consistency IN ('steady_monthly', 'variable', 'seasonal', 'irregular')) NOT NULL,

    -- Goals & Habits
    future_goals        TEXT[] DEFAULT '{}',
        -- Values: 'emergency_fund', 'retirement', 'education', 'home_purchase', 'wedding', 'wealth_building', 'debt_repayment'
    investment_habits   TEXT CHECK (investment_habits IN ('none', 'occasional', 'regular_sip', 'active_trading')) DEFAULT 'none',
    risk_appetite       TEXT CHECK (risk_appetite IN ('conservative', 'moderate', 'aggressive')) DEFAULT 'moderate',

    -- Financial Education
    fin_education_score INTEGER DEFAULT 0 CHECK (fin_education_score BETWEEN 0 AND 10),
    fin_education_topics TEXT[] DEFAULT '{}',
        -- Values: 'sip', 'mutual_funds', 'insurance', 'fd', 'stocks', 'bonds', 'ppf', 'nps', 'crypto', 'tax_saving'

    -- Preferences
    language            TEXT DEFAULT 'english'
                            CHECK (language IN ('english', 'hindi', 'marathi', 'kannada')),
    accessibility_flags JSONB DEFAULT '{"screen_reader": false, "high_contrast": false, "reduced_motion": false}',

    -- Tamagotchi
    avatar_theme        TEXT CHECK (avatar_theme IN ('vehicle', 'plant', 'pet', 'home')) DEFAULT 'plant',

    created_at          TIMESTAMPTZ DEFAULT now(),
    updated_at          TIMESTAMPTZ DEFAULT now(),
    UNIQUE(user_id)
);
```

**`accessibility_flags` shape**:
```json
{
  "screen_reader": false,
  "high_contrast": false,
  "reduced_motion": false
}
```

---

### 2.3 `garden_state`

> **v2.0 Change**: Reflects **real-life portfolio** health, not arena simulation. Tamagotchi tier derived from portfolio score. Updated when user adds/edits holdings in `garden_portfolio`.

```sql
CREATE TABLE garden_state (
    id                   UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id              UUID REFERENCES users(id) ON DELETE CASCADE,

    -- Tamagotchi Avatar
    avatar_tier          INTEGER DEFAULT 3 CHECK (avatar_tier BETWEEN 1 AND 5),
    avatar_state         TEXT DEFAULT 'stable'
                             CHECK (avatar_state IN ('thriving','growing','stable','struggling','critical')),

    -- Portfolio Health (computed from garden_portfolio entries)
    portfolio_score      INTEGER DEFAULT 50 CHECK (portfolio_score BETWEEN 0 AND 100),
    diversification_ratio REAL DEFAULT 0,   -- 0 = single asset, 1 = perfectly diversified
    idle_cash_pct        REAL DEFAULT 100,  -- % of total wealth sitting idle (not invested)
    total_invested       REAL DEFAULT 0,    -- sum of all holdings (user-reported)
    total_current_value  REAL DEFAULT 0,    -- sum of current values (user-reported)

    -- Engagement
    streak_days          INTEGER DEFAULT 0,
    last_update_date     DATE,

    updated_at           TIMESTAMPTZ DEFAULT now(),
    UNIQUE(user_id)
);
```

**`avatar_tier` derivation logic**:

| Condition | Tier | State |
|---|---|---|
| `portfolio_score >= 81` | 5 | `thriving` |
| `portfolio_score >= 61` | 4 | `growing` |
| `portfolio_score >= 41` | 3 | `stable` |
| `portfolio_score >= 21` | 2 | `struggling` |
| else | 1 | `critical` |

**`portfolio_score` computation** (from `garden_portfolio` entries):

```
score = (diversification_weight * 30)
      + (idle_cash_penalty * 25)        -- lower idle cash = higher score
      + (goal_alignment_weight * 25)    -- holdings match declared future_goals
      + (update_consistency * 20)       -- regular portfolio updates
```

---

### 2.4 `garden_portfolio`

> **v2.0 New table**: Stores user's self-reported real-life investment holdings.

```sql
CREATE TABLE garden_portfolio (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID REFERENCES users(id) ON DELETE CASCADE,
    asset_name      TEXT NOT NULL,                          -- e.g. "Nifty 50 Index Fund", "LIC Policy"
    category        TEXT CHECK (category IN ('equity', 'mutual_fund', 'fd', 'insurance', 'gold', 'ppf', 'nps', 'crypto', 'real_estate', 'other')) NOT NULL,
    amount_invested REAL NOT NULL CHECK (amount_invested >= 0),
    current_value   REAL NOT NULL CHECK (current_value >= 0),
    date_added      DATE DEFAULT CURRENT_DATE,
    notes           TEXT,                                    -- optional user notes
    is_active       BOOLEAN DEFAULT true,                   -- false = sold/redeemed
    created_at      TIMESTAMPTZ DEFAULT now(),
    updated_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_garden_portfolio_user_id ON garden_portfolio(user_id);
CREATE INDEX idx_garden_portfolio_category ON garden_portfolio(category);
```

---

### 2.5 `arena_results`

Append-only simulation records. **Completely isolated from garden data — arena outcomes never affect Tamagotchi or portfolio score.**

```sql
CREATE TABLE arena_results (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id             UUID REFERENCES users(id) ON DELETE CASCADE,
    round_number        INTEGER NOT NULL,
    phases              JSONB NOT NULL,
    final_user_value    REAL NOT NULL,
    final_shashi_value  REAL NOT NULL,
    user_won            BOOLEAN NOT NULL,
    volatility_score    REAL DEFAULT 0,
    played_at           TIMESTAMPTZ DEFAULT now()
);
```

**`phases` JSONB shape** (array of 5 phase objects):
```json
[
  {
    "phase": 1,
    "shock_card_id": 12,
    "user_allocation": {"growth": 40, "rainy_day": 35, "safety": 25},
    "shashi_allocation": {"growth": 45, "rainy_day": 30, "safety": 25},
    "user_value_after": 26200,
    "shashi_value_after": 26800
  }
]
```

---

### 2.6 `shock_cards`

Seeded at setup. Never updated during runtime.

```sql
CREATE TABLE shock_cards (
    id                  SERIAL PRIMARY KEY,
    title               TEXT NOT NULL,
    description_en      TEXT NOT NULL,
    description_hi      TEXT,
    description_mr      TEXT,
    description_kn      TEXT,
    category            TEXT CHECK (category IN ('market','personal','policy','natural')) NOT NULL,
    growth_impact       REAL NOT NULL,    -- e.g. -0.15 = -15%
    safety_impact       REAL NOT NULL,
    rainy_day_impact    REAL NOT NULL,
    persona_relevance   TEXT[] DEFAULT '{}',  -- income types this card is most relevant to
    severity            TEXT CHECK (severity IN ('mild','moderate','severe'))
);
```

---

### 2.7 `coach_history`

> **v2.0 Change**: Now stores context for both Arena and Garden coaching sessions. The `context.screen` field distinguishes between modes.

```sql
CREATE TABLE coach_history (
    id         UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id    UUID REFERENCES users(id) ON DELETE CASCADE,
    screen     TEXT CHECK (screen IN ('arena', 'garden')) NOT NULL,
    query      TEXT NOT NULL,
    response   TEXT NOT NULL,
    context    JSONB,
    created_at TIMESTAMPTZ DEFAULT now()
);
```

**Arena context shape**:
```json
{
  "screen": "arena",
  "shock_card_id": 7,
  "phase": 3,
  "income_type": "gig",
  "fin_education_score": 3,
  "allocation": {"growth": 50, "rainy_day": 30, "safety": 20}
}
```

**Garden context shape**:
```json
{
  "screen": "garden",
  "income_type": "salary",
  "fin_education_score": 5,
  "portfolio_score": 62,
  "avatar_tier": 4,
  "idle_cash_pct": 35,
  "diversification_ratio": 0.7,
  "goals": ["retirement", "emergency_fund"]
}
```

---

## 3. Row Level Security Policies

All tables enforce RLS. Users can only read/write their own rows.

```sql
-- Example policy (repeat for each table with user_id)
ALTER TABLE garden_state ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can access own garden_state"
ON garden_state
FOR ALL
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);

-- garden_portfolio: users can CRUD their own holdings
ALTER TABLE garden_portfolio ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can manage own portfolio"
ON garden_portfolio
FOR ALL
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);
```

`shock_cards` is read-only for all authenticated users (no user_id column):

```sql
ALTER TABLE shock_cards ENABLE ROW LEVEL SECURITY;

CREATE POLICY "All authenticated users can read shock_cards"
ON shock_cards
FOR SELECT
USING (auth.role() = 'authenticated');
```

---

## 4. Indexes

```sql
-- User lookups
CREATE INDEX idx_persona_profile_user_id ON persona_profile(user_id);
CREATE INDEX idx_garden_state_user_id ON garden_state(user_id);
CREATE INDEX idx_garden_portfolio_user_id ON garden_portfolio(user_id);
CREATE INDEX idx_garden_portfolio_category ON garden_portfolio(category);
CREATE INDEX idx_arena_results_user_id ON arena_results(user_id);
CREATE INDEX idx_arena_results_played_at ON arena_results(played_at DESC);
CREATE INDEX idx_coach_history_user_id ON coach_history(user_id);
CREATE INDEX idx_coach_history_screen ON coach_history(screen);

-- Shock card filtering by category
CREATE INDEX idx_shock_cards_category ON shock_cards(category);
```

---

## 5. Dexie.js IndexedDB Schema (Offline Store)

Located in `frontend/src/utils/db.js`.

```javascript
const db = new Dexie('ArthSaathi');

db.version(2).stores({
  gardenState:     '&userId, avatarTier, portfolioScore, updatedAt',
  gardenPortfolio: '++id, userId, category, isActive',
  shockCards:      '++id, category, severity',
  personaProfile:  '&userId, incomeType, language',
  arenaResults:    '++id, userId, playedAt, synced',
  // synced: false = queued for upload on reconnect
});
```

**Store purposes**:

| Store | Contents | Sync Behaviour |
|---|---|---|
| `gardenState` | Latest garden metrics + avatar tier | Overwritten on Supabase pull |
| `gardenPortfolio` | User's real holdings (local copy) | New entries queued for upload; overwritten on pull |
| `shockCards` | 50 pre-fetched cards | Refreshed on app load (stale-while-revalidate) |
| `personaProfile` | User profile + quiz results | Overwritten on Supabase pull |
| `arenaResults` | Last 5 rounds + unsynced queue | Unsynced rows uploaded via Workbox background sync |

---

## 6. Panchayat Debate Cache (In-Memory, Backend)

Not persisted to database. Lives in `cachetools.TTLCache` in the FastAPI process.

```python
# services/cache.py
from cachetools import TTLCache
import hashlib, json

panchayat_cache = TTLCache(maxsize=200, ttl=3600)   # 1-hour TTL, 200 entries
tts_cache       = TTLCache(maxsize=500, ttl=7200)   # 2-hour TTL, 500 audio blobs
coach_cache     = TTLCache(maxsize=1000, ttl=1800)  # 30-min TTL, 1000 tip strings (Arena only)

def round_cache_key(round_summary: dict) -> str:
    return hashlib.md5(json.dumps(round_summary, sort_keys=True).encode()).hexdigest()

def coach_cache_key(income_type: str, shock_category: str, phase: int) -> str:
    """Arena coach cache key — Garden coach responses are NEVER cached."""
    return f"{income_type}:{shock_category}:{phase}"
```

**What is cached**:

| Cache | Key | Value | TTL | Notes |
|---|---|---|---|---|
| `panchayat_cache` | MD5 of round summary | Full `DebateScript` object | 1 hour | |
| `tts_cache` | MD5 of `text + language` | Audio bytes | 2 hours | |
| `coach_cache` | `income_type:shock_category:phase` | Tip text string | 30 min | **Arena mode only** — Garden mode never cached |
