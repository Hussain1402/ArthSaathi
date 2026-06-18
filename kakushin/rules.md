# Rules & Conventions
## ArthSaathi — AI-Powered Financial Literacy Platform

**Version**: 2.0

> These rules are binding for the duration of the hackathon. Any deviation must be discussed and logged in the Blockers Log in `tracker.md`.

---

## 1. Code Style

### General
- All code must be written in English (variable names, comments, commit messages)
- No magic numbers — use named constants or environment variables
- Delete dead code; don't comment it out and leave it
- Every function must have a single, clear responsibility

### Python (Backend)
- Follow PEP 8; use `black` for formatting (line length 88)
- Type-hint every function signature
- Use `async def` for all FastAPI route handlers
- No bare `except:` — always catch specific exception types
- Environment variables accessed only via `os.getenv()` with a fallback or explicit error

### JavaScript / TypeScript (Frontend)
- Use functional components only — no class components
- Props must be typed (TypeScript interfaces or PropTypes)
- No inline styles — use CSS custom properties and component classes from design.md
- State that is used in more than one component lives in Zustand, not local `useState`
- `console.log` statements must be removed before any commit to `main`

---

## 2. Git Conventions

### Branch Naming
```
feature/<module>-<short-description>    e.g. feature/arena-shock-card-api
fix/<short-description>                 e.g. fix/coach-cache-ttl-key
chore/<short-description>               e.g. chore/update-env-example
```

### Commit Messages
Follow Conventional Commits format:
```
<type>(<scope>): <short description>

feat(arena): add persona-aware difficulty scaling
fix(coach): resolve TTLCache key collision on fingerprint hash
chore(db): add missing index on garden_portfolio.category
docs(readme): add cold-start docker instructions
```

Types: `feat`, `fix`, `chore`, `docs`, `test`, `refactor`

### Merge Rules
- `main` is protected — no direct pushes
- Every merge requires at least a self-review pass (read the diff before merging)
- Squash commits when merging feature branches to keep `main` history clean
- Tag `main` as `v1.0.0-hackathon` only when all Phase 4 tasks are done

---

## 3. Environment & Secrets

- All secrets go in `.env` — never hardcoded, never committed
- `.env.example` must be updated whenever a new key is added
- Keys required:
  ```
  ANTHROPIC_API_KEY=
  SARVAM_API_KEY=
  ELEVENLABS_API_KEY=
  GOOGLE_CLOUD_CREDENTIALS=
  DATABASE_URL=
  JWT_SECRET=
  ```
- If a key is missing at startup, the app must log a clear error and exit — no silent failures

---

## 4. Module Rules

### Dynamic Persona System
- Persona is generated from the benchmark quiz — **no hard-coded persona types** (Priya, Rajesh, Kisan, Divya are example archetypes only, never referenced in code)
- `persona_profile` stores all quiz dimensions as structured fields, not a single enum
- Avatar theme is a user **choice** (vehicle, plant, pet, home) — not derived from quiz results
- `fin_education_score` is computed as a simple count of checked topics (0–10)
- Coach metaphor set is derived from `income_type` at runtime, not hard-coded per persona

### The Garden (Real Portfolio)
- Garden tracks **real-life, user-entered investments** — completely separate from Arena
- Garden avatar tier and state are derived from `portfolio_score`, which is computed from `garden_portfolio` entries
- Garden state must **always** be fetched fresh from the database — no TTLCache, no Dexie.js caching of garden_state beyond offline fallback
- Portfolio score recalculation happens **on every holding add/edit/delete** via `POST /api/garden/recalculate`
- Real portfolio values (amount_invested, current_value) are stored in DB but **never sent to Claude** — only summary stats (score, diversification_ratio, idle_cash_pct) sent as context
- Arena wins/losses do **NOT** affect Garden Tamagotchi or portfolio score — ever

### The Arena (Simulation)
- Arena is a **virtual simulation game** — all transactions are fictional
- Shock card selection must be random and unpredictable — no caching of the drawn card
- Shock cards are weighted by `persona_profile.income_type` and `future_goals` for relevance
- Arena and Garden state must use separate Zustand slices and separate API calls — no shared state object
- Starting difficulty is set by `fin_education_score` + `investment_habits`, not a global setting
- Arena results are stored in `arena_results` only — never written to `garden_state` or `garden_portfolio`

