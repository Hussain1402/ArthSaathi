# ArthSaathi — App Flow

**Version**: 2.0

---

## 1. Route Map

```
/login          → LoginPage
/onboard        → OnboardingPage     (redirect here if no persona_profile)
/garden         → GardenPage         (home screen — real portfolio + Tamagotchi)
/arena          → ArenaPage          (simulation game)
/panchayat      → PanchayatPage      (post-round debate)
```

All routes except `/login` and `/onboard` are wrapped in `ProtectedRoute` — redirects to `/login` if no active Supabase session.

---

## 2. First-Time User Flow

```
App Load
  └─ Check Supabase session
       ├─ No session → /login
       └─ Session exists, no persona_profile → /onboard
            └─ Onboarding complete → /garden
```

### 2.1 Login (`/login`)

1. User enters phone number (Indian format)
2. Supabase Auth sends OTP via SMS
3. User enters 6-digit OTP → `OtpVerify.jsx`
4. On success: session stored in `authStore` → redirect to `/onboard` or `/garden`

---

### 2.2 Onboarding (`/onboard`) — Dynamic Persona Quiz

> **v2.0 Change**: Replaces the 3-step wizard with a comprehensive benchmark quiz that generates a unique persona profile per user.

**Step 1 — Your Income**
- "How do you earn?" — 6 options: Salary / Gig work / Business / Freelance / Farming / Mixed
- "How regular is your income?" — 4 options: Steady monthly / Variable / Seasonal / Irregular

**Step 2 — Your Goals & Habits**
- "What are you saving for?" — Multi-select: Emergency fund / Retirement / Education / Home / Wedding / Wealth building / Debt repayment
- "How do you currently invest?" — 4 options: I don't invest / Occasionally / Regular SIP / Active trading
- "How comfortable are you with market ups and downs?" — 3 options: Play it safe / Balanced / Go for growth

**Step 3 — Financial Knowledge Check**
- Checklist of 10 financial topics: "Which of these do you know about?"
- Topics: SIP, Mutual Funds, Insurance, FD, Stocks, Bonds, PPF, NPS, Crypto, Tax Saving
- Score: count of checked items (0–10)
- Optional: "Speak your name" button → Sarvam STT → fills name field

**Step 4 — Your Language & Avatar**
- Language options: English / Hindi / Marathi / Kannada
- Tapping a language plays a 2-second Sarvam TTS audio preview
- Tamagotchi theme selection: Vehicle 🚗 / Plant 🌳 / Pet 🐕 / Home 🏠
- Each theme shows a preview of all 5 tiers with animation

**Step 5 — Accessibility Needs**
- Toggle switches: Screen Reader mode / High Contrast / Reduced Motion
- These set `accessibility_flags` in `persona_profile`

**Completion**
- `POST /api/onboarding/persona` → saves `persona_profile` to Supabase
- Backend computes initial `garden_state` with default values
- Animated transition → `/garden`

---

## 3. Garden Flow (`/garden`) — Real Portfolio Dashboard

> **v2.0 Change**: Garden now tracks real-life investments via a Tamagotchi avatar. Completely separate from Arena.

```
GardenPage load
  └─ GET /api/garden/{user_id}
       └─ Returns {garden_state, holdings[], persona_profile}
            └─ Compute avatar_tier from portfolio_score
                 └─ Render Tamagotchi avatar + portfolio cards
                      └─ Sarvam TTS narrates state in user's language (auto-play)
```

**Tamagotchi Avatar Display**:
- Avatar occupies 40% of viewport, centred
- Theme-specific artwork per tier (vehicle/plant/pet/home)
- Tier upgrades → celebration animation (confetti + glow)
- Tier downgrades → gentle "needs attention" animation (pulse + amber tint)
- Background gradient shifts: Tier 1 = grey-red, Tier 3 = amber-navy, Tier 5 = gold-green

**Interactions available**:

| Action | Trigger | Destination |
|---|---|---|
| Add investment | "+" FAB bottom-centre | Add Holding slide-up panel |
| Edit holding | Tap any holding card | Edit Holding slide-up panel |
| Start Arena | "Play Arena" button | `/arena` |
| Upload document | FAB bottom-left | Document Verifier slide-up panel |
| Ask coach | FAB bottom-right (mic/text) | Coach panel slide-up (Garden mode) |
| View arena history | Tap "Arena Rounds" section | Round list → Panchayat replay |

**Add Holding Panel**:
- Fields: Asset name, Category (dropdown), Amount invested (₹), Current value (₹), Notes (optional)
- "Save" → `POST /api/garden/holding` → recalculates portfolio score → updates avatar tier
- Simple, non-intimidating UI — no jargon

**Coach FAB on Garden** (Portfolio Advisor mode):
- Context passed: `{screen: "garden", persona_profile, portfolio_score, avatar_tier, holdings_summary, idle_cash_pct, goals}`
- Focus: "Why is my avatar declining?", "How do I diversify?", "What is an SIP?"
- Response played back via Sarvam TTS
- **Never cached** — freeform queries always hit Claude

---

## 4. Arena Flow (`/arena`) — Simulation Game

> **Unchanged core flow, but now explicitly isolated from Garden portfolio.**

### 4.1 Match Lobby
- Profile-themed intro card shown (based on persona quiz results, not fixed persona)
- Virtual purse displayed: ₹25,000
- "Start Duel" button → `POST /arena/start` → returns `{round_id, shock_cards[5]}`
- Banner: "🎮 This is a simulation. Arena results do not affect your Garden portfolio."

### 4.2 Phase Loop (5 phases)

