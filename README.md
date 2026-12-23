# 🧠 Mastermind FX

An interactive, animated **Mastermind** code-breaking web game built with **Python**, **Streamlit**, and custom **CSS keyframe animations**.

🔗 **Live Demo:** [https://mastermind-fx.streamlit.app](https://mastermind-fx.streamlit.app)

## ✨ Features
- **Custom CSS Animations:** Glowing neon title, staggered peg pop-in effects, slide-in history cards, and win/loss banners.
- **Two Difficulty Modes:**
  - *Classic:* 4 pegs, 6 colors, 10 attempts
  - *Pro:* 5 pegs, 8 colors, 12 attempts
- **Smart Scoring Logic:** Accurately evaluates exact matches (🔴) and partial matches (⚪), including duplicate colors.
- **Responsive Dark UI:** Clean, card-based layout designed for both desktop and mobile screens.

## 🛠️ Tech Stack
- **Language:** Python
- **Framework:** Streamlit
- **Styling & Animation:** Custom HTML / CSS injected via Streamlit
- **Deployment:** Streamlit Community Cloud

## 🚀 Run Locally
```bash
git clone [https://github.com/msamyman/mastermind-fx.git](https://github.com/msamyman/mastermind-fx.git)
cd mastermind-fx
pip install -r requirements.txt
streamlit run app.py
