# ArthSaathi — Product Requirements Document

**Version**: 2.0  
**Event**: KakushIN Hackathon — Nomura 100 Years  
**Status**: Locked for build

---

## 1. Problem Statement

Over 900 million Indians lack meaningful access to financial literacy. Existing tools fail three groups hardest: gig workers with irregular income, seasonal farmers with cash-flow cycles, and persons with disabilities who face inaccessible interfaces. The gap is not information — it is contextual, language-aware, trust-building engagement that converts passive knowledge into active financial behaviour.

---

## 2. Product Vision

ArthSaathi is an agentic AI-powered Progressive Web App that teaches financial decision-making through simulation and debate — not passive reading. Users learn by doing: they allocate virtual money, face realistic Indian-market shocks, get coached in their own language, and receive a structured post-game analysis. Alongside the simulation, users track their real-life investments through a Tamagotchi-style living avatar that grows or decays with their actual portfolio health. The product is built for low-literacy, low-bandwidth, multilingual India first.

---

## 3. Dynamic Persona System

> **Change from v1.0**: The four fixed personas (Priya, Rajesh, Kisan, Divya) are replaced by a dynamic persona system. Each user gets a unique profile generated from a benchmark quiz at onboarding.

### 3.1 Benchmark Quiz Dimensions

| Dimension | Question Area | Possible Values |
|---|---|---|
| **Income Type** | How do you earn? | `salary` · `gig` · `business` · `freelance` · `farming` · `mixed` |
| **Income Consistency** | How regular is your income? | `steady_monthly` · `variable` · `seasonal` · `irregular` |
| **Future Goals** | What are you saving for? (multi-select) | `emergency_fund` · `retirement` · `education` · `home_purchase` · `wedding` · `wealth_building` · `debt_repayment` |
| **Investment Habits** | How do you currently invest? | `none` · `occasional` · `regular_sip` · `active_trading` |
| **Financial Education Level** | Familiarity with topics (checklist) | Topics: SIP, mutual funds, insurance, FD, stocks, bonds, PPF, NPS, crypto, tax-saving — scored 0–10 |
| **Risk Appetite** | Comfort with market volatility | `conservative` · `moderate` · `aggressive` |
| **Language** | Preferred language | `english` · `hindi` · `marathi` · `kannada` |
| **Accessibility** | Accessibility needs | `screen_reader` · `high_contrast` · `reduced_motion` (toggles) |

### 3.2 Derived Persona Profile

The quiz produces a `persona_profile` object that drives the entire experience:

```json
{
  "income_type": "gig",
  "income_consistency": "irregular",
  "future_goals": ["emergency_fund", "wealth_building"],
  "investment_habits": "occasional",
  "fin_education_score": 3,
  "fin_education_topics": ["fd", "insurance"],
  "risk_appetite": "moderate",
  "language": "hindi",
  "accessibility_flags": {"screen_reader": false, "high_contrast": false, "reduced_motion": false}
}
```

### 3.3 How Persona Drives the Experience

| Feature | What Persona Influences |
|---|---|
| **Coach tone & metaphors** | Income type drives metaphor set: delivery/gig metaphors for gig workers, harvest/crop for farmers, household budget for salary earners, business P&L for entrepreneurs |
| **Arena difficulty** | `fin_education_score` + `investment_habits` determine starting difficulty tier |
| **Shock card relevance** | Cards tagged with `persona_relevance` are weighted toward the user's income type and goals |
| **Garden Tamagotchi theme** | User picks from theme options (vehicle, plant, pet, home) — but coaching metaphors adapt to their profile |
| **Panchayat language level** | `fin_education_score` controls jargon level in debate scripts |
| **Coach guardrails** | Risk appetite adjusts how aggressively Coach explains growth vs safety concepts |

### 3.4 Example Persona Archetypes (for reference, not hard-coded)

These are example profiles the quiz might produce — not fixed selections:

