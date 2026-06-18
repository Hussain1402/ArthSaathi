# Implementation Plan — ArthSaathi
## Modular Build Order (Most → Least Critical)

**Version**: 2.0

---

## Build Philosophy

> **Every module is a vertical slice**: backend API + frontend UI + acceptance test, built and demo-able independently before moving on.
> Modules are ordered by **dependency depth** and **demo impact**.

### v2.0 Key Design Changes

1. **Dynamic Persona System** — No fixed personas. A benchmark quiz generates a unique profile per user based on income type, consistency, goals, habits, risk appetite, and financial education level.
2. **Tamagotchi Avatar Evolution** — Users pick a theme (vehicle, plant, pet, home). The avatar has 5 tiers that upgrade/downgrade based on **real portfolio health**, not Arena results.
3. **Garden = Real Portfolio** — Garden tracks actual, user-entered investments. Completely separate from the Arena simulation.
4. **Dual-Mode Coach** — Coach works in Arena (Game Coach: explain shock cards, strategies) AND Garden (Portfolio Advisor: answer portfolio questions, explain concepts).

### Dependency Graph

```
M0  Foundation (repo, DB, auth, design tokens)
 ├── M1  Onboarding (benchmark quiz → dynamic persona profile)
 │    ├── M2  Arena (simulation game — highest demo value)
 │    │    ├── M4  Coach — Arena Mode (Game Coach)
 │    │    └── M5  Financial Panchayat (post-round debate)
 │    ├── M3  Garden (real portfolio + Tamagotchi)
 │    │    ├── M4  Coach — Garden Mode (Portfolio Advisor)
 │    │    └── M6  Document Verifier (standalone utility)
 │    └── M7  Voice & i18n Layer (Sarvam TTS/STT, translations)
 └── M8  Polish & Accessibility (cross-cutting)
      └── M9  Submission & Demo Prep
```

### Priority Rationale

| Priority | Module | Why this rank |
|---|---|---|
| P0 | Foundation | Everything depends on it — cannot write a single feature without repo, DB, and auth |
| P1 | Onboarding | Dynamic persona profile is input to every downstream module |
| P2 | Arena | Core gameplay; highest demo impact; produces data for Panchayat |
| P3 | Garden + Tamagotchi | Primary home screen; real portfolio tracker; emotional anchor of the app |
| P4 | Coach (Dual-Mode) | Live AI coaching in both Arena and Garden is the main "agentic" differentiator |
| P5 | Financial Panchayat | Post-round debate is unique but depends on Arena data |
| P6 | Document Verifier | Standalone feature; high value but zero dependencies on game loop |
| P7 | Voice & i18n | Enhances every module but is additive — all modules work text-only without it |
| P8 | Polish & Accessibility | Cross-cutting quality pass after all features are functional |
| P9 | Submission | Final packaging and demo prep |

---

## M0 — Foundation (P0 · Day 1 morning)

> **Goal**: Repo boots, DB has tables, auth works, design system CSS is ready.

### M0.1 Project Scaffold

| # | Task | Owner | Done When |
|---|---|---|---|
| 0.1 | Create monorepo: `/frontend`, `/backend`, `/docs` | BOTH | Folders exist, README present |
| 0.2 | Vite + React 18 scaffold with Zustand, Dexie.js, Tesseract.js | FE | `npm run dev` renders blank shell |
| 0.3 | FastAPI scaffold with `/api/health` endpoint | BE | Returns `{ status: "ok" }` |
| 0.4 | Docker Compose: `frontend`, `backend`, `db`, `migrate` services | BE | `docker compose up` starts all services |
| 0.5 | `.env.example` with all 6 keys documented | BE | Committed, no real secrets |

### M0.2 Database & Migrations