```
For each phase (1 → 5):
  1. Shock card revealed (flip animation)
  2. Sarvam TTS reads shock card aloud
  3. 60-second timer starts
  4. User drags/slides tokens into 3 buckets (Growth / Rainy Day / Safety)
  5. Total = 100% → "Confirm" button enables
  6. User confirms OR timer expires (last valid allocation used)
  7. POST /arena/phase → returns {phase_result, shashi_allocation, user_value, shashi_value}
  8. Live HUD updates with new values
  9. Phase summary shown (3 seconds) → next phase
```

**Coach FAB during Arena** (Game Coach mode):
- Context includes current shock card, phase number, current allocation, income type
- Cached if identical context fingerprint seen before (TTLCache)
- Focus: "What does this shock card mean?", "Should I put more in safety?"

### 4.3 Round End

```
POST /arena/end
  └─ Returns {round_summary, arena_stats_update}
       └─ Round end screen: animated value reveal
            ├─ Win → confetti + win message
            └─ Loss → encouraging message + "what went wrong" tip
                 └─ Both: "View Analysis" → /panchayat
                          "Play Again" → restart arena
                          "Back to Garden" → /garden
```

**Note**: Arena results do NOT update garden_state or Tamagotchi avatar. They are stored in `arena_results` only.

---

## 5. Document Verifier Flow

Accessible from Garden FAB. Slide-up panel overlays current screen.

```
User taps upload FAB
  └─ File picker opens (image only)
       └─ Tesseract.js OCR runs client-side → extracted text
            └─ POST /verify/document {text, persona_profile, language}
                 └─ Backend: rule keyword scan
                      ├─ Not flagged → "Document looks clean" message
                      └─ Flagged → Claude explains red flags (≤ 3 sentences)
                           └─ Sarvam TTS generates audio warning → auto-plays
                                └─ Red warning banner + per-flag breakdown shown
```

---

## 6. Financial Panchayat Flow (`/panchayat`)

### 6.1 Auto-trigger after Arena round

```
Round end → "View Analysis" tapped
  └─ POST /panchayat/generate {round_summary, persona_profile, language}
       ├─ Cache check: round_summary hash → hit → return cached script
       └─ Miss → generate 4-exchange debate (8 Claude calls)
            └─ Debate complexity adapted to fin_education_score
                 └─ Returns {exchanges[], takeaway_bullets[], audio_segments[]}
                      └─ PanchayatPage renders debate
```

### 6.2 Debate Playback

```
Audio auto-plays exchange 1 (Skeptic)
  └─ Speaker bubble highlighted, typewriter text reveal
       └─ Exchange 1 ends → Exchange 2 (Growth Agent) auto-plays
            └─ ... continues through 8 exchanges
                 └─ Takeaway card animates in (3 bullets)
                      ├─ "Share" → Web Share API
                      └─ "Save" → download as image
```

Speed controls (1×, 1.5×, 2×) available throughout. Play/pause at any point.

### 6.3 Replay from Garden

- Tap "Arena Rounds" section on Garden → list of last 5 rounds
- Tap any round → `/panchayat?round_id=xxx` → serves cached debate script if available, regenerates if not

---

## 7. Coach Mode Summary

| Context | Screen | Mode Name | What Coach Does | Cached? |
|---|---|---|---|---|
| Arena — during gameplay | `/arena` | Game Coach | Explains shock cards, allocation strategies, Shashi's reasoning | Yes (fingerprint TTLCache) |
| Garden — portfolio view | `/garden` | Portfolio Advisor | Answers portfolio questions, explains concepts, suggests strategies | No (always Claude) |

Both modes:
- Same FAB UI (mic + text)
- Same slide-up panel
- Same TTS audio playback
- Different system prompts and context payloads

---

## 8. Accessibility Flow

When `accessibility_flags.screen_reader = true` OR `prefers-reduced-motion` detected:

- All animations replaced with instant state transitions
- ARIA live regions announce: shock card reveal, score update, speaker turn, avatar tier change
- Tab key navigates entire app in logical order
- Web Audio spatial tones play on portfolio state changes (no visual-only indicators)
- High-contrast CSS class active: backgrounds darken, text brightens to ≥ 4.5:1 ratio
- All FABs have explicit `aria-label` attributes
- Tamagotchi tier changes: "Your avatar upgraded to Tier 4 — Growing! Your portfolio is healthy."

---

## 9. Offline Flow

```
Network lost detected (service worker)
  └─ Garden: served from Dexie.js gardenState + gardenPortfolio cache (view-only)
       └─ New holdings queued in gardenPortfolio with synced=false
  └─ Arena: shock cards served from shockCards IndexedDB store (50 pre-fetched)
       └─ Arena results written to arenaResults IndexedDB queue
  └─ Coach FAB: cached tips served (Arena only); freeform queries show "offline" message
  └─ Panchayat: last 5 rounds served from cache; new generation unavailable

Network restored
  └─ Workbox background sync: uploads queued arena_results + garden holdings in order
  └─ Garden state updated from fresh Supabase pull
  └─ Cache refreshes in background (stale-while-revalidate)
```

---

## 10. Error States

| Error | User-Facing Message | Recovery |
|---|---|---|
| Claude API timeout | "Coach is thinking... try again" | Retry button |
| Sarvam TTS failure | Silent — text shown only | Auto-fallback to text |
| Sarvam STT failure | "Couldn't hear that — try typing" | Text input shown |
| Google STT fallback | Transparent to user | Auto-switch |
| Supabase unreachable | "Playing offline mode" | Serve from IndexedDB |
| Document too large | "Please upload an image under 5MB" | Re-upload prompt |
| OCR returns empty | "Couldn't read the document — try a clearer image" | Re-upload prompt |
| Portfolio score computation error | "Couldn't update your avatar — try again" | Retry button |
