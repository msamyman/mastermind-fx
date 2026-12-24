# Defect Log — Mastermind (解碼大師)

A summary of notable UI, CSS, and state-rendering defects identified and resolved during exploratory testing and UAT.

---

### BUG-001: History Row Entry Animation Failed on 2nd Consecutive Guess
- **Severity:** Low (UI/UX) | **Status:** Fixed
- **Environment:** Desktop & Mobile (All browsers)
- **Steps to Reproduce:**
  1. Start a new game and submit guess #1 → Top row slides in with glow animation.
  2. Submit guess #2 → Top row updates with new orbs, but no animation plays.
- **Root Cause:** React/Streamlit reuses the existing DOM node for the top row when rendering in descending order. Because the CSS class (`.board-row-new`) remained identical across rerenders, the browser did not re-trigger the `@keyframes` animation.
- **Resolution:** Alternated between two identical `@keyframes` definitions (`slideInA` / `slideInB` and `popInA` / `popInB`) based on `idx % 2`, forcing the browser to replay the animation on every new submission.

---

### BUG-002: Top-Right Reset Button (`↻`) Unresponsive to Clicks
- **Severity:** High (Functional) | **Status:** Fixed
- **Environment:** Desktop & Mobile
- **Steps to Reproduce:**
  1. Click the fixed `↻` reset button in the top-right corner during an active game.
  2. Expected: Round resets immediately. Actual: Click is intercepted / nothing happens.
- **Root Cause:** Streamlit's transparent `header[data-testid="stHeader"]` overlay overlapped the fixed button's hit-box and captured pointer events.
- **Resolution:** Set `pointer-events: none` on `header[data-testid="stHeader"]`, restored `pointer-events: auto` on native header buttons, and raised `.st-key-btn_reset_top` to `z-index: 999999` with explicit `pointer-events: auto`.

---

### BUG-003: Right-Side Clipping (1–2px) on Orb Picker Emoji Buttons
- **Severity:** Low (Visual) | **Status:** Fixed
- **Environment:** Desktop & Mobile (Chromium / WebKit)
- **Steps to Reproduce:**
  1. View the orb picker row in Classic or Oracle mode.
  2. Inspect the right edge of each circular orb emoji.
- **Root Cause:** Tight button width/padding combined with default `overflow: hidden` inside Streamlit button wrappers slightly clipped the emoji glyph on the right side.
- **Resolution:** Set `overflow: visible !important` on orb button containers and `<p>` tags, increased button box size with `aspect-ratio: 1 / 1`, and added `padding: 0 2px`.

---

### BUG-004: Inconsistent Icon Shape in Oracle 5×8 Mode (Heart vs. Orb)
- **Severity:** Low (Visual) | **Status:** Fixed
- **Environment:** Oracle 5×8 Mode
- **Steps to Reproduce:**
  1. Open the sidebar and switch to **Oracle 5×8**.
  2. Observe the 7th color option in the picker row.
- **Root Cause:** The cyan slot used a heart emoji (`🩵`) while all other options used circular orb emojis, breaking visual consistency.
- **Resolution:** Replaced the palette with a black-free 8-color rainbow set using circular orb emojis exclusively, styling the Pink orb with CSS `hue-rotate`/`saturate`/`brightness` filters.

---

### BUG-005: Horizontal Overflow (`scroll-x`) on Narrow Mobile Viewports
- **Severity:** Medium (Responsive UI) | **Status:** Fixed
- **Environment:** Mobile (viewport width ≤ 768px)
- **Steps to Reproduce:**
  1. Open the app on a mobile screen in portrait orientation.
  2. Swipe left/right on the main game area.
- **Root Cause:** Fixed button widths, flex containers, and orb picker columns slightly exceeded `100vw`, causing unwanted horizontal scrolling.
- **Resolution:** Added `overflow-x: hidden !important` and `max-width: 100vw !important` to root containers (`html`, `body`, `.stApp`, `stAppViewContainer`), plus responsive media queries resizing orbs and action buttons below `768px`.