| # | Task | Owner | Done When |
|---|---|---|---|
| 0.6 | PostgreSQL 15 container + Alembic migration scaffold | BE | Migrations run without error |
| 0.7 | Create all 7 core tables (`users`, `persona_profile`, `garden_state`, `garden_portfolio`, `arena_results`, `shock_cards`, `coach_history`) | BE | Tables exist in local DB |
| 0.8 | Seed `shock_cards` (30 cards across 4 categories, with `persona_relevance` tags) | BE | 30 rows, categories balanced |
| 0.9 | Add translated descriptions (4 languages × 30 cards) | BE | 120 translation fields populated |
| 0.10 | Row Level Security policies on all tables | BE | RLS enforced per user |
| 0.11 | Indexes on frequently queried columns | BE | All indexes from schema.md created |

### M0.3 Auth Layer

| # | Task | Owner | Done When |
|---|---|---|---|
| 0.12 | Supabase Auth OTP flow (phone-based) | BE | OTP sent and verified via Supabase |
| 0.13 | JWT issue + verify middleware on FastAPI | BE | Protected route returns 401 without token |
| 0.14 | Zustand `useUserStore` with token persistence | FE | Token survives page refresh (localStorage) |
| 0.15 | `ProtectedRoute` wrapper component | FE | Unauthenticated user redirected to `/login` |

### M0.4 Design System (CSS Foundation)

| # | Task | Owner | Done When |
|---|---|---|---|
| 0.16 | Global CSS custom properties (colours, typography, spacing, tier gradients) | FE | All tokens from design.md implemented |
| 0.17 | Glassmorphism card class `.card-glass` | FE | Cards render with backdrop blur |
| 0.18 | Button variants `.btn-primary`, `.btn-accent` | FE | Hover/active/disabled states work |
| 0.19 | Animation keyframes (10 animations incl. `tierUpgrade`, `tierDowngrade`) | FE | Animations play; disabled by `prefers-reduced-motion` |
| 0.20 | High-contrast override class `.high-contrast` | FE | All text ≥ 4.5:1 contrast ratio |
| 0.21 | Responsive breakpoints (360px, 768px, 1024px) | FE | Layout adjusts at each breakpoint |
| 0.22 | Holding card component `.holding-card` | FE | Profit/loss colours render correctly |

**✅ M0 Checkpoint**: `docker compose up` boots all services. DB has 7 tables + seeded data. Auth flow works. Design tokens render correctly.

---

## M1 — Onboarding Module (P1 · Day 1 afternoon)

> **Goal**: New user completes a benchmark quiz that generates a unique persona profile. Selects a Tamagotchi theme and lands on the Garden.

### M1.1 Backend

| # | Task | Owner | Done When |
|---|---|---|---|
| 1.1 | `POST /api/onboarding/persona` — validate and save `persona_profile` with all quiz dimensions | BE | Saves all fields; rejects invalid enum values |
| 1.2 | Compute `fin_education_score` from checked topics count (0–10) | BE | Score matches number of checked topics |
| 1.3 | Create initial `garden_state` row with defaults on persona save | BE | Garden state exists for new user |
| 1.4 | `GET /api/persona/{user_id}` — fetch saved profile | BE | Returns full profile or 404 |

### M1.2 Frontend — 5-Step Benchmark Quiz

| # | Task | Owner | Done When |
|---|---|---|---|
| 1.5 | Step 1 UI — Income: type (6 options) + consistency (4 options) | FE | Both selections stored |
| 1.6 | Step 2 UI — Goals (multi-select) + Investment habits (4 options) + Risk appetite (3 options) | FE | All selections stored |
| 1.7 | Step 3 UI — Financial Knowledge Checklist (10 topics, checkboxes) | FE | Score computed on check/uncheck |
| 1.8 | Step 4 UI — Language selector + Tamagotchi theme selector (4 themes with tier previews) | FE | Theme preview shows all 5 tiers |
| 1.9 | Step 5 UI — Accessibility toggles (screen reader, high contrast, reduced motion) | FE | Toggles set accessibility_flags |
| 1.10 | Wizard navigation (back/next/complete) with animated transitions | FE | 5-step flow completes smoothly |
| 1.11 | Redirect logic: no `persona_profile` → `/onboard`; has profile → `/garden` | FE | Works on fresh login and page refresh |