| Archetype | Income | Goals | Education | Coach Style |
|---|---|---|---|---|
| Young gig worker | `gig` / `irregular` | Emergency fund, wealth building | Score 2 | Simple metaphors, emphasise savings-first |
| Salaried professional | `salary` / `steady_monthly` | Retirement, tax-saving | Score 7 | Technical terms OK, SIP/MF-focused |
| Seasonal farmer | `farming` / `seasonal` | Crop insurance, education | Score 1 | Harvest analogies, seasonal cash-flow focus |
| Small business owner | `business` / `variable` | Debt repayment, wealth building | Score 5 | Business P&L metaphors, reinvestment focus |
| Student / early career | `salary` / `steady_monthly` | Education, emergency fund | Score 3 | Basics-first, gamified learning tone |

---

## 4. Core Modules & Requirements

### 4.1 The Garden (Real Portfolio Dashboard + Tamagotchi)

**Purpose**: A living dashboard where users track their **real-life investments** through a Tamagotchi avatar that visually evolves based on actual portfolio health. This is the user's personal financial home — completely separate from the Arena simulation.

**Requirements**:

#### 4.1.1 Real Portfolio Tracking
- Users manually log real investments: asset name, category (equity/MF/FD/insurance/gold/PPF/other), amount invested, current value, date added
- Portfolio health score (0–100) computed from: diversification ratio, idle cash percentage, goal alignment, and investment consistency
- Metrics displayed as visual bars, not raw numbers
- Streak counter for consecutive days/weeks of portfolio updates
- Voice narration of portfolio state in user's language via Sarvam AI TTS on every visit
- **No real financial account linking** — all data is user-entered and self-reported
- Clear disclaimer: "This is a self-tracking tool, not financial advice. Values are self-reported."

#### 4.1.2 Tamagotchi Avatar System
- Users choose a **Tamagotchi theme** during onboarding: Vehicle, Plant, Pet, or Home
- Avatar has **5 evolution tiers** driven by portfolio health score:

| Tier | Score Range | Vehicle Theme | Plant Theme | Pet Theme | Home Theme |
|---|---|---|---|---|---|
| Tier 1 (Critical) | 0–20 | 🚲 Rusty bicycle | 🥀 Wilted seedling | 😿 Sad stray kitten | 🏚️ Broken shack |
| Tier 2 (Struggling) | 21–40 | 🛵 Old scooter | 🌱 Small sprout | 🐕 Skinny puppy | ⛺ Basic tent |
| Tier 3 (Stable) | 41–60 | 🏍️ Motorcycle | 🌿 Growing sapling | 🐕 Healthy dog | 🏠 Simple house |
| Tier 4 (Growing) | 61–80 | 🚗 Sedan car | 🌳 Full tree | 🐕‍🦺 Happy golden dog | 🏡 Nice bungalow |
| Tier 5 (Thriving) | 81–100 | 🏎️ Sports car | 🌸 Flowering tree with fruit | 🦁 Majestic lion | 🏰 Grand mansion |

- **Evolution is bidirectional**: portfolio losses cause the avatar to **decay** (downgrade tiers), profits cause it to **grow** (upgrade tiers)
- Tier changes are animated: upgrades show a celebration animation, downgrades show a gentle "needs attention" animation
- Avatar always visible on the Garden home screen, taking 40% of the viewport
- Background gradient shifts with tier: Tier 1 → grey/red, Tier 3 → amber, Tier 5 → gold/green
- Each theme has unique idle animations per tier (Lottie or CSS keyframes)

#### 4.1.3 Garden Data Isolation
- Garden portfolio data is stored in `garden_portfolio` table — completely separate from `arena_results`
- Garden Zustand store (`useGardenStore`) has no shared state with Arena store
- Arena wins/losses do NOT affect the Garden Tamagotchi — only real portfolio entries do
- Document upload FAB always visible — entry point to the Document Verifier

---

### 4.2 The Arena (Simulation Game)

**Purpose**: 5-phase portfolio duel where the user allocates a virtual ₹25,000 against Smart Shashi across realistic Indian-market shock events. **Purely educational simulation — no connection to real portfolio.**

