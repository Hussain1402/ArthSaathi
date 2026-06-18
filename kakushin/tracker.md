# Project Tracker — ArthSaathi
## Modular Build Order (Most → Least Critical)

**Version**: 2.0

> Update this file at the end of every work session.
> Status: `[ ]` Not started · `[~]` In progress · `[x]` Done · `[!]` Blocked

---

## M0 — Foundation (P0)

### M0.1 Project Scaffold
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 0.1 | Monorepo structure (`/frontend`, `/backend`, `/docs`) | BOTH | `[ ]` | |
| 0.2 | Vite + React 18 scaffold (Zustand, Dexie.js, Tesseract.js) | FE | `[ ]` | |
| 0.3 | FastAPI scaffold + `/api/health` | BE | `[ ]` | |
| 0.4 | Docker Compose (4 services) | BE | `[ ]` | |
| 0.5 | `.env.example` with all 6 keys | BE | `[ ]` | |

### M0.2 Database & Migrations
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 0.6 | PostgreSQL 15 + Alembic scaffold | BE | `[ ]` | |
| 0.7 | Create 7 core tables | BE | `[ ]` | users, persona_profile, garden_state, garden_portfolio, arena_results, shock_cards, coach_history |
| 0.8 | Seed shock_cards (30 rows + persona_relevance tags) | BE | `[ ]` | 4 categories balanced |
| 0.9 | Seed translations (30 × 4 languages) | BE | `[ ]` | |
| 0.10 | Row Level Security policies | BE | `[ ]` | |
| 0.11 | Indexes on frequent queries | BE | `[ ]` | |

### M0.3 Auth Layer
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 0.12 | Supabase Auth OTP flow | BE | `[ ]` | |
| 0.13 | JWT issue + verify middleware | BE | `[ ]` | |
| 0.14 | Zustand `useUserStore` + token persistence | FE | `[ ]` | |
| 0.15 | `ProtectedRoute` wrapper component | FE | `[ ]` | |

### M0.4 Design System (CSS)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 0.16 | CSS custom properties (colours, typography, spacing, tier gradients) | FE | `[ ]` | |
| 0.17 | `.card-glass` glassmorphism component | FE | `[ ]` | |
| 0.18 | Button variants (`.btn-primary`, `.btn-accent`) | FE | `[ ]` | |
| 0.19 | 10 animation keyframes (incl. tierUpgrade, tierDowngrade) | FE | `[ ]` | |
| 0.20 | `.high-contrast` override class | FE | `[ ]` | |
| 0.21 | Responsive breakpoints (360, 768, 1024) | FE | `[ ]` | |
| 0.22 | `.holding-card` component | FE | `[ ]` | |

---

## M1 — Onboarding (P1) — Dynamic Persona Quiz

### M1.1 Backend
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 1.1 | `POST /api/onboarding/persona` (all quiz fields) | BE | `[ ]` | |
| 1.2 | `fin_education_score` computation (count of topics) | BE | `[ ]` | |
| 1.3 | Auto-create `garden_state` row on persona save | BE | `[ ]` | |
| 1.4 | `GET /api/persona/{user_id}` endpoint | BE | `[ ]` | |

### M1.2 Frontend — 5-Step Quiz
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 1.5 | Step 1 — Income type (6) + consistency (4) | FE | `[ ]` | |
| 1.6 | Step 2 — Goals (multi) + habits (4) + risk (3) | FE | `[ ]` | |
| 1.7 | Step 3 — Financial knowledge checklist (10 topics) | FE | `[ ]` | |
| 1.8 | Step 4 — Language + Tamagotchi theme (4 with tier previews) | FE | `[ ]` | |
| 1.9 | Step 5 — Accessibility toggles | FE | `[ ]` | |
| 1.10 | Wizard navigation (back/next/complete) | FE | `[ ]` | |
| 1.11 | Redirect logic (no profile → onboard) | FE | `[ ]` | |

---

## M2 — Arena (P2) ⭐