**✅ M1 Checkpoint**: New user completes 5-step quiz, profile saved with all dimensions, redirected to Garden with correct Tamagotchi theme.

---

## M2 — Arena Module (P2 · Day 1 evening – Day 2 morning) ⭐ HIGHEST DEMO VALUE

> **Goal**: User plays a 5-phase allocation duel against Smart Shashi. **Completely isolated from Garden portfolio.**

### M2.1 Backend — Game Engine

| # | Task | Owner | Done When |
|---|---|---|---|
| 2.1 | `POST /api/arena/start` — draw 5 shock cards (weighted by `income_type` + `future_goals`), create round | BE | Returns 5 relevant cards |
| 2.2 | `POST /api/arena/phase` — accept allocation, compute Shashi's, apply impacts, return phase result | BE | Correct value calculation |
| 2.3 | Smart Shashi heuristic: base 40/35/25, adjust on shock category + user lead | BE | Shashi adapts per scenario |
| 2.4 | Dynamic difficulty: starting tier from `fin_education_score` + `investment_habits`; scales with wins | BE | Higher-skilled users face harder cards |
| 2.5 | `POST /api/arena/end` — finalise round, compute winner | BE | Returns `{round_summary, arena_stats}` |
| 2.6 | Arena results stored in `arena_results` only — **never touches garden_state or garden_portfolio** | BE | Confirmed via code review |

### M2.2 Frontend — Game UI

| # | Task | Owner | Done When |
|---|---|---|---|
| 2.7 | Match lobby: profile-themed intro + virtual purse (₹25,000) + "Start Duel" | FE | Lobby renders; button triggers start |
| 2.8 | Isolation banner: "🎮 This is a simulation. Does not affect your Garden." | FE | Banner visible throughout Arena |
| 2.9 | Shock card reveal with flip animation | FE | Card flips in on each phase |
| 2.10 | 3-bucket allocation UI: drag/slide into Growth / Rainy Day / Safety | FE | Total = 100% enforced |
| 2.11 | 60-second phase timer with visual countdown | FE | Timer expires → last valid allocation submitted |
| 2.12 | Live HUD: user value vs Shashi value, phase dots, risk meter | FE | Updates after each phase |
| 2.13 | Round end screen: animated value reveal, confetti/encouragement | FE | Win → confetti; Loss → tip |
| 2.14 | Navigation: "View Analysis" → `/panchayat`, "Play Again" → restart, "Back to Garden" → `/garden` | FE | All paths work |
| 2.15 | Zero-risk banner: persistent, non-dismissable | FE | Always visible |
| 2.16 | Zustand `useArenaStore` — **separate from `useGardenStore`** | FE | No shared state slices |

### M2.3 Offline Arena Support

| # | Task | Owner | Done When |
|---|---|---|---|
| 2.17 | Pre-fetch 50 shock cards to Dexie.js on app load | FE | Cards available offline |
| 2.18 | Queue offline results in Dexie.js `arenaResults` store | FE | Stored with `synced: false` |
| 2.19 | Workbox background sync on reconnect | FE | Results synced in order |

**✅ M2 Checkpoint**: Complete 5-phase duel works. Arena data strictly isolated from Garden. Offline play works.

---

## M3 — Garden Module (P3 · Day 2) 🌱 REAL PORTFOLIO + TAMAGOTCHI

> **Goal**: Home screen with Tamagotchi avatar that evolves based on real-life portfolio health. Users manually log investments.

### M3.1 Backend — Portfolio Engine

