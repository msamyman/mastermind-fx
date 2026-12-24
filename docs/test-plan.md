# QA Test Plan & UAT Checklist — Mastermind (解碼大師)

**App URL:** https://mastermind-fx.streamlit.app  
**Scope:** Functional, UI/UX, Localization (EN / TC / SC), State Management, and Responsive Layout.  
**Test Environment:** Desktop (macOS Chrome/Safari) & Mobile (iOS Safari, viewport ≤ 768px).

---

## 1. Test Objectives
- Verify core game logic (secret code generation, exact/partial rune scoring, duplicate handling).
- Confirm all controls work reliably across both **Classic (4×6)** and **Oracle (5×8)** modes.
- Ensure seamless **EN / 繁體中文 / 简体中文** switching without font fallback or layout breakage.
- Validate zero horizontal scrolling (`overflow-x`) and clean layout stacking on mobile viewports.

---

## 2. UAT Checklist

### Core Gameplay & Scoring
- [ ] **Exact match (Green rune):** Placing the right orb in the exact position increments the green rune count.
- [ ] **Partial match (Silver rune):** Placing the right orb in the wrong position increments the silver rune count without double-counting duplicates.
- [ ] **Duplicate handling:** Secret code can contain duplicate colors; feedback accurately accounts for them.
- [ ] **Win condition:** Guessing all positions correctly triggers the Win banner, balloons animation, increments `Wins`, and updates `Score` and `Best`.
- [ ] **Loss condition (Attempts exhausted):** Reaching max attempts (10 Classic / 12 Oracle) triggers the Game Over banner, reveals the secret sequence, increments `Losses`, and sets `Score` to `0`.

### Game Modes & Controls
- [ ] **Mode switching:** Toggling between `Classic 4×6` and `Oracle 5×8` resets the board, updates orb count (6 vs. 8), and updates code length (4 vs. 5).
- [ ] **Unlimited Mode (`∞`):** Toggling on/off mid-game switches attempts display between `X / Y` and `X / ∞` without losing current history.
- [ ] **Undo (`⟲`):** Removes the last drafted orb; disabled when draft is empty.
- [ ] **Give Up (`⚑`):** Ends the current round, reveals the secret sequence, increments `Losses`, and disables further input.
- [ ] **Reset (`↻`):** Fixed top-right button immediately starts a fresh round in the current mode and resets `TIPS` counter.
- [ ] **Progressive Hints (`TIPS` / `提示`):** First click reveals orb #1, second click reveals orb #2, up to full code length. Disabled on Game Over.

### History Board & Animations
- [ ] **Descending order:** Newest guess always appears at the top (`#N` down to `#1`).
- [ ] **Repeat animation:** Every consecutive submission triggers the slide-in and glow animation on the top row (not just the 1st guess).
- [ ] **Visual parity:** History orbs match preview orbs in brightness, saturation, and border style.

### Localization & Responsive UI
- [ ] **Language switch (EN / 繁 / 简):** Title, rules, buttons, stats labels, and banners update immediately.
- [ ] **No horizontal scroll:** Zero `overflow-x` on both desktop and mobile viewports (≤ 768px).
- [ ] **Mobile layout stacking:** Preview tray & orb picker appear on top; History Board sits below.
- [ ] **Sidebar overlay:** Opening the left menu overlays the page without shifting or compressing the main board.
- [ ] **Icon integrity:** All 8 orb picker buttons render as proportional circles (no heart icons, no right-edge clipping).