### M2.1 Backend — Game Engine
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 2.1 | `POST /api/arena/start` (5 cards, weighted by profile) | BE | `[ ]` | |
| 2.2 | `POST /api/arena/phase` (allocation + Shashi + impacts) | BE | `[ ]` | |
| 2.3 | Smart Shashi heuristic (adaptive) | BE | `[ ]` | |
| 2.4 | Dynamic difficulty (from fin_education_score) | BE | `[ ]` | |
| 2.5 | `POST /api/arena/end` (finalise, winner) | BE | `[ ]` | |
| 2.6 | Arena/Garden data isolation confirmed | BE | `[ ]` | Never touches garden tables |

### M2.2 Frontend — Game UI
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 2.7 | Match lobby (profile intro + purse + start) | FE | `[ ]` | |
| 2.8 | Isolation banner ("simulation only") | FE | `[ ]` | |
| 2.9 | Shock card flip animation | FE | `[ ]` | |
| 2.10 | 3-bucket allocation UI | FE | `[ ]` | Total = 100% enforced |
| 2.11 | 60-second phase timer | FE | `[ ]` | |
| 2.12 | Live HUD (values, phase dots, risk meter) | FE | `[ ]` | |
| 2.13 | Round end (animated reveal + confetti/tip) | FE | `[ ]` | |
| 2.14 | Navigation (Analysis / Play Again / Garden) | FE | `[ ]` | |
| 2.15 | Zero-risk banner | FE | `[ ]` | |
| 2.16 | `useArenaStore` (separate from Garden) | FE | `[ ]` | |

### M2.3 Offline Arena
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 2.17 | Pre-fetch 50 shock cards to Dexie.js | FE | `[ ]` | |
| 2.18 | Queue offline results in Dexie.js | FE | `[ ]` | |
| 2.19 | Workbox background sync | FE | `[ ]` | |

---

## M3 — Garden (P3) 🌱 Real Portfolio + Tamagotchi

### M3.1 Backend — Portfolio Engine
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 3.1 | `POST /api/garden/holding` (add) | BE | `[ ]` | |
| 3.2 | `PUT /api/garden/holding/{id}` (update) | BE | `[ ]` | |
| 3.3 | `DELETE /api/garden/holding/{id}` (deactivate) | BE | `[ ]` | |
| 3.4 | `GET /api/garden/holdings/{user_id}` (list) | BE | `[ ]` | |
| 3.5 | `POST /api/garden/recalculate/{user_id}` (score formula) | BE | `[ ]` | div(30) + idle(25) + goals(25) + consistency(20) |
| 3.6 | Avatar tier derivation (score → tier 1–5) | BE | `[ ]` | |
| 3.7 | `GET /api/garden/{user_id}` (full state) | BE | `[ ]` | Never cached |

### M3.2 Frontend — Tamagotchi Dashboard
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 3.8 | Tamagotchi avatar (4 themes × 5 tiers) | FE | `[ ]` | |
| 3.9 | Tier-specific idle animations | FE | `[ ]` | |
| 3.10 | Tier upgrade animation (confetti + scale) | FE | `[ ]` | |
| 3.11 | Tier downgrade animation (desaturate + pulse) | FE | `[ ]` | |
| 3.12 | Background gradient per tier | FE | `[ ]` | |
| 3.13 | Portfolio score ring (SVG) | FE | `[ ]` | |
| 3.14 | Holdings list (cards with profit/loss) | FE | `[ ]` | |
| 3.15 | "Add Holding" slide-up panel | FE | `[ ]` | |
| 3.16 | Edit/delete holding flow | FE | `[ ]` | |
| 3.17 | 3 FABs (upload, add, coach) | FE | `[ ]` | |
| 3.18 | "Play Arena" button | FE | `[ ]` | |
| 3.19 | Arena rounds history section | FE | `[ ]` | |
| 3.20 | Garden disclaimer banner | FE | `[ ]` | |
| 3.21 | `useGardenStore` (always fresh) | FE | `[ ]` | |

---

## M4 — Coach's Timeout (P4) — Dual Mode

