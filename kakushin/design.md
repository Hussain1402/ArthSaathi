# ArthSaathi — Design System

**Version**: 2.0  
**Approach**: Vanilla CSS with custom properties. No CSS framework. Full animation control.

---

## 1. Design Philosophy

- **Dark-first**: Deep navy base. Every user feels immersed in their world, not using a banking app.
- **Glassmorphism cards**: Translucent surfaces with blur — lightweight, modern, readable.
- **Motion as meaning**: Animations are not decoration. Tier upgrade = celebration. Tier downgrade = needs attention. Every animation carries signal.
- **Tamagotchi-first**: The living avatar is the emotional anchor of the app. It must feel alive, responsive, and personal.
- **Accessible by architecture**: High-contrast mode is not a separate stylesheet — it overrides CSS variables. Reduced motion disables keyframes via `prefers-reduced-motion`. Nothing is bolted on.

---

## 2. Colour Palette

### 2.1 Base (Dark Theme)

```css
:root {
  --color-bg-base:      #0a0e1a;   /* deep navy — full-viewport background */
  --color-bg-surface:   rgba(255, 255, 255, 0.05);  /* glassmorphism card fill */
  --color-bg-surface-hover: rgba(255, 255, 255, 0.08);
  --color-border:       rgba(255, 255, 255, 0.10);
  --color-text-primary: #f0f0f0;
  --color-text-secondary: #a0a8c0;
  --color-text-muted:   #5a6080;
}
```

### 2.2 Accent Colours

```css
:root {
  --color-gold:    #F7B731;   /* streaks, wins, highlights */
  --color-emerald: #26D0CE;   /* growth bucket, positive states */
  --color-coral:   #FF6B6B;   /* risk states, warnings, Skeptic agent */
  --color-indigo:  #6C5CE7;   /* Panchayat, AI features, coach panel */
  --color-amber:   #F39C12;   /* safety bucket, mild warnings */
  --color-blue:    #3498DB;   /* rainy day bucket, info states */
}
```

### 2.3 Tamagotchi Tier Colours

```css
:root {
  --tier-1-bg: linear-gradient(180deg, #1a0e0e, #3a1a1a);  /* grey-red — critical */
  --tier-2-bg: linear-gradient(180deg, #1a1a0e, #3a2a1a);  /* brown-orange — struggling */
  --tier-3-bg: linear-gradient(180deg, #0e1a1a, #1a2a3a);  /* amber-navy — stable */
  --tier-4-bg: linear-gradient(180deg, #0e1a15, #1a3a2a);  /* blue-green — growing */
  --tier-5-bg: linear-gradient(180deg, #1a2a0e, #2a3a1a);  /* gold-green — thriving */
}
```

### 2.4 Semantic States

```css
:root {
  --state-thriving:       #26D0CE;
  --state-growing:        #2ecc71;
  --state-stable:         #F7B731;
  --state-struggling:     #F39C12;
  --state-critical:       #FF6B6B;
}
```

### 2.5 High-Contrast Override

Applied via `.high-contrast` class on `<body>` (set from `accessibility_flags`):

```css
body.high-contrast {
  --color-bg-base:      #000000;
  --color-bg-surface:   #111111;
  --color-text-primary: #ffffff;
  --color-text-secondary: #e0e0e0;
  --color-border:       #ffffff;
  --color-gold:         #FFD700;
  --color-emerald:      #00FF88;
  --color-coral:        #FF4444;
  /* All text now ≥ 4.5:1 contrast ratio */
}
```

---

## 3. Typography

```css
:root {
  --font-primary: 'Outfit', 'Noto Sans Devanagari', sans-serif;
  --font-size-xs:   12px;
  --font-size-sm:   14px;
  --font-size-base: 16px;
  --font-size-lg:   18px;
  --font-size-xl:   22px;
  --font-size-2xl:  28px;
  --font-size-3xl:  36px;
}
```