**Requirements**:
- Starting purse: ₹25,000 virtual
- 3 allocation buckets: Growth Seed (Equities/MF), Rainy Day Bucket (Liquid/FD), Safety Shield (Insurance/Debt)
- Total allocation must equal 100% before confirmation is enabled
- 60-second phase timer per allocation decision
- 5 shock cards drawn randomly per round from seeded dataset (30 cards across 4 categories: market, personal, policy, natural)
- Shock card selection weighted by user's `persona_profile.income_type` and `future_goals` — personally relevant shocks appear more often
- Shock card revealed before allocation; read aloud via Sarvam TTS
- Smart Shashi: rule-based heuristic opponent, base allocation 40/35/25 (growth/rainy/safety), adjusts on shock category and user lead
- Difficulty scales dynamically: starting tier set by `fin_education_score` + `investment_habits`; improves as user wins
- Live HUD: split-screen value comparison, animated counters, risk meter, phase indicator
- Zero-risk banner persistent throughout: "All transactions are virtual. Educational purposes only."
- Round end: animated value reveal, win/loss state, link to Panchayat analysis
- Arena results stored in `arena_results` table — never affects `garden_portfolio` or Tamagotchi avatar

---

### 4.3 Coach's Timeout (Dual-Mode AI Coaching)

**Purpose**: Real-time Claude-powered coaching available in **both Arena and Garden modes**, with distinct coaching behaviours per context.

**Requirements**:

#### 4.3.1 Common (Both Modes)
- Floating FAB (mic + text) always visible on Arena and Garden screens
- Accepts voice input (Sarvam STT) or typed text
- Response max 200 tokens, 2 sentences
- Response delivered as audio via Sarvam TTS in user's language
- Persona-driven system prompts: metaphors and language complexity adapted to `persona_profile`
- Guardrail suffix on every prompt: no specific stock/fund recommendations, no guaranteed returns language
- Conversation history stored in `coach_history` for within-session context continuity

#### 4.3.2 Arena Mode — "Game Coach"
- Context passed: `{screen: "arena", persona_profile, active_shock_card, phase_number, current_allocation, score_vs_shashi}`
- Focus: explaining what the current shock card means, why a particular allocation strategy might work, real-world analogies for the scenario
- Cached tips: repeated identical contexts (same shock category + phase + similar allocation) served from TTLCache
- Example prompts user might ask: "What does this shock card mean?", "Should I put more in safety?", "Why did Shashi allocate that way?"

#### 4.3.3 Garden Mode — "Portfolio Advisor"
- Context passed: `{screen: "garden", persona_profile, portfolio_score, avatar_tier, holdings_summary, idle_cash_pct, goals}`
- Focus: answering personal portfolio questions, explaining concepts, suggesting (non-specific) strategies for their goals
- Example prompts: "Why is my avatar declining?", "How do I diversify better?", "What is an SIP?", "Should I reduce idle cash?"
- No specific stock/fund names in responses — always concepts and categories
- Freeform user questions always hit Claude — never cached in Garden mode

---

### 4.4 Document Verifier (Scam Detection)

**Purpose**: Let users upload suspicious financial documents or WhatsApp screenshots and receive an instant scam verdict with explanation in their language.

**Requirements**:
- Image upload via FAB on Garden screen
- Client-side OCR via Tesseract.js — extracted text sent to backend (no raw image sent)
- Backend rule filter first: keyword scan for "guaranteed returns", "no-risk", "double your money", "crypto scheme", "100% profit"
- If flagged: Claude explains red flags in ≤ 3 sentences in user's language
- Audio warning generated via Sarvam TTS and auto-played
- Frontend: red warning banner, audio playback, per-flag breakdown
- Response: `{is_flagged, explanation, audio_url, red_flags[]}`
- No image data or OCR text stored in database — ephemeral pipeline only

---

### 4.5 Financial Panchayat (AI Debate Engine)