| # | Task | Owner | Done When |
|---|---|---|---|
| 3.1 | `POST /api/garden/holding` — add a portfolio holding (asset, category, amounts) | BE | Holding saved; score recalculated |
| 3.2 | `PUT /api/garden/holding/{id}` — update current value or details | BE | Holding updated; score recalculated |
| 3.3 | `DELETE /api/garden/holding/{id}` — mark holding as inactive | BE | Holding deactivated; score recalculated |
| 3.4 | `GET /api/garden/holdings/{user_id}` — list all active holdings | BE | Returns holdings with profit/loss per entry |
| 3.5 | `POST /api/garden/recalculate/{user_id}` — recompute portfolio score from all holdings | BE | Score formula: diversification(30) + idle_cash(25) + goal_alignment(25) + consistency(20) |
| 3.6 | Avatar tier derivation from portfolio score (81+ → T5, 61+ → T4, 41+ → T3, 21+ → T2, else → T1) | BE | Correct tier computed |
| 3.7 | `GET /api/garden/{user_id}` — return full garden state + holdings + tier | BE | Fresh from DB, never cached |

### M3.2 Frontend — Tamagotchi Dashboard

| # | Task | Owner | Done When |
|---|---|---|---|
| 3.8 | Tamagotchi avatar display: theme-specific artwork × 5 tiers | FE | Correct avatar per theme + tier |
| 3.9 | Tier-specific idle animations (float+glow for T5, shake for T1, etc.) | FE | Animations match design.md tables |
| 3.10 | Tier upgrade animation (`tierUpgrade` + confetti) | FE | Plays on score improvement crossing tier boundary |
| 3.11 | Tier downgrade animation (`tierDowngrade` + amber pulse) | FE | Plays on score decline crossing tier boundary |
| 3.12 | Background gradient shifts with tier | FE | Gradient changes per tier |
| 3.13 | Portfolio score ring (SVG, 0–100) | FE | Ring fills proportionally |
| 3.14 | Holdings list: scrollable cards with category badge + profit/loss indicator | FE | Cards render; green for profit, red for loss |
| 3.15 | "Add Holding" slide-up panel: asset name, category dropdown, amount invested, current value, notes | FE | Form validates and submits |
| 3.16 | Edit/delete holding: tap card → edit panel, swipe → delete confirmation | FE | CRUD operations work |
| 3.17 | 3 FABs: bottom-left (document upload), bottom-centre (+ add holding), bottom-right (coach) | FE | All FABs visible with correct aria-labels |
| 3.18 | "Play Arena" button prominently above holdings list | FE | Navigates to `/arena` |
| 3.19 | Arena rounds history section: list of last 5 rounds with win/loss badges | FE | Tap → navigate to Panchayat |
| 3.20 | Garden disclaimer banner: "📊 Self-tracking tool — not financial advice." | FE | Fixed at bottom, non-dismissable |
| 3.21 | Zustand `useGardenStore` — always fresh from Supabase, never cached beyond offline fallback | FE | Store refreshes on every `/garden` visit |

**✅ M3 Checkpoint**: Garden renders Tamagotchi at correct tier. Users can add/edit/delete holdings. Score recalculates. Tier transitions animate. Completely isolated from Arena.

---

## M4 — Coach's Timeout (P4 · Day 2) — DUAL MODE

> **Goal**: AI coach works in Arena (Game Coach: explains scenarios) AND Garden (Portfolio Advisor: answers portfolio questions).

### M4.1 Backend — Shared Coach Engine

| # | Task | Owner | Done When |
|---|---|---|---|
| 4.1 | `POST /api/coach/message` — screen-aware endpoint (accepts `screen: "arena" | "garden"`) | BE | Routes to correct system prompt |
| 4.2 | Arena system prompt: game context, shock card explanation, allocation strategy | BE | Response relevant to current game state |
| 4.3 | Garden system prompt: portfolio context, concept explanation, strategy suggestions | BE | Response relevant to portfolio health |
| 4.4 | Persona-driven metaphor set: derived from `income_type` at runtime | BE | Gig → delivery metaphors, farming → harvest, salary → household budget |
| 4.5 | Guardrails: no stock names, no guaranteed returns, no crypto/NFT advice | BE | Forbidden patterns filtered |
| 4.6 | Arena fingerprint cache: `income_type + shock_category + phase` → TTLCache (1h) | BE | Repeated Arena contexts served from cache < 100 ms |
| 4.7 | Garden mode: freeform always hits Claude — **never cached** | BE | Garden queries always fresh |
| 4.8 | `coach_history` table: store query + response + context with `screen` field | BE | Both Arena and Garden history stored |
| 4.9 | `fin_education_score` controls response complexity (low → simple, high → technical) | BE | Verified with test prompts |