- **Outfit** handles Latin script (English, transliterated Hindi)
- **Noto Sans Devanagari** fallback covers Devanagari (Hindi, Marathi)
- Kannada text rendered by system fallback (Noto Sans Kannada pre-installed on Android)
- Font loaded via Google Fonts import in `index.html`

---

## 4. Spacing Scale

```css
:root {
  --space-1:  4px;
  --space-2:  8px;
  --space-3:  12px;
  --space-4:  16px;
  --space-5:  24px;
  --space-6:  32px;
  --space-7:  48px;
  --space-8:  64px;
}
```

---

## 5. Component Classes

### 5.1 Cards

```css
.card-glass {
  background: var(--color-bg-surface);
  border: 1px solid var(--color-border);
  border-radius: 16px;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  padding: var(--space-5);
}

.card-glass:hover {
  background: var(--color-bg-surface-hover);
  transition: background 0.2s ease;
}
```

### 5.2 Buttons

```css
.btn-primary {
  background: linear-gradient(135deg, var(--color-indigo), #8e7cf5);
  color: white;
  border: none;
  border-radius: 12px;
  padding: var(--space-3) var(--space-5);
  font-size: var(--font-size-base);
  font-weight: 600;
  cursor: pointer;
  transition: opacity 0.15s, transform 0.15s;
}

.btn-primary:hover  { opacity: 0.9; transform: translateY(-1px); }
.btn-primary:active { transform: translateY(0); }
.btn-primary:disabled { opacity: 0.4; cursor: not-allowed; transform: none; }

.btn-accent {
  background: linear-gradient(135deg, var(--color-gold), #f5a623);
  color: #0a0e1a;
  /* same shape as btn-primary */
}
```

### 5.3 Allocation Buckets

```css
.bucket-growth   { background: linear-gradient(180deg, #1a3a2a, #26D0CE22); border-color: var(--color-emerald); }
.bucket-rainy    { background: linear-gradient(180deg, #1a2a3a, #3498DB22); border-color: var(--color-blue); }
.bucket-safety   { background: linear-gradient(180deg, #3a2a1a, #F39C1222); border-color: var(--color-amber); }
```

### 5.4 Badges & Labels

```css
.badge {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 99px;
  font-size: var(--font-size-xs);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.badge-win     { background: #1a3a1a; color: var(--color-emerald); }
.badge-loss    { background: #3a1a1a; color: var(--color-coral); }
.badge-virtual { background: #1a1a3a; color: var(--color-indigo); }
```

### 5.5 Portfolio Holding Card

```css
.holding-card {
  background: var(--color-bg-surface);
  border: 1px solid var(--color-border);
  border-radius: 12px;
  padding: var(--space-4);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.holding-card .holding-value--profit { color: var(--color-emerald); }
.holding-card .holding-value--loss   { color: var(--color-coral); }
```

### 5.6 Meter / Progress Ring

```css
.meter-ring {
  /* SVG circle with stroke-dashoffset driven by portfolio_score */
  /* score 0 = full dashoffset (empty), score 100 = 0 dashoffset (full) */
  stroke: var(--color-emerald);
  stroke-linecap: round;
  transition: stroke-dashoffset 0.8s ease, stroke 0.4s ease;
}
```

---

## 6. Animation Keyframes

