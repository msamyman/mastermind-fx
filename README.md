# 🔮 Mastermind | 解碼大師 | 解码大师

[English](#english) · [繁體中文](#繁體中文) · [简体中文](#简体中文)

---

### English

🔗 **Live Demo:** [https://mastermind-fx.streamlit.app](https://mastermind-fx.streamlit.app)

A mystical, responsive **Mastermind** code-breaking game built with **Streamlit**. Unseal the hidden orb sequence before the stars align!

### ✨ Features
- **Two Game Modes:**
  - **Classic 4×6:** 4-orb code, 6 rainbow colors, 10 attempts.
  - **Oracle 5×8:** 5-orb code, 8 rainbow colors, 12 attempts.
- **Multilingual UI:** Instant toggle between **English (EN)**, **繁體中文 (繁)**, and **简体中文 (简)** (uses **Noto Sans SC** for CJK).
- **Interactive Controls:**
  - **Unlimited Mode (`∞`):** Toggle unlimited attempts anytime mid-game.
  - **Give Up (`⚑`):** Forfeit the round, reveal the secret sequence, and record the loss.
  - **Undo (`⟲`):** Remove the last placed orb.
  - **Reset (`↻`):** Fixed top-right button to restart the current mode immediately.
- **Progressive Hints (`TIPS`):** Click the subtle bottom-left button to reveal the secret orbs one by one.
- **Score Tracking:** Live **Score**, **Best**, **Wins**, and **Losses** counters.
- **Animated History Board:** Descending order (newest guess on top) with slide-in glow animation.
- **Fully Responsive:** Desktop side-by-side layout and mobile stacked layout (Preview & Orbs on top, History below) with zero horizontal scrolling.

### ✧ How to Read the Runes
- **Green rune:** Right orb in the **exact position**.
- **Silver rune:** Right orb, **wrong position**.
- **Dim rune:** Not present in the sealed sequence.
- Duplicate orbs *are* allowed in the secret sequence.

### 🚀 Run Locally
```bash
pip install streamlit
streamlit run app.py
```

## 📝 Disclaimer
This project is a non-commercial portfolio demo inspired by the classic board game *Mastermind*.

---



### 繁體中文

🔗 **線上試玩：** [https://mastermind-fx.streamlit.app](https://mastermind-fx.streamlit.app)

一款以 **Streamlit** 開發的奇幻風格響應式解謎遊戲，靈感源自經典桌面遊戲 *Mastermind*。在星象排列完成前，解開隱藏的寶珠密碼！

## ✨ 功能特色
- **兩種遊戲模式：**
  - **經典 4×6：** 4 顆密碼、6 種彩虹色寶珠、10 次機會。
  - **神諭 5×8：** 5 顆密碼、8 種彩虹色寶珠、12 次機會。
- **多語言介面：** 即時切換 **English (EN)**、**繁體中文 (繁)** 與 **简体中文 (简)**（中文字體採用 **Noto Sans SC**）。
- **直覺操作列：**
  - **無限次數 (`∞`)：** 遊戲中隨時切換是否開啟無限次數。
  - **認輸 (`⚑`)：** 放棄本局、揭曉正確密碼並記錄敗場。
  - **撤銷 (`⟲`)：** 移除最後一顆已選擇的寶珠。
  - **重新開始 (`↻`)：** 固定於右上角的按鈕，一鍵重開目前模式。
- **逐步提示 (`提示`)：** 點擊左下角低對比按鈕，每次依序揭曉一顆正確寶珠。
- **戰績紀錄：** 即時顯示 **分數**、**最高分**、**勝場** 與 **敗場**。
- **動態推演紀錄：** 最新猜測顯示於最上方，每次提交皆有專屬滑入光暈動畫。
- **完全響應式設計：** 桌面版左右並排；手機版自動切換為上方預覽與選珠、下方紀錄，且無水平捲動。

## ✧ 符文提示說明
- **綠色符文：** 顏色及**位置完全正確**。
- **銀色符文：** 顏色正確，但**位置不正確**。
- **暗色符文：** 隱藏密碼中不包含此顏色。
- 隱藏密碼中*可能*包含重複顏色。

## 🚀 本地執行
```bash
pip install streamlit
streamlit run app.py
```

## 📝 聲明
本專案僅作個人作品集及非商業展示用途，遊戲玩法靈感源自經典桌面遊戲 Mastermind。

---

### 简体中文

🔗 **在线试玩：** [https://mastermind-fx.streamlit.app](https://mastermind-fx.streamlit.app)

一款以 **Streamlit** 开发的奇幻风格响应式解谜游戏，灵感源自经典桌面游戏 *Mastermind*。在星象排列完成前，解开隐藏的宝珠密码！

## ✨ 功能特色
- **两种游戏模式：**
  - **经典 4×6：** 4 颗密码、6 种彩虹色宝珠、10 次机会。
  - **神谕 5×8：** 5 颗密码、8 种彩虹色宝珠、12 次机会。
- **多语言界面：** 即时切换 **English (EN)**、**繁體中文 (繁)** 与 **简体中文 (简)**（中文字体采用 **Noto Sans SC**）。
- **直觉操作栏：**
  - **无限次数 (`∞`)：** 游戏中随时切换是否开启无限次数。
  - **认输 (`⚑`)：** 放弃本局、揭晓正确密码并记录败场。
  - **撤销 (`⟲`)：** 移除最后一颗已选择的宝珠。
  - **重新开始 (`↻`)：** 固定于右上角的按钮，一键重开当前模式。
- **逐步提示 (`提示`)：** 点击左下角低对比按钮，每次依序揭晓一颗正确宝珠。
- **战绩记录：** 实时显示 **分数**、**最高分**、**胜场** 与 **败场**。
- **动态推演记录：** 最新猜测显示于最上方，每次提交均有专属滑入光晕动画。
- **完全响应式设计：** 桌面版左右并排；手机版自动切换为上方预览与选珠、下方记录，且无水平滚动。

## ✧ 符文提示说明
- **绿色符文：** 颜色及**位置完全正确**。
- **银色符文：** 颜色正确，但**位置不正确**。
- **暗色符文：** 隐藏密码中不包含此颜色。
- 隐藏密码中*可能*包含重复颜色。

## 🚀 本地运行
```bash
pip install streamlit
streamlit run app.py
```

## 📝 声明
本项目仅作个人作品集及非商业展示用途，游戏玩法灵感源自经典桌面游戏 Mastermind。

---

## 🧪 QA & Test Automation
- **Test Plan & UAT Checklist:** [docs/test-plan.md](docs/test-plan.md)
- **Defect Log (Real Bugs Caught & Fixed):** [docs/bug-reports.md](docs/bug-reports.md)
- **Automated E2E Tests:** `tests/test_mastermind.py` (Playwright + pytest)
- **CI Pipeline:** Runs automatically on every push via [GitHub Actions](.github/workflows/playwright.yml) with downloadable HTML reports.

![Playwright E2E Tests](https://github.com/msamyman/mastermind-fx/actions/workflows/playwright.yml/badge.svg)


Run locally:
```bash
pip install pytest playwright pytest-playwright
playwright install chromium
pytest tests/test_mastermind.py
```

---

## 📸 Preview
![Desktop View](docs/assets/desktop.png)
<p align="center">
  <img src="docs/assets/mobile.png" alt="Mobile View" width="400">
</p>
