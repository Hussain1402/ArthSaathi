# Technical Specification
## ArthSaathi — AI-Powered Financial Literacy Platform

**Version**: 2.0

---

## 1. System Architecture

### 1.1 Overview

The platform is a full-stack web application with a React SPA frontend, a FastAPI Python backend, and a PostgreSQL database. AI capabilities are powered by Anthropic's Claude (`claude-sonnet-4-20250514`) for coaching and debate logic, Sarvam AI for Indic-language TTS/STT/translation, ElevenLabs for high-quality voice synthesis, and Google Cloud Speech for speech recognition.

```
┌──────────────────────────────────────────────────────┐
│                    React SPA (Vite)                  │
│   Zustand (state) │ Dexie.js (IndexedDB) │ Tesseract │
└────────────────────────┬─────────────────────────────┘
                         │ HTTPS / WebSocket
┌────────────────────────▼─────────────────────────────┐
│                 FastAPI (Python 3.11.9)               │
│  Claude SDK │ Sarvam AI │ ElevenLabs │ GCloud Speech  │
│  cachetools TTLCache (in-memory)                      │
└────────────────────────┬─────────────────────────────┘
                         │
┌────────────────────────▼─────────────────────────────┐
│             PostgreSQL 15 (via Docker)                │
└──────────────────────────────────────────────────────┘
```

---

## 2. Frontend

| Concern | Library | Version |
|---|---|---|
| Framework | React | 18.3.1 |
| Build Tool | Vite | 5.4.2 |
| Global State | Zustand | 4.5.5 |
| Offline / Cache DB | Dexie.js (IndexedDB) | 3.2.7 |
| OCR (Document Verifier) | Tesseract.js | 5.1.1 |
| Runtime | Node.js LTS | 20.18.0 |

### 2.1 State Management (Zustand)

- `useUserStore` — persona profile (from quiz), language preference, onboarding status, auth token
- `useGardenStore` — avatar tier, portfolio score, holdings list, idle cash % (always synced from Supabase, never cached locally beyond session)
- `useArenaStore` — active shock card, round number, phase, score, allocations. **Strictly isolated from `useGardenStore`**
- `useCoachStore` — coaching messages, context (screen-aware: arena or garden), fingerprint for arena caching
- `usePanchayatStore` — debate round state, cached takeaway bullets

### 2.2 Offline Caching (Dexie.js)

- `gardenState` table — latest garden metrics + avatar tier
- `gardenPortfolio` table — user's real holdings (local copy, queued for upload)
- `shock_cards` table — stores translated shock card objects (30 cards × 4 languages)
- `tts_blobs` table — stores audio blobs for fixed UI strings keyed by `locale_key`
- `personaProfile` table — user quiz results and preferences
- `arenaResults` table — last 5 rounds + unsynced queue
- TTL enforced at write time via a `cached_at` timestamp; entries older than 24 hours are invalidated on load

### 2.3 Modules / Pages

| Route | Module | Description |
|---|---|---|
| `/` | Login | Phone OTP authentication |
| `/onboard` | Onboarding | 5-step benchmark quiz → dynamic persona profile |
| `/garden` | The Garden | Real portfolio dashboard + Tamagotchi avatar |
| `/arena` | The Arena | Simulation game (virtual ₹25K duel) |
| `/panchayat` | Financial Panchayat | Post-round AI debate |

**Overlay Panels** (slide-up, not routes):
| Trigger | Panel | Available On |
|---|---|---|
| Coach FAB | Coach's Timeout | Garden (Portfolio Advisor mode) + Arena (Game Coach mode) |
| Upload FAB | Document Verifier | Garden |
| Add FAB | Add Holding | Garden |

---

## 3. Backend

| Concern | Library | Version |
|---|---|---|
| Framework | FastAPI | 0.115.4 |
| Runtime | Python | 3.11.9 |
| AI SDK | anthropic | 0.36.2 |
| In-memory Cache | cachetools (TTLCache) | 5.5.0 |
| DB Driver | asyncpg / SQLAlchemy | latest stable |
| Containerisation | Docker | 27.3.1 |
| OS | Ubuntu | 22.04 LTS |

### 3.1 API Routes

| Method | Path | Description |
|---|---|---|
| POST | `/api/onboarding/persona` | Save dynamic persona profile from quiz |
| GET | `/api/persona/{user_id}` | Fetch persona profile |
| GET | `/api/garden/{user_id}` | Fetch garden state + avatar tier |
| POST | `/api/garden/holding` | Add a portfolio holding |
| PUT | `/api/garden/holding/{id}` | Update a holding |
| DELETE | `/api/garden/holding/{id}` | Remove a holding |
| GET | `/api/garden/holdings/{user_id}` | List all holdings |
| POST | `/api/garden/recalculate/{user_id}` | Recompute portfolio score + avatar tier |
| POST | `/api/arena/start` | Start a new arena round (draw 5 cards) |
| POST | `/api/arena/phase` | Submit phase allocation + get result |
| POST | `/api/arena/end` | Finalise round, compute winner |
| GET | `/api/arena/shock` | Draw a shock card (uncached) |
| POST | `/api/coach/message` | Claude coaching (screen-aware: arena or garden) |
| POST | `/api/verify/document` | OCR + Claude document analysis |
| POST | `/api/panchayat/generate` | Generate/fetch debate script |
| GET | `/api/translations/cards` | Serve translated shock cards |
| POST | `/api/tts/generate` | Generate / serve cached TTS audio |