```css
@keyframes fadeIn       { from { opacity: 0; }                     to { opacity: 1; } }
@keyframes slideUp      { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
@keyframes pulse        { 0%,100% { transform: scale(1); }         50% { transform: scale(1.04); } }
@keyframes shake        { 0%,100% { transform: translateX(0); }    25% { transform: translateX(-4px); }  75% { transform: translateX(4px); } }
@keyframes glow         { 0%,100% { box-shadow: 0 0 8px var(--color-emerald); } 50% { box-shadow: 0 0 24px var(--color-emerald); } }
@keyframes float        { 0%,100% { transform: translateY(0); }    50% { transform: translateY(-8px); } }
@keyframes shimmer      { 0% { background-position: -200% 0; }     100% { background-position: 200% 0; } }
@keyframes cardFlip     { 0% { transform: rotateY(90deg); opacity: 0; } 100% { transform: rotateY(0); opacity: 1; } }
@keyframes confetti     { /* particle burst — driven via JS requestAnimationFrame */ }
@keyframes tierUpgrade  { 0% { transform: scale(1); filter: brightness(1); }
                          50% { transform: scale(1.15); filter: brightness(1.3); }
                          100% { transform: scale(1); filter: brightness(1); } }
@keyframes tierDowngrade { 0% { filter: saturate(1); }
                           50% { filter: saturate(0.3); }
                           100% { filter: saturate(1); } }
```

**Reduced motion**: All keyframe animations disabled when `prefers-reduced-motion: reduce` or `.reduced-motion` class is active:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
body.reduced-motion * { animation: none !important; transition: none !important; }
```

---

## 7. Tamagotchi Avatar Tiers (Visual Mapping)

> **v2.0 Change**: Replaces the 4 fixed persona skins. Users now choose a theme, and the avatar evolves through 5 tiers based on real portfolio health.

### 7.1 Vehicle Theme

| Tier | Avatar | Idle Animation | Upgrade Animation | Downgrade Animation |
|---|---|---|---|---|
| 1 — Critical | 🚲 Rusty bicycle, flat tyre | `shake` slow | — | `tierDowngrade` |
| 2 — Struggling | 🛵 Old scooter, dull paint | `pulse` slow | `tierUpgrade` | `tierDowngrade` |
| 3 — Stable | 🏍️ Clean motorcycle | idle Lottie loop | `tierUpgrade` | `tierDowngrade` |
| 4 — Growing | 🚗 Shiny sedan | `float` gentle | `tierUpgrade` + confetti | `tierDowngrade` |
| 5 — Thriving | 🏎️ Sports car, gold trim | `float` + `glow` | `tierUpgrade` + confetti burst | — |

### 7.2 Plant Theme

| Tier | Avatar | Idle Animation | Upgrade Animation | Downgrade Animation |
|---|---|---|---|---|
| 1 — Critical | 🥀 Brown wilted seedling | `shake` every 3s | — | `tierDowngrade` |
| 2 — Struggling | 🌱 Small sprout, yellow leaves | `pulse` slow | `tierUpgrade` | `tierDowngrade` |
| 3 — Stable | 🌿 Green sapling | gentle sway loop | `tierUpgrade` | `tierDowngrade` |
| 4 — Growing | 🌳 Full leafy tree | `float` gentle | `tierUpgrade` + confetti | `tierDowngrade` |
| 5 — Thriving | 🌸 Flowering tree with fruit | `float` + `glow` + petals | `tierUpgrade` + confetti burst | — |

### 7.3 Pet Theme

| Tier | Avatar | Idle Animation | Upgrade Animation | Downgrade Animation |
|---|---|---|---|---|
| 1 — Critical | 😿 Sad stray kitten, thin | `shake` slow | — | `tierDowngrade` |
| 2 — Struggling | 🐕 Skinny puppy | `pulse` slow | `tierUpgrade` | `tierDowngrade` |
| 3 — Stable | 🐕 Healthy dog | tail wag loop | `tierUpgrade` | `tierDowngrade` |
| 4 — Growing | 🐕‍🦺 Happy golden retriever | `float` + tail wag | `tierUpgrade` + confetti | `tierDowngrade` |
| 5 — Thriving | 🦁 Majestic lion, golden mane | `float` + `glow` | `tierUpgrade` + confetti burst | — |

### 7.4 Home Theme

| Tier | Avatar | Idle Animation | Upgrade Animation | Downgrade Animation |
|---|---|---|---|---|
| 1 — Critical | 🏚️ Broken shack, dark | `shake` slow | — | `tierDowngrade` |
| 2 — Struggling | ⛺ Basic tent | `pulse` slow | `tierUpgrade` | `tierDowngrade` |
| 3 — Stable | 🏠 Simple house, warm light | window glow loop | `tierUpgrade` | `tierDowngrade` |
| 4 — Growing | 🏡 Nice bungalow, garden | `float` gentle | `tierUpgrade` + confetti | `tierDowngrade` |
| 5 — Thriving | 🏰 Grand mansion, gold | `float` + `glow` | `tierUpgrade` + confetti burst | — |

Background gradient shifts with tier (applied to full-viewport):
- Tier 1 → `--tier-1-bg` (grey-red)
- Tier 2 → `--tier-2-bg` (brown-orange)
- Tier 3 → `--tier-3-bg` (amber-navy)
- Tier 4 → `--tier-4-bg` (blue-green)
- Tier 5 → `--tier-5-bg` (gold-green)

---

## 8. Responsive Breakpoints

```css
/* Mobile first */
/* 360px: base — all layouts stack vertically */
/* 768px: tablet — 2-column garden metrics */
/* 1024px: desktop — side-by-side HUD */