### M4.2 Frontend — Coach Panel

| # | Task | Owner | Done When |
|---|---|---|---|
| 4.10 | Floating FAB (mic + text) on both Arena and Garden screens | FE | FAB visible on both screens |
| 4.11 | Coach slide-up panel: chat thread UI with message history | FE | Messages render in thread |
| 4.12 | Auto-detect screen context: Arena passes shock card + phase, Garden passes portfolio summary | FE | Correct context sent per screen |
| 4.13 | Mode indicator in panel header: "🎮 Game Coach" or "📊 Portfolio Advisor" | FE | Label updates per screen |
| 4.14 | Voice input via Sarvam STT (fallback: Google Cloud STT → Web Speech API) | FE | Speech-to-text works |
| 4.15 | Loading state: "Coach is thinking..." with animated dots | FE | Shown during Claude response |
| 4.16 | Suggested prompts: pre-filled context-aware suggestions per mode | FE | Arena: "What does this shock mean?", Garden: "How do I diversify?" |

**✅ M4 Checkpoint**: Coach responds contextually in both Arena and Garden. Arena tips cached. Garden always fresh. Guardrails block forbidden content. Mode indicator shows correct label.

---

## M5 — Financial Panchayat Module (P5 · Day 2 evening)

> **Goal**: Post-Arena-round AI debate with language complexity adapted to the user's `fin_education_score`.

### M5.1 Backend

| # | Task | Owner | Done When |
|---|---|---|---|
| 5.1 | `POST /api/panchayat/generate` — 4-exchange debate (8 Claude calls) with complexity from `fin_education_score` | BE | Returns `{exchanges[], takeaway_bullets[], audio_segments[]}` |
| 5.2 | Round summary hash generation (MD5 of sorted JSON) | BE | Same inputs → same hash |
| 5.3 | TTLCache for debate scripts (6 h TTL, keyed on hash) | BE | Replay returns cached script |
| 5.4 | Takeaway bullets (3) are part of cached object — never regenerated separately | BE | Bullets returned with debate on cache hit |
| 5.5 | TTS per speaker: ElevenLabs for English, Sarvam for Indic | BE | Audio with distinct voice IDs |

### M5.2 Frontend

| # | Task | Owner | Done When |
|---|---|---|---|
| 5.6 | Debate UI: alternating chat bubbles (Skeptic left, Growth right) | FE | Distinct styles/colours |
| 5.7 | Active speaker highlighting with glow ring | FE | Currently-speaking agent highlighted |
| 5.8 | Sequential audio auto-play with typewriter text reveal | FE | Audio + text sync |
| 5.9 | Speed controls: 1×, 1.5×, 2× | FE | Adjustable |
| 5.10 | Play/pause toggle | FE | Works mid-debate |
| 5.11 | Takeaway card: 3 bullets, animated entry | FE | Appears after debate ends |
| 5.12 | "Share" → Web Share API, "Save" → download as image | FE | Both actions work |
| 5.13 | Replay from Garden: tap round → `/panchayat?round_id=xxx` | FE | Cache or regenerate |

**✅ M5 Checkpoint**: Debate plays after Arena round. Complexity matches user's education level. Cache hits skip regeneration.

---

## M6 — Document Verifier Module (P6 · Day 2–3)

> **Goal**: User uploads a suspicious document and gets an instant scam verdict with audio explanation.