### 3.2 Caching Strategy

| Data | Cache? | Backend Method | TTL | Notes |
|---|---|---|---|---|
| Shock card translations (30 × 4 langs) | ✅ Yes | TTLCache | 24 h | |
| Coach tips — Arena mode (fingerprint match) | ✅ Yes | TTLCache keyed on fingerprint | 1 h | Same income_type + shock category + phase |
| Coach responses — Garden mode | ❌ No | — | — | **Freeform always hits Claude** |
| Panchayat debate scripts (per round hash) | ✅ Yes | TTLCache keyed on hash | 6 h | |
| Sarvam TTS audio blobs (fixed UI strings) | ✅ Yes | TTLCache + Dexie.js client | 24 h | |
| Live Claude coaching (freeform) | ❌ No | — | — | |
| Arena shock selection | ❌ No | — | — | |
| Garden state / portfolio | ❌ No | Always DB | — | |

```python
from cachetools import TTLCache

tts_cache = TTLCache(maxsize=500, ttl=86400)        # 24h
translation_cache = TTLCache(maxsize=200, ttl=86400)
coach_cache = TTLCache(maxsize=1000, ttl=3600)       # 1h — Arena mode only
panchayat_cache = TTLCache(maxsize=300, ttl=21600)   # 6h
```

### 3.3 Coach Dual-Mode System Prompts

**Arena — Game Coach**:
```
You are ArthSaathi's Game Coach. The user is playing a virtual investment simulation.
User profile: {income_type}, education score {fin_education_score}/10, risk appetite {risk_appetite}.
Current scenario: shock card "{shock_title}", phase {phase}/5, allocation: {allocation}.
Explain what this shock means and help them think about their allocation.
Use {metaphor_set} metaphors. Max 2 sentences. Never name specific stocks or funds.
```

**Garden — Portfolio Advisor**:
```
You are ArthSaathi's Portfolio Advisor. The user is reviewing their real investment portfolio.
User profile: {income_type}, education score {fin_education_score}/10, goals: {future_goals}.
Portfolio: score {portfolio_score}/100, tier {avatar_tier}/5, idle cash {idle_cash_pct}%, diversification {diversification_ratio}.
Answer their question about their portfolio or financial concepts.
Use {metaphor_set} metaphors. Max 2 sentences. Never name specific stocks or funds. Never guarantee returns.
```

---

## 4. External APIs

| Service | Purpose | Version / Notes |
|---|---|---|
| Anthropic Claude | Coaching (Arena + Garden), debate scripts, document analysis | SDK 0.36.2, model `claude-sonnet-4-20250514` |
| Sarvam AI | Indic TTS (Marathi, Kannada, Hindi), STT, Translation | TTS + translation outputs cached via TTLCache |
| ElevenLabs | High-quality voice synthesis | 1.9.0 |
| Google Cloud Speech | Speech-to-text | 2.27.0 |

---

## 5. Database (PostgreSQL 15)

### Core Tables

```sql
users (id, phone, created_at)
persona_profile (id, user_id, income_type, income_consistency, future_goals[], investment_habits, risk_appetite, fin_education_score, fin_education_topics[], language, accessibility_flags, avatar_theme, created_at, updated_at)
garden_state (id, user_id, avatar_tier, avatar_state, portfolio_score, diversification_ratio, idle_cash_pct, total_invested, total_current_value, streak_days, last_update_date, updated_at)
garden_portfolio (id, user_id, asset_name, category, amount_invested, current_value, date_added, notes, is_active, created_at, updated_at)
arena_results (id, user_id, round_number, phases, final_user_value, final_shashi_value, user_won, volatility_score, played_at)
shock_cards (id, title, description_en/hi/mr/kn, category, growth_impact, safety_impact, rainy_day_impact, persona_relevance[], severity)
coach_history (id, user_id, screen, query, response, context, created_at)
```

See `schema.md` for full DDL and JSONB shapes.

---

## 6. Infrastructure

| Component | Choice | Version |
|---|---|---|
| Containerisation | Docker + Docker Compose | 27.3.1 |
| Database | PostgreSQL | 15 |
| OS | Ubuntu | 22.04 LTS |
| Node Runtime | Node.js LTS | 20.18.0 |

### Docker Compose Services
- `frontend` — Vite dev / production build served via nginx
- `backend` — FastAPI via Uvicorn
- `db` — PostgreSQL 15
- `migrate` — one-shot Alembic migration runner

---

## 7. Security & Compliance

- All API keys stored in environment variables, never committed
- JWT-based auth for user sessions
- OCR and document content never persisted beyond the session unless user opts in
- Real portfolio values are user-entered — stored in DB but **never sent to Claude**. Only summary stats (score, diversification ratio, idle %) sent as coaching context
- Claude prompts include persona context but no PII forwarded to external APIs
- HTTPS enforced in production via nginx reverse proxy

---

## 8. Performance Targets (Hackathon Scope)

| Metric | Target |
|---|---|
| Coaching response latency (Arena, cached) | < 100 ms |
| Coaching response latency (Garden, freeform) | < 3 s |
| TTS audio delivery | < 1 s (cached) / < 4 s (fresh) |
| Arena shock card load | < 200 ms |
| OCR processing | < 5 s for A4 document |
| Garden state sync | < 500 ms |
| Portfolio score recalculation | < 300 ms |
| Tamagotchi tier transition animation | 600 ms |