### Coach's Timeout (Dual-Mode)
- Coach operates in **two modes**: Game Coach (Arena) and Portfolio Advisor (Garden)
- **Arena mode**: context includes shock card, phase, allocation. Tips for identical fingerprints (income_type + shock_category + phase) may be cached (TTLCache, 1h TTL)
- **Garden mode**: context includes portfolio score, tier, idle cash %, goals. Freeform queries **always hit Claude — never cached**
- Context fingerprint must be a deterministic hash — same three inputs always produce the same key
- Claude system prompt must include the user's `fin_education_score`, `income_type`, and `language` on every call
- System prompts are **different** per mode — see tech-spec §3.3 for templates
- Guardrail suffix on every prompt: no specific stock/fund names, no guaranteed returns, no crypto/NFT advice

### Document Verifier
- OCR text must not be persisted to the database unless the user explicitly saves the document
- Claude analysis must return output in the user's selected locale language
- If Tesseract confidence is below 70%, prompt the user to retake or re-upload the image

### Financial Panchayat
- Debate scripts are cached per round summary hash — same scenario inputs always map to the same hash
- Debate language complexity is adapted to `fin_education_score` — lower scores get simpler language
- A cache miss generates a new script via Claude; a cache hit returns the stored script instantly
- Takeaway bullets are part of the cached debate object — they must not be regenerated separately
- TTS narration for debate turns uses ElevenLabs — Sarvam AI is for Indic locale UI strings only

---

## 5. Caching Rules

| Rule | Detail |
|---|---|
| Cache keys must be deterministic | Same inputs → same key, always |
| TTL values are fixed | TTS/translations: 24 h · Coach tips (Arena only): 1 h · Panchayat scripts: 6 h |
| Garden coach is NEVER cached | Freeform portfolio questions always hit Claude |
| No silent cache failures | If TTLCache throws, log the error and fall through to the live API call |
| Client cache (Dexie.js) uses `cached_at` timestamp | Entries older than 24 h are invalidated on load |
| Cache hit/miss must be logged | Format: `[CACHE HIT] <cache_name> key=<key>` / `[CACHE MISS] <cache_name> key=<key>` |
| No Redis | In-memory `cachetools.TTLCache` only — keep infrastructure zero-dependency for hackathon |

---

## 6. Data Isolation Rules

| Data Domain | Table(s) | Affects Tamagotchi? | Affects Portfolio Score? |
|---|---|---|---|
| Real portfolio | `garden_portfolio`, `garden_state` | ✅ Yes | ✅ Yes |
| Arena simulation | `arena_results` | ❌ Never | ❌ Never |
| Coach history | `coach_history` | ❌ No | ❌ No |
| Persona profile | `persona_profile` | Indirect (theme choice) | Indirect (score formula weights) |

---

## 7. API Design Rules

- All routes prefixed with `/api/`
- Successful responses return `{ data: ... }` wrapper
- Errors return `{ error: { code: "...", message: "..." } }` with appropriate HTTP status
- No endpoint returns a raw string — always JSON
- Pagination not required for hackathon scope, but list endpoints must include a `count` field
- All POST bodies validated via Pydantic models — no raw `request.json()` access

---

## 8. Testing Rules (Hackathon Scope)

- Unit tests are not mandatory but strongly encouraged for: cache key generation, portfolio score computation, avatar tier derivation
- Every API route must be manually tested via Postman or `curl` before marking as done in the tracker
- The full happy-path user journey (onboarding quiz → garden → add holding → arena → coach → panchayat) must pass end-to-end before submission
- Offline mode (Dexie.js cache) must be tested with DevTools network set to "Offline" before submission
- Tamagotchi tier transitions (both up and down) must be visually verified

---

## 9. Demo Rules

- Demo must cover all five modules: Garden, Arena, Coach's Timeout (both modes), Document Verifier, Financial Panchayat
- Show Coach in **both** contexts: ask about a shock card in Arena, then ask about portfolio in Garden
- Show Tamagotchi **tier change**: add a profitable holding to trigger an upgrade, or show the tier difference between a healthy and unhealthy portfolio
- At least one Indic language (Marathi preferred) must be demonstrated during the demo
- Cache behaviour (fast repeat response) should be demonstrated in Coach's Timeout (Arena mode)
- Offline audio playback should be demonstrated in the Arena
- Demo duration: 3 minutes maximum
- No live internet dependency for TTS during demo — all fixed UI strings must be pre-cached

---

## 10. Communication Rules

- Update `tracker.md` at the end of every work session — no exceptions
- If blocked for more than 30 minutes, log it in the Blockers Log immediately
- Don't silently change a module's behaviour — discuss first, then update the relevant spec file
- If a scope cut is needed, cut from M8 Polish before cutting any M2–M6 module functionality