| # | Task | Owner | Done When |
|---|---|---|---|
| 6.1 | File upload UI: image picker via FAB on Garden screen | FE | File selected and preview shown |
| 6.2 | Tesseract.js OCR runs client-side → extracted text | FE | OCR text extracted in browser |
| 6.3 | Confidence check: if < 70%, prompt "retake with clearer image" | FE | Low-confidence warning shown |
| 6.4 | `POST /api/verify/document` — receive OCR text + persona_profile + language | BE | Endpoint validates input |
| 6.5 | Rule-based keyword scan | BE | Keywords flagged before Claude call |
| 6.6 | Claude red flag explanation (≤ 3 sentences, adapted to `fin_education_score`) | BE | Explanation in correct locale |
| 6.7 | Structured response: `{is_flagged, explanation, red_flags[], audio_url}` | BE | All fields present |
| 6.8 | Sarvam TTS audio warning for flagged documents | BE | Audio generated |
| 6.9 | Warning UI: red banner + audio auto-play + per-flag breakdown | FE | Visual + audio warning |
| 6.10 | Clean state: "Document looks clean" message | FE | Renders correctly |
| 6.11 | No data persisted to DB — ephemeral pipeline only | BE | Confirmed: no writes |

**✅ M6 Checkpoint**: Upload → OCR → scam analysis → audio warning. No data persisted.

---

## M7 — Voice & i18n Layer (P7 · Day 3 morning)

> **Goal**: All modules speak in the user's language. TTS cached for performance.

| # | Task | Owner | Done When |
|---|---|---|---|
| 7.1 | Sarvam TTS integration: audio for all fixed UI strings × 4 languages | BE | Audio returned for all languages |
| 7.2 | TTLCache for TTS blobs (24 h TTL, maxsize 500) | BE | Second request instant |
| 7.3 | `POST /api/tts/generate` endpoint | BE | Works with cache logging |
| 7.4 | Dexie.js `tts_blobs` client cache | FE | Blobs in IndexedDB, play offline |
| 7.5 | Garden: TTS narrates avatar state + tier on every visit | FE | "Your portfolio is Tier 4 — Growing!" |
| 7.6 | Arena: shock card read-aloud on reveal | FE | Card text spoken before timer starts |
| 7.7 | Shock card translation caching (30 × 4 languages) | BE | All cards translated and cached |
| 7.8 | Sarvam STT for voice input (Coach FAB, onboarding) | BE | STT works for Indic languages |
| 7.9 | STT fallback: Sarvam → Google Cloud STT → Web Speech API | FE | Graceful degradation |
| 7.10 | Locale-aware date/number formatting | FE | ₹ formatting, date locale |

**✅ M7 Checkpoint**: App speaks all 4 languages. TTS from cache. STT with fallbacks. Tier narration works.

---

## M8 — Polish & Accessibility (P8 · Day 3)

> **Goal**: Cross-cutting quality pass. Responsive, accessible, error-handled.

### M8.1 Accessibility

| # | Task | Owner | Done When |
|---|---|---|---|
| 8.1 | ARIA live regions: shock card reveal, score update, speaker turn, avatar tier change | FE | Screen reader announces all changes |
| 8.2 | Full keyboard navigation: every element reachable via Tab | FE | Logical tab order |
| 8.3 | Web Audio spatial tones for portfolio state changes | FE | Non-visual indicators work |
| 8.4 | All FABs have explicit `aria-label` attributes | FE | Labels descriptive |
| 8.5 | `prefers-reduced-motion` respected: all keyframes disabled | FE | No animations when set |
| 8.6 | High-contrast mode via `.high-contrast` class | FE | Toggleable from settings |

### M8.2 Responsive & Error Handling

| # | Task | Owner | Done When |
|---|---|---|---|
| 8.7 | Layout verified on 360px, 768px, 1024px | FE | No overflow, no broken layouts |
| 8.8 | Loading skeletons (shimmer) on all async content | FE | Skeletons match content shape |
| 8.9 | Error boundaries + user-facing fallback messages | FE | No white-screen on API failure |
| 8.10 | 3G throttle graceful degradation | FE | Skeletons shown, no blank screens |
| 8.11 | Offline detection + "Playing offline mode" banner | FE | Banner appears when network lost |
| 8.12 | Cache hit/miss logging on all backend caches | BE | Logs show format per request |