@media (min-width: 768px)  { /* tablet adjustments */ }
@media (min-width: 1024px) { /* desktop adjustments */ }
```

Minimum supported viewport: 360px width.

---

## 9. Screen-Specific Layouts

### Garden (`/garden`)
- Full-viewport tier-based gradient background
- Tamagotchi avatar centred, 40% viewport height
- Portfolio score ring below avatar
- Holdings list: scrollable cards with category badges and profit/loss indicators
- 3 FABs: bottom-left (document upload), bottom-centre (+add holding), bottom-right (coach)
- "Play Arena" prominent button above holdings

### Arena (`/arena`)
- Top: Live HUD bar (user value vs Shashi value + phase dots)
- Centre: Shock card (full-width card with flip animation)
- Bottom 40%: 3 bucket sliders side by side (stack to vertical on 360px)
- Persistent zero-risk banner at very top (8px height, non-interactive)
- Coach FAB bottom-right (Game Coach mode)

### Panchayat (`/panchayat`)
- Split avatars left (Skeptic) and right (Growth) at top
- Chat bubbles in centre, alternating sides
- Active speaker avatar highlighted with glow ring
- Takeaway card full-width at bottom after debate

---

## 10. Loading States

All async content uses shimmer skeleton:

```css
.skeleton {
  background: linear-gradient(90deg, #1a1e2e 25%, #252a3e 50%, #1a1e2e 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
  border-radius: 8px;
}
```

Skeletons match the exact shape of the content they replace (avatar ring, metric bars, debate bubbles, holding cards).

---

## 11. Zero-Risk Banner

Fixed at top of every Arena and Panchayat screen. Cannot be dismissed.

```css
.zero-risk-banner {
  position: fixed;
  top: 0;
  width: 100%;
  background: #1a1a3a;
  border-bottom: 1px solid var(--color-indigo);
  color: var(--color-text-secondary);
  font-size: var(--font-size-xs);
  text-align: center;
  padding: 4px 0;
  z-index: 9999;
  pointer-events: none;
}
```

Text: `🎮 All transactions are virtual. No real money used. Educational purposes only.`

---

## 12. Garden Disclaimer Banner

Fixed at bottom of Garden screen. Cannot be dismissed.

```css
.garden-disclaimer {
  position: fixed;
  bottom: 0;
  width: 100%;
  background: rgba(26, 26, 58, 0.9);
  border-top: 1px solid var(--color-border);
  color: var(--color-text-muted);
  font-size: var(--font-size-xs);
  text-align: center;
  padding: 4px 0;
  z-index: 9999;
  pointer-events: none;
}
```

Text: `📊 Self-tracking tool — not financial advice. Values are self-reported.`