**Purpose**: Post-round analysis delivered as a structured debate between two Claude agents — Skeptic Conservative and Aggressive Growth — in the user's language.

**Requirements**:
- Triggered automatically after Arena round end, or on demand from round history
- 4 exchange debate (8 total turns) between two agents with distinct voice personalities
- Debate language complexity adapted to user's `fin_education_score`
- Indic languages: Sarvam TTS with distinct speaker parameters per agent
- English: ElevenLabs with two different voice IDs
- Sequential audio auto-play with active speaker highlighting
- Speed controls: 1×, 1.5×, 2×
- Takeaway card: 3 localised bullet points, shareable via Web Share API, downloadable as image
- Debate script cached per round summary hash — replaying same round skips regeneration
- Debate generated in under 15 seconds (target)

---

## 5. Accessibility Requirements

- WCAG 2.1 AA compliance across all screens
- Full keyboard navigation — every interactive element reachable via Tab
- ARIA live regions on: shock card reveals, score updates, debate speaker turns, avatar state/tier changes
- High-contrast mode: all text ≥ 4.5:1 contrast ratio
- `prefers-reduced-motion` respected — animations disabled when set
- Web Audio API spatial tones as non-visual portfolio state indicators (harmonious hum → bass rumble)
- Screen reader tested with NVDA: full flow from onboarding through Panchayat
- Tamagotchi tier changes announced via ARIA: "Your avatar upgraded to Tier 4 — Growing!"

---

## 6. Offline Requirements

| Feature | Offline Behaviour |
|---|---|
| Garden (view) | Full offline — served from Dexie.js `gardenState` cache |
| Garden (add holding) | Queued in IndexedDB — synced on reconnect |
| Arena gameplay | Full offline — uses 50 pre-fetched shock cards from `shockCards` store |
| Coach (freeform) | Unavailable — requires Claude API |
| Coach (cached tips) | Available — TTLCache hit served from IndexedDB (Arena mode only) |
| Document Verifier | Unavailable — requires OCR + Claude pipeline |
| Financial Panchayat | Replay only — last 5 rounds cached in `arenaResults` IndexedDB store |
| Auth | Session token cached — no re-login required |

Conflict resolution: Arena results queued in IndexedDB during offline play. On reconnect, Workbox background sync uploads queue in order. Last-write-wins for garden state; arena results are append-only (no conflict possible). Garden holdings are append-only (no conflict possible).

---

## 7. Responsible AI Requirements

- Zero-risk banner on all Arena and Panchayat screens (non-dismissable)
- Garden disclaimer: "Self-tracking tool — not financial advice. Values are self-reported."
- Hallucination filter (`guardrails.py`) applied to every Claude response before delivery
- Forbidden patterns: specific stocks, guaranteed returns, crypto/NFT advice, SEBI registration claims
- Deflection response on pattern match: redirect to asset balancing concept
- No PII accepted or stored: no bank account numbers, Aadhaar
- Real portfolio values are user-entered and stored — but never sent to Claude. Only summary stats (score, diversification ratio, idle %) sent as coaching context
- Claude API content safety settings at maximum
- AI transparency: onboarding screen explicitly states the coach is an AI educational guide, not a financial advisor

---

## 8. Non-Functional Requirements

- Lighthouse Performance ≥ 80, Accessibility ≥ 90
- Mobile-first responsive: 360px minimum viewport
- Panchayat debate generation ≤ 15 seconds
- API graceful degradation under 3G throttle — loading skeletons, no blank screens
- No single point of failure in voice: Sarvam AI → Google Cloud STT fallback → Browser Web Speech API
- All secrets stored server-side only — no API keys exposed to frontend

---

## 9. Out of Scope (Hackathon Build)

- Real financial account linking (Plaid, account aggregators)
- Actual investment execution
- Push notifications
- Social/community features
- Content freshness pipeline for shock cards post-launch
- Retirement or agricultural-specific planning modules (deferred)
- Gig economy envelope budgeting module (deferred)
- Live market data feeds for portfolio valuation