**✅ M8 Checkpoint**: WCAG 2.1 AA compliance. Responsive. Errors handled. Offline works.

---

## M9 — Submission & Demo (P9 · Day 3 afternoon)

| # | Task | Owner | Done When |
|---|---|---|---|
| 9.1 | Production env vars in Docker Compose override | BE | App runs without local `.env` |
| 9.2 | Final DB migration applied | BE | Schema matches spec exactly |
| 9.3 | README with cold-start instructions | BOTH | `docker compose up` works cold |
| 9.4 | Pre-cache all fixed TTS strings for demo | BE | Demo audio from cache |
| 9.5 | Demo script (3 min): onboarding quiz → garden → add holding → tier change → arena → coach (both modes) → panchayat → doc verifier | BOTH | All modules covered |
| 9.6 | At least one Indic language demonstrated | BOTH | Marathi TTS plays |
| 9.7 | Coach dual-mode demonstrated: Arena + Garden | BOTH | Both contexts shown |
| 9.8 | Tamagotchi tier change demonstrated | BOTH | Add profitable holding → tier upgrade |
| 9.9 | Cache behaviour demonstrated (Arena Coach) | BOTH | Fast repeat response |
| 9.10 | Offline audio demonstrated | BOTH | Works in DevTools "Offline" |
| 9.11 | Executive summary `.docx` finalised | BOTH | v2.0 changes documented |
| 9.12 | Repo tagged `v2.0.0-hackathon` | BOTH | Tag pushed |

**✅ M9 Checkpoint**: Deployed, demo-ready, tagged. All submission artifacts complete.

---

## Risk Register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Sarvam AI rate limits during demo | Medium | High | Pre-cache all fixed strings; ElevenLabs fallback |
| Claude latency spikes | Low | Medium | TTLCache warms on first Arena coach call; loading state |
| Tesseract accuracy on low-quality scans | Medium | Medium | "Retake photo" prompt if confidence < 70% |
| IndexedDB quota exceeded on mobile | Low | Low | Evict oldest blobs when storage > 50 MB |
| Docker networking on demo machine | Low | High | Test `docker compose up` on clean machine |
| Sarvam STT fails for a language | Medium | Medium | Fallback: Sarvam → Google → Web Speech API |
| Portfolio score formula edge cases | Medium | Medium | Unit tests for score computation + tier derivation |
| Tamagotchi art assets not ready | Medium | High | Use emoji placeholders initially; swap to Lottie/SVG later |

---

## Module Responsibility Matrix

| Module | Backend APIs | Frontend Pages | Zustand Store | Dexie.js Store | External APIs |
|---|---|---|---|---|---|
| M0 Foundation | `/api/health` | — | `useUserStore` | — | — |
| M1 Onboarding | `/api/onboarding/persona`, `/api/persona/{id}` | `/onboard` | `useUserStore` | `personaProfile` | — |
| M2 Arena | `/api/arena/start`, `/phase`, `/end` | `/arena` | `useArenaStore` | `shockCards`, `arenaResults` | — |
| M3 Garden | `/api/garden/{id}`, `/holding`, `/holdings/{id}`, `/recalculate/{id}` | `/garden` | `useGardenStore` | `gardenState`, `gardenPortfolio` | — |
| M4 Coach | `/api/coach/message` (screen-aware) | Panel overlay (both screens) | `useCoachStore` | — | Claude |
| M5 Panchayat | `/api/panchayat/generate` | `/panchayat` | `usePanchayatStore` | — | Claude, ElevenLabs |
| M6 Doc Verifier | `/api/verify/document` | Panel overlay (Garden) | — | — | Claude, Tesseract.js |
| M7 Voice/i18n | `/api/tts/generate`, `/api/translations/cards` | — | — | `tts_blobs` | Sarvam AI, Google STT |
