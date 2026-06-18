# ArthSaathi — Lessons Learned

> Every issue encountered during the build and how it was resolved. Updated throughout the project.

---

## Legend

| Severity | Meaning |
|---|---|
| 🔴 Blocker | Stopped progress entirely until resolved |
| 🟡 Friction | Slowed progress, required workaround |
| 🟢 Gotcha | Minor surprise, noted for future reference |

---

## Lessons

### L1 — Vite create overwrite requires `--overwrite` flag
**Severity**: 🟢 Gotcha  
**Phase**: M0 — Foundation  
**Task**: #0.2  
**Issue**: Running `npx create-vite@latest ./` inside an existing directory fails without `--overwrite`. This is a newer flag (Vite 5+).  
**Resolution**: Added `--overwrite` to the command: `npx -y create-vite@latest ./ --template react --no-interactive --overwrite`. Also need `-y` for auto-confirm npx install.  
**Time Lost**: ~2 minutes.

### L2 — Arena/Garden data isolation must be enforced at schema level
**Severity**: 🟡 Friction  
**Phase**: M0 — Foundation  
**Task**: #0.7  
**Issue**: Initial instinct was to create a shared `investment_result` table for both modes. But `rules.md` strictly forbids Arena touching Garden. A shared model creates coupling risk — a future dev might join them accidentally.  
**Resolution**: Created completely separate models (`ArenaResult` vs `GardenPortfolio`) with zero FK relationships between them. Also ensured API files don't import each other's models. This makes the isolation auditable.  
**Time Lost**: 0 (caught during design, not runtime).

### L3 — Full design system CSS before components avoids rework
**Severity**: 🟢 Gotcha  
**Phase**: M0 — Foundation  
**Task**: #0.16–0.22  
**Issue**: On hackathon projects, there's temptation to style inline. But with 5 pages using the same card, button, badge patterns, inline styling creates inconsistency and bloated JSX.  
**Resolution**: Built the complete 850-line `index.css` design system first (all tokens, all components, all animations). Then every page component uses only CSS class names — zero inline styles for structural layout (only for computed values like dynamic backgrounds/font sizes).  
**Time Lost**: 0 (invested 20 min upfront, saved ~60 min in component building).

### L4 — Coach cache strategy must differ by screen
**Severity**: 🟡 Friction  
**Phase**: M4 — Coach  
**Task**: #4.6, 4.7  
**Issue**: Initial implementation cached all coach responses. But `rules.md` specifies Garden coaching must always be fresh (because it's about real portfolio state that changes). Arena tips can be cached because the same `income_type + shock_category + phase` combo always gets the same advice.  
**Resolution**: Arena cache key = `f"{income_type}:{shock_category}:{phase}"` (TTLCache 1h). Garden has an explicit `if screen == 'garden': # NEVER cache` code path with a log message. Both paths logged for auditability.  
**Time Lost**: ~5 minutes redesigning cache logic.

### L5 — Zustand stores must mirror data isolation
**Severity**: 🟢 Gotcha  
**Phase**: M2/M3  
**Task**: #2.1, 3.1  
**Issue**: A single `useGameStore` combining arena and garden state would violate the data isolation rule at the frontend level too.  
**Resolution**: Created 4 separate Zustand stores: `useUserStore`, `useGardenStore`, `useArenaStore`, `useCoachStore`. The Arena store never imports Garden store and vice versa. The Coach store bridges them via the `currentScreen` field.  
**Time Lost**: 0 (architectural decision upfront).

<!-- Template for new entries:

### L{N} — {Short title}
**Severity**: 🔴/🟡/🟢  
**Phase**: M{X} — {Module Name}  
**Task**: #{task_number}  
**Issue**: What went wrong or was unexpected.  
**Resolution**: How it was fixed.  
**Time Lost**: Approximate time spent resolving.

-->