### M4.1 Backend — Dual Coach Engine
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 4.1 | `POST /api/coach/message` (screen-aware routing) | BE | `[ ]` | |
| 4.2 | Arena system prompt (game context) | BE | `[ ]` | |
| 4.3 | Garden system prompt (portfolio context) | BE | `[ ]` | |
| 4.4 | Persona-driven metaphor set (from income_type) | BE | `[ ]` | |
| 4.5 | Guardrails (no stocks, no guarantees) | BE | `[ ]` | |
| 4.6 | Arena fingerprint TTLCache (1h) | BE | `[ ]` | |
| 4.7 | Garden mode: never cached | BE | `[ ]` | |
| 4.8 | `coach_history` with screen field | BE | `[ ]` | |
| 4.9 | Response complexity from fin_education_score | BE | `[ ]` | |

### M4.2 Frontend — Coach Panel
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 4.10 | FAB on both Arena + Garden | FE | `[ ]` | |
| 4.11 | Coach slide-up panel with chat thread | FE | `[ ]` | |
| 4.12 | Auto-detect screen context | FE | `[ ]` | |
| 4.13 | Mode indicator ("🎮 Game Coach" / "📊 Portfolio Advisor") | FE | `[ ]` | |
| 4.14 | Voice input (STT + fallbacks) | FE | `[ ]` | |
| 4.15 | Loading state ("Coach is thinking...") | FE | `[ ]` | |
| 4.16 | Suggested prompts per mode | FE | `[ ]` | |

---

## M5 — Financial Panchayat (P5)

### M5.1 Backend
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 5.1 | `POST /api/panchayat/generate` (complexity from fin_ed_score) | BE | `[ ]` | |
| 5.2 | Round summary hash (MD5) | BE | `[ ]` | |
| 5.3 | TTLCache for debate scripts (6h) | BE | `[ ]` | |
| 5.4 | Takeaway bullets in cached object | BE | `[ ]` | |
| 5.5 | TTS per speaker (ElevenLabs / Sarvam) | BE | `[ ]` | |

### M5.2 Frontend
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 5.6 | Debate UI — alternating bubbles | FE | `[ ]` | |
| 5.7 | Active speaker glow ring | FE | `[ ]` | |
| 5.8 | Sequential audio + typewriter text | FE | `[ ]` | |
| 5.9 | Speed controls (1×, 1.5×, 2×) | FE | `[ ]` | |
| 5.10 | Play/pause toggle | FE | `[ ]` | |
| 5.11 | Takeaway card (3 bullets, animated) | FE | `[ ]` | |
| 5.12 | Share + Save | FE | `[ ]` | |
| 5.13 | Replay from Garden via round_id | FE | `[ ]` | |

---

## M6 — Document Verifier (P6)

| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 6.1 | File upload UI (FAB, slide-up) | FE | `[ ]` | |
| 6.2 | Tesseract.js client-side OCR | FE | `[ ]` | |
| 6.3 | Confidence check (< 70% → retake) | FE | `[ ]` | |
| 6.4 | `POST /api/verify/document` | BE | `[ ]` | |
| 6.5 | Rule-based keyword scan | BE | `[ ]` | |
| 6.6 | Claude red flag explanation | BE | `[ ]` | Adapted to fin_education_score |
| 6.7 | Structured response format | BE | `[ ]` | |
| 6.8 | Sarvam TTS audio warning | BE | `[ ]` | |
| 6.9 | Warning UI (banner + audio + flags) | FE | `[ ]` | |
| 6.10 | Clean state message | FE | `[ ]` | |
| 6.11 | No data persisted (ephemeral) | BE | `[ ]` | |

---

## M7 — Voice & i18n (P7)

| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 7.1 | Sarvam TTS integration (4 languages) | BE | `[ ]` | |
| 7.2 | TTLCache for TTS blobs (24h) | BE | `[ ]` | |
| 7.3 | `POST /api/tts/generate` | BE | `[ ]` | |
| 7.4 | Dexie.js `tts_blobs` client cache | FE | `[ ]` | |
| 7.5 | Garden: TTS narrates tier + state | FE | `[ ]` | "Your portfolio is Tier 4 — Growing!" |
| 7.6 | Arena: shock card read-aloud | FE | `[ ]` | |
| 7.7 | Shock card translation caching (30 × 4) | BE | `[ ]` | |
| 7.8 | Sarvam STT for voice input | BE | `[ ]` | |
| 7.9 | STT fallback chain | FE | `[ ]` | Sarvam → Google → Web Speech |
| 7.10 | Locale-aware date/number formatting | FE | `[ ]` | |

---

## M8 — Polish & Accessibility (P8)

### M8.1 Accessibility
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 8.1 | ARIA live regions (all state changes + tier changes) | FE | `[ ]` | |
| 8.2 | Full keyboard navigation | FE | `[ ]` | |
| 8.3 | Web Audio spatial tones | FE | `[ ]` | |
| 8.4 | FAB aria-labels | FE | `[ ]` | |
| 8.5 | `prefers-reduced-motion` respected | FE | `[ ]` | |
| 8.6 | High-contrast mode toggle | FE | `[ ]` | |

### M8.2 Responsive & Error Handling
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 8.7 | Layout verified (360, 768, 1024) | FE | `[ ]` | |
| 8.8 | Loading skeletons (shimmer) | FE | `[ ]` | |
| 8.9 | Error boundaries + fallbacks | FE | `[ ]` | |
| 8.10 | 3G throttle degradation | FE | `[ ]` | |
| 8.11 | Offline detection + banner | FE | `[ ]` | |
| 8.12 | Cache hit/miss logging | BE | `[ ]` | |

---

## M9 — Submission & Demo (P9)

| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 9.1 | Production env vars | BE | `[ ]` | |
| 9.2 | Final DB migration | BE | `[ ]` | |
| 9.3 | README (cold-start) | BOTH | `[ ]` | |
| 9.4 | Pre-cache TTS for demo | BE | `[ ]` | |
| 9.5 | Demo script (3 min, all modules) | BOTH | `[ ]` | |
| 9.6 | Indic language demo (Marathi) | BOTH | `[ ]` | |
| 9.7 | Coach dual-mode demo | BOTH | `[ ]` | |
| 9.8 | Tamagotchi tier change demo | BOTH | `[ ]` | |
| 9.9 | Arena cache behaviour demo | BOTH | `[ ]` | |
| 9.10 | Offline demo | BOTH | `[ ]` | |
| 9.11 | Executive summary `.docx` | BOTH | `[ ]` | |
| 9.12 | Repo tagged `v2.0.0-hackathon` | BOTH | `[ ]` | |

---

## Blockers Log

| Date | Task # | Blocker Description | Raised By | Resolved? |
|---|---|---|---|---|
| | | | | |

---

## Daily Standup Notes

### Day 1
- **Target Modules**: M0 (Foundation) + M1 (Onboarding Quiz) + M2 (Arena start)
- **Done:**
- **In Progress:**
- **Blocked:**

### Day 2
- **Target Modules**: M2 (Arena complete) + M3 (Garden + Tamagotchi) + M4 (Coach dual-mode) + M5 (Panchayat)
- **Done:**
- **In Progress:**
- **Blocked:**

### Day 3
- **Target Modules**: M6 (Doc Verifier) + M7 (Voice) + M8 (Polish) + M9 (Submit)
- **Done:**
- **In Progress:**
- **Blocked:**

---

## Quick Stats

| Module | Priority | Total Tasks | Done | In Progress | Blocked |
|---|---|---|---|---|---|
| M0 — Foundation | P0 | 22 | 0 | 0 | 0 |
| M1 — Onboarding (Quiz) | P1 | 11 | 0 | 0 | 0 |
| M2 — Arena ⭐ | P2 | 19 | 0 | 0 | 0 |
| M3 — Garden 🌱 | P3 | 21 | 0 | 0 | 0 |
| M4 — Coach (Dual) | P4 | 16 | 0 | 0 | 0 |
| M5 — Panchayat | P5 | 13 | 0 | 0 | 0 |
| M6 — Doc Verifier | P6 | 11 | 0 | 0 | 0 |
| M7 — Voice/i18n | P7 | 10 | 0 | 0 | 0 |
| M8 — Polish | P8 | 12 | 0 | 0 | 0 |
| M9 — Submission | P9 | 12 | 0 | 0 | 0 |
| **Total** | — | **147** | **0** | **0** | **0** |
