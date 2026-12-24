import streamlit as st
import random

# 1. Page Config (Sidebar collapsed by default, opens via top-left toggle icon)
st.set_page_config(
    page_title="Mastermind",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 2. Translations (EN / TC / SC)
TEXT = {
    "EN": {
        "title": "MASTERMIND",
        "subtitle": "Unseal the hidden sequence before the stars align",
        "menu_mode": "Game Mode",
        "menu_lang": "Language",
        "unlimited_label": "∞",
        "mode_classic": "Classic 4×6",
        "mode_oracle": "Oracle 5×8",
        "how_to_play": "✧ How to read the runes",
        "rules": """
- **🟢 Green rune:** Right orb in the **exact position**.
- **⚪ Silver rune:** Right orb, **wrong position**.
- **⚫ Dim rune:** Not present in the sealed sequence.
- Duplicate orbs *are* allowed in the secret sequence.
""",
        "history_title": "✦ History Board",
        "no_history": "No sequences cast yet. Pick your orbs →",
        "attempts_left": "Attempts",
        "score_label": "Score",
        "best_label": "Best",
        "wins_label": "Wins",
        "losses_label": "Losses",
        "preview_label": "Sequence Preview",
        "submit": "✦ Cast Sequence ✦",
        "tips_btn": "TIPS",
        "loss_help": "Give Up",
        "win_msg": "✨ SEAL BROKEN in {n} tries · +{pts} pts ✨",
        "lose_msg": "🌑 GAME OVER — Secret Sequence:",
    },
    "TC": {
        "title": "解碼大師",
        "subtitle": "在星象排列完成前解開隱藏密碼",
        "menu_mode": "遊戲模式",
        "menu_lang": "語言",
        "unlimited_label": "∞",
        "mode_classic": "經典 4×6",
        "mode_oracle": "神諭 5×8",
        "how_to_play": "✧ 符文提示說明",
        "rules": """
- **🟢 綠色符文：** 顏色及**位置完全正確**。
- **⚪ 銀色符文：** 顏色正確，但**位置不正確**。
- **⚫ 暗色符文：** 隱藏密碼中不包含此顏色。
- 隱藏密碼中*可能*包含重複顏色。
""",
        "history_title": "✦ 推演紀錄",
        "no_history": "尚未提交任何組合，請點選寶珠 →",
        "attempts_left": "剩餘次數",
        "score_label": "分數",
        "best_label": "最高分",
        "wins_label": "勝場",
        "losses_label": "敗場",
        "preview_label": "組合預覽",
        "submit": "✦ 施放組合 ✦",
        "tips_btn": "提示",
        "loss_help": "認輸",
        "win_msg": "✨ 封印已解開 · {n} 次 · +{pts} 分 ✨",
        "lose_msg": "🌑 挑戰結束 — 正確密碼是：",
    },
    "SC": {
        "title": "解码大师",
        "subtitle": "在星象排列完成前解开隐藏密码",
        "menu_mode": "游戏模式",
        "menu_lang": "语言",
        "unlimited_label": "∞",
        "mode_classic": "经典 4×6",
        "mode_oracle": "神谕 5×8",
        "how_to_play": "✧ 符文提示说明",
        "rules": """
- **🟢 绿色符文：** 颜色及**位置完全正确**。
- **⚪ 银色符文：** 颜色正确，但**位置不正确**。
- **⚫ 暗色符文：** 隐藏密码中不包含此颜色。
- 隐藏密码中*可能*包含重复颜色。
""",
        "history_title": "✦ 推演记录",
        "no_history": "尚未提交任何组合，请点选宝珠 →",
        "attempts_left": "剩余次数",
        "score_label": "分数",
        "best_label": "最高分",
        "wins_label": "胜场",
        "losses_label": "败场",
        "preview_label": "组合预览",
        "submit": "✦ 施放组合 ✦",
        "tips_btn": "提示",
        "loss_help": "认输",
        "win_msg": "✨ 封印已解开 · {n} 次 · +{pts} 分 ✨",
        "lose_msg": "🌑 挑战结束 — 正确密码是：",
    },
}

LANG_LABELS = {"EN": "EN", "TC": "繁", "SC": "简"}

# 3. Rainbow Color Palette (No black, no heart icon — all circular orb emojis)
COLORS = {
    "Red":    ("#EF4444", "🔴"),
    "Orange": ("#F97316", "🟠"),
    "Yellow": ("#EAB308", "🟡"),
    "Green":  ("#22C55E", "🟢"),
    "Blue":   ("#3B82F6", "🔵"),
    "Violet": ("#A855F7", "🟣"),
    "Pink":   ("#EC4899", "🟤"),  # styled as vibrant pink orb in picker via CSS
    "Pearl":  ("#E2E8F0", "⚪"),
}

# 4. Session State Initialization
def init_stats():
    st.session_state.setdefault("best_score", 0)
    st.session_state.setdefault("last_score", 0)
    st.session_state.setdefault("wins", 0)
    st.session_state.setdefault("losses", 0)
    st.session_state.setdefault("unlimited", False)

def init_game(mode_key="classic"):
    init_stats()
    if mode_key == "classic":
        code_len, color_count, max_turns = 4, 6, 10
    else:
        code_len, color_count, max_turns = 5, 8, 12

    available_colors = list(COLORS.keys())[:color_count]
    st.session_state.mode_key = mode_key
    st.session_state.code_len = code_len
    st.session_state.available_colors = available_colors
    st.session_state.max_turns = None if st.session_state.unlimited else max_turns
    st.session_state.secret = [random.choice(available_colors) for _ in range(code_len)]
    st.session_state.history = []
    st.session_state.current_draft = []
    st.session_state.tips_revealed = 0
    st.session_state.game_over = False
    st.session_state.won = False

if "secret" not in st.session_state:
    init_game()
if "lang" not in st.session_state:
    st.session_state.lang = "EN"
if "tips_revealed" not in st.session_state:
    st.session_state.tips_revealed = 0
init_stats()

# Font family switch for TC & SC
is_cjk = st.session_state.lang in ("TC", "SC")
font_import = (
    "@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;800&display=swap');"
    if is_cjk else ""
)
body_font = "'Noto Sans SC', sans-serif" if is_cjk else "inherit"

# 5. CSS
st.markdown(f"""
<style>
    /* 1) Override Source Sans with Noto Sans SC, EXCEPT Material Icons */
    {font_import}

    html, body, .stApp, div[data-testid="stAppViewContainer"] {{
        overflow-x: hidden !important;
        max-width: 100vw !important;
    }}

    html, body, .stApp,
    .stMarkdown, .stMarkdown p, .stMarkdown li, .stMarkdown span,
    .stButton button, .stButton button p,
    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] .stMarkdown li,
    [data-testid="stSidebar"] button p {{
        font-family: {body_font} !important;
    }}

    /* Restore Material Symbols font for Streamlit icons */
    [data-testid="stIconMaterial"],
    [data-testid="stSidebarCollapseButton"] span,
    [data-testid="stExpandSidebarButton"] span,
    [data-testid="collapsedControl"] span,
    header[data-testid="stHeader"] [data-testid="stIconMaterial"] {{
        font-family: "Material Symbols Rounded" !important;
        color: #FFFFFF !important;
    }}

    /* Transparent header so left sidebar toggle icon stays clickable; hide Fork/GitHub/Menu/Footer */
    header[data-testid="stHeader"] {{
        background: transparent !important;
        pointer-events: none !important;
    }}
    header[data-testid="stHeader"] button,
    [data-testid="stExpandSidebarButton"],
    [data-testid="collapsedControl"] {{
        pointer-events: auto !important;
    }}
    [data-testid="stToolbarActions"],
    #MainMenu,
    footer {{
        display: none !important;
        visibility: hidden !important;
    }}

    /* White Menu Toggle Icons */
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stExpandSidebarButton"] button,
    [data-testid="collapsedControl"] button,
    button[kind="headerNoPadding"],
    header[data-testid="stHeader"] button {{
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }}
    [data-testid="stSidebarCollapseButton"] svg,
    [data-testid="stExpandSidebarButton"] svg,
    [data-testid="collapsedControl"] svg,
    header[data-testid="stHeader"] svg {{
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
        stroke: #FFFFFF !important;
    }}

    /* Sidebar overlays ON TOP of the page — does NOT push/scale the main content */
    section[data-testid="stSidebar"] {{
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        height: 100vh !important;
        z-index: 999999 !important;
        background: linear-gradient(180deg, #160d2d 0%, #0c0719 100%) !important;
        border-right: 1px solid rgba(192, 132, 252, 0.28);
        box-shadow: 8px 0 32px rgba(0, 0, 0, 0.7) !important;
    }}
    section[data-testid="stSidebar"][aria-expanded="false"] {{
        transform: translateX(-100%) !important;
        box-shadow: none !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown h3 {{
        color: #C084FC;
        font-size: 0.85rem;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 1.1rem;
        margin-bottom: 0.45rem;
    }}
    section[data-testid="stSidebar"] .stMarkdown:first-child h3,
    section[data-testid="stSidebar"] [data-testid="stElementContainer"]:first-child h3 {{
        margin-top: 0 !important;
        padding-top: 0 !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown ul {{
        list-style: none !important;
        padding-left: 0 !important;
        margin-left: 0 !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown li {{
        padding-left: 0 !important;
        margin-bottom: 0.35rem !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li,
    section[data-testid="stSidebar"] .stMarkdown strong,
    section[data-testid="stSidebar"] .stMarkdown em {{
        color: #FFFFFF !important;
    }}
    /* Keep sidebar Mode (2) & Language (3) buttons strictly 1 row & rounder pills */
    section[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] {{
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 6px !important;
    }}
    section[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] > div {{
        min-width: 0 !important;
        flex: 1 1 0% !important;
    }}
    section[data-testid="stSidebar"] button {{
        border-radius: 999px !important;
    }}
    section[data-testid="stSidebar"] button p {{
        font-size: 0.85rem !important;
        white-space: nowrap !important;
    }}

    /* Prevent main app container from shifting when sidebar opens */
    div[data-testid="stAppViewContainer"] > section.main,
    div[data-testid="stMain"] {{
        margin-left: 0 !important;
        width: 100% !important;
        overflow-x: hidden !important;
    }}

    /* Top-Right Reset Button (always clickable, above transparent header) */
    .st-key-btn_reset_top {{
        position: fixed !important;
        top: 0.7rem !important;
        right: 1rem !important;
        z-index: 999999 !important;
        width: 40px !important;
        pointer-events: auto !important;
    }}
    .st-key-btn_reset_top button {{
        width: 40px !important;
        height: 40px !important;
        min-height: 40px !important;
        border-radius: 50% !important;
        padding: 0 !important;
        background: rgba(255, 255, 255, 0.14) !important;
        border: 1px solid rgba(192, 132, 252, 0.5) !important;
        backdrop-filter: blur(8px) !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        pointer-events: auto !important;
        cursor: pointer !important;
        transition: all 0.25s ease !important;
    }}
    .st-key-btn_reset_top button p {{
        color: #FFFFFF !important;
        font-size: 1.35rem !important;
        margin: 0 !important;
        line-height: 1 !important;
    }}
    .st-key-btn_reset_top button:hover {{
        background: rgba(16, 185, 129, 0.28) !important;
        border-color: #10B981 !important;
        transform: rotate(90deg) !important;
    }}

    /* Animated Mystical Background */
    @keyframes bgDrift {{
        0% {{ background-position: 0% 0%; }}
        50% {{ background-position: 100% 100%; }}
        100% {{ background-position: 0% 0%; }}
    }}
    .stApp {{
        background:
            radial-gradient(circle at 20% 15%, rgba(124, 58, 237, 0.2) 0%, transparent 45%),
            radial-gradient(circle at 80% 75%, rgba(16, 185, 129, 0.12) 0%, transparent 45%),
            radial-gradient(circle at top, #1b1035 0%, #0d0918 55%, #06040b 100%);
        background-size: 160% 160%;
        animation: bgDrift 18s ease-in-out infinite;
        color: #E6DFF5;
    }}
    .block-container {{
        max-width: 1060px;
        width: 100%;
        box-sizing: border-box;
        padding-top: 1.5rem !important;
        padding-bottom: 2rem !important;
        overflow-x: hidden !important;
    }}

    /* Arcane Title Glow */
    @keyframes arcaneGlow {{
        0%   {{ text-shadow: 0 0 10px rgba(124, 58, 237, 0.55); }}
        50%  {{ text-shadow: 0 0 20px rgba(192, 132, 252, 0.75), 0 0 32px rgba(16, 185, 129, 0.35); }}
        100% {{ text-shadow: 0 0 10px rgba(124, 58, 237, 0.55); }}
    }}
    .game-title {{
        text-align: center;
        font-size: 2.5rem;
        font-weight: 800;
        letter-spacing: 4px;
        color: #F5E6FF;
        animation: arcaneGlow 4s infinite ease-in-out;
        margin: 0.1rem 0 0.15rem 0;
    }}
    .subtitle {{
        text-align: center;
        color: #B4A2D6;
        font-size: 0.9rem;
        letter-spacing: 1px;
        margin-bottom: 0.9rem;
    }}

    /* Stats Bar (4 columns: Score / Best / Wins / Losses) */
    .stats-bar {{
        width: 100%;
        box-sizing: border-box;
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 10px;
        margin: 0.4rem 0 1.2rem 0;
    }}
    .stat-card {{
        background: rgba(24, 15, 45, 0.65);
        border: 1px solid rgba(192, 132, 252, 0.2);
        border-radius: 12px;
        padding: 8px 10px;
        text-align: center;
    }}
    .stat-label {{
        font-size: 0.68rem;
        color: #A78BFA;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }}
    .stat-value {{
        font-size: 1.15rem;
        font-weight: 700;
        color: #F3E8FF;
        margin-top: 2px;
    }}

    /* History Board + Attempts on the same row */
    .history-header-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        width: 100%;
        margin-bottom: 0.6rem;
    }}
    .section-heading {{
        font-size: 0.8rem;
        letter-spacing: 2px;
        color: #C084FC;
        text-transform: uppercase;
        margin: 0;
    }}
    .attempts-badge {{
        font-size: 0.82rem;
        color: #E6DFF5;
        font-weight: 600;
        letter-spacing: 0.5px;
    }}

    /* History Cards (alternating slideInA / slideInB re-triggers on EVERY new guess!) */
    @keyframes slideInA {{
        from {{ opacity: 0; transform: translateY(-10px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes slideInB {{
        from {{ opacity: 0; transform: translateY(-10px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}
    .board-row {{
        width: 100%;
        box-sizing: border-box;
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        background: rgba(24, 15, 45, 0.72);
        border: 1px solid rgba(192, 132, 252, 0.2);
        border-radius: 14px;
        padding: 9px 14px;
        margin-bottom: 8px;
    }}
    .board-row-new-a {{
        animation: slideInA 0.35s ease-out forwards;
        border-color: rgba(192, 132, 252, 0.55);
        box-shadow: 0 0 16px rgba(147, 51, 234, 0.28);
    }}
    .board-row-new-b {{
        animation: slideInB 0.35s ease-out forwards;
        border-color: rgba(192, 132, 252, 0.55);
        box-shadow: 0 0 16px rgba(147, 51, 234, 0.28);
    }}
    .empty-history {{
        width: 100%;
        box-sizing: border-box;
        background: rgba(24, 15, 45, 0.35);
        border: 1px dashed rgba(192, 132, 252, 0.28);
        border-radius: 14px;
        padding: 26px 16px;
        text-align: center;
        color: #8B7AA8;
        font-size: 0.9rem;
    }}

    /* Inline Orb Rows */
    .orb-row,
    .preview-row {{
        display: flex;
        flex-wrap: nowrap;
        justify-content: center;
        align-items: center;
        gap: 10px;
    }}
    @keyframes popInA {{
        0% {{ transform: scale(0.3); opacity: 0; }}
        70% {{ transform: scale(1.12); }}
        100% {{ transform: scale(1); opacity: 1; }}
    }}
    @keyframes popInB {{
        0% {{ transform: scale(0.3); opacity: 0; }}
        70% {{ transform: scale(1.12); }}
        100% {{ transform: scale(1); opacity: 1; }}
    }}

    .orb {{
        width: 34px;
        height: 34px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        opacity: 1 !important;
        border: 2px solid rgba(255, 255, 255, 0.85);
        filter: brightness(1.18) saturate(1.2);
    }}
    .orb-new-a {{
        animation: popInA 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }}
    .orb-new-b {{
        animation: popInB 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }}
    .orb-empty {{
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        border: 1.5px dashed rgba(192, 132, 252, 0.45);
        background: rgba(255, 255, 255, 0.03);
    }}
    .orb-preview {{
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        opacity: 1 !important;
        border: 2px solid rgba(255, 255, 255, 0.85);
        filter: brightness(1.18) saturate(1.2);
        animation: popInA 0.25s ease-out forwards;
    }}

    /* Preview Tray */
    .preview-altar {{
        width: 100%;
        min-width: 0;
        box-sizing: border-box;
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(192, 132, 252, 0.32);
        border-radius: 18px;
        padding: 16px 14px 18px 14px;
        margin: 0 0 18px 0;
        text-align: center;
        backdrop-filter: blur(10px);
    }}
    .altar-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 14px;
        padding: 0 4px;
    }}
    .altar-label {{
        font-size: 0.72rem;
        letter-spacing: 1.8px;
        color: #10B981;
        text-transform: uppercase;
        font-weight: 700;
    }}
    .altar-count {{
        font-size: 0.75rem;
        color: #B4A2D6;
        background: rgba(124, 58, 237, 0.25);
        padding: 2px 8px;
        border-radius: 20px;
    }}

    /* Feedback Peg Cluster */
    .feedback-grid {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 5px;
        background: rgba(6, 3, 14, 0.65);
        padding: 6px 8px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        flex-shrink: 0;
    }}
    .feedback-grid-5 {{
        grid-template-columns: repeat(3, 1fr);
    }}
    .hint-peg {{
        width: 11px;
        height: 11px;
        border-radius: 50%;
        display: inline-block;
    }}
    .hint-exact {{ background: #10B981; }}
    .hint-partial {{ background: #E2E8F0; }}
    .hint-empty {{ background: rgba(255, 255, 255, 0.14); }}
    .row-num {{
        font-weight: 700;
        color: #9F86C0;
        min-width: 26px;
        font-size: 0.88rem;
    }}

    /* Base Button Style */
    div.stButton > button {{
        border-radius: 12px;
        border: 1px solid rgba(192, 132, 252, 0.35);
        background: rgba(42, 26, 74, 0.88);
        color: #FFFFFF;
        font-weight: 600;
        transition: all 0.2s ease;
    }}
    div.stButton > button:hover {{
        border-color: #10B981;
        background: rgba(58, 36, 102, 0.96);
        transform: translateY(-1px);
    }}
    div.stButton > button:active {{
        transform: scale(0.95);
    }}

    /* Orb Picker Buttons: Equal width & height, overflow visible so right 1-2px never clips */
    [class*="st-key-btn_orb_"] button {{
        border: none !important;
        background: transparent !important;
        box-shadow: none !important;
        padding: 2px !important;
        margin: 0 auto !important;
        width: 52px !important;
        height: 52px !important;
        min-width: 0 !important;
        min-height: 0 !important;
        aspect-ratio: 1 / 1 !important;
        overflow: visible !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        border-radius: 50% !important;
    }}
    [class*="st-key-btn_orb_"] button p {{
        font-size: 2.25rem !important;
        margin: 0 !important;
        padding: 0 2px !important;
        overflow: visible !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }}
    .st-key-btn_orb_Pink button p {{
        filter: hue-rotate(290deg) saturate(2.8) brightness(1.35) !important;
    }}
    [class*="st-key-btn_orb_"] button:hover {{
        background: transparent !important;
        border: none !important;
        transform: scale(1.18) !important;
    }}
    [class*="st-key-btn_orb_"] button:disabled {{
        opacity: 0.35 !important;
    }}

    /* Circular Right-Side Utility Buttons: Unlimited (∞) | White Flag (⚑) | Undo (⟲) */
    .st-key-btn_toggle_unlimited button,
    .st-key-btn_loss button,
    .st-key-btn_undo button {{
        width: 46px !important;
        height: 46px !important;
        min-height: 46px !important;
        border-radius: 50% !important;
        padding: 0 !important;
        margin: 0 auto !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        backdrop-filter: blur(8px) !important;
        transition: all 0.2s ease !important;
    }}
    .st-key-btn_toggle_unlimited button {{
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1.5px solid rgba(192, 132, 252, 0.45) !important;
    }}
    .st-key-btn_toggle_unlimited button p {{
        color: #E6DFF5 !important;
        font-size: 1.5rem !important;
        line-height: 1 !important;
        margin: 0 !important;
    }}
    .st-key-btn_toggle_unlimited button[kind="primary"] {{
        background: linear-gradient(135deg, #6D28D9, #059669) !important;
        border-color: #10B981 !important;
        box-shadow: 0 0 14px rgba(16, 185, 129, 0.4) !important;
    }}
    .st-key-btn_toggle_unlimited button[kind="primary"] p {{
        color: #FFFFFF !important;
    }}

    .st-key-btn_loss button {{
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1.5px solid rgba(255, 255, 255, 0.45) !important;
    }}
    .st-key-btn_loss button:hover:not(:disabled) {{
        background: rgba(244, 63, 94, 0.28) !important;
        border-color: #FB7185 !important;
        transform: translateY(-2px) !important;
    }}
    .st-key-btn_loss button p {{
        color: #FFFFFF !important;
        font-size: 1.3rem !important;
        line-height: 1 !important;
        margin: 0 !important;
    }}

    .st-key-btn_undo button {{
        background: rgba(167, 139, 250, 0.16) !important;
        border: 1.5px solid rgba(196, 181, 253, 0.65) !important;
    }}
    .st-key-btn_undo button:hover:not(:disabled) {{
        background: rgba(167, 139, 250, 0.32) !important;
        border-color: #DDD6FE !important;
        transform: translateY(-2px) !important;
    }}
    .st-key-btn_undo button p {{
        color: #FFFFFF !important;
        font-size: 1.4rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        line-height: 1 !important;
    }}
    .st-key-btn_undo button:disabled,
    .st-key-btn_loss button:disabled {{
        background: rgba(255, 255, 255, 0.06) !important;
        border-color: rgba(255, 255, 255, 0.2) !important;
    }}
    .st-key-btn_undo button:disabled p,
    .st-key-btn_loss button:disabled p {{
        color: rgba(255, 255, 255, 0.38) !important;
    }}

    /* Animated Shimmer Cast Sequence Button (keeps long size) */
    @keyframes shimmer {{
        0% {{ background-position: 0% 50%; }}
        50% {{ background-position: 100% 50%; }}
        100% {{ background-position: 0% 50%; }}
    }}
    .st-key-btn_submit button {{
        background: linear-gradient(90deg, #6D28D9, #9333EA, #059669, #7C3AED) !important;
        background-size: 300% 300% !important;
        animation: shimmer 4.5s ease infinite !important;
        border: 1.5px solid #10B981 !important;
        color: #FFFFFF !important;
        min-height: 48px !important;
        width: 100% !important;
        border-radius: 28px !important;
        box-shadow: 0 0 18px rgba(147, 51, 234, 0.45) !important;
    }}
    .st-key-btn_submit button p {{
        color: #FFFFFF !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        letter-spacing: 1.5px !important;
        text-transform: uppercase !important;
        margin: 0 !important;
        white-space: nowrap !important;
    }}
    .st-key-btn_submit button:disabled {{
        background: rgba(124, 58, 237, 0.28) !important;
        border-color: rgba(192, 132, 252, 0.35) !important;
        animation: none !important;
        box-shadow: none !important;
    }}
    .st-key-btn_submit button:disabled p {{
        color: rgba(255, 255, 255, 0.6) !important;
    }}

    /* Bottom-left Tips button (opacity 0.5) */
    .tips-spacer {{
        height: 200px;
    }}
    .st-key-btn_tips button {{
        opacity: 0.5 !important;
        border-radius: 999px !important;
        padding: 4px 18px !important;
        min-height: 32px !important;
        width: auto !important;
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px dashed rgba(192, 132, 252, 0.45) !important;
    }}
    .st-key-btn_tips button:hover {{
        opacity: 0.9 !important;
    }}
    .st-key-btn_tips button p {{
        font-size: 0.82rem !important;
        color: #E6DFF5 !important;
        margin: 0 !important;
    }}
    .tips-row {{
        display: flex;
        align-items: center;
        gap: 8px;
        margin-top: 10px;
    }}

    /* Win / Lose Banners */
    .banner-win {{
        width: 100%;
        box-sizing: border-box;
        background: linear-gradient(135deg, rgba(76, 29, 149, 0.9), rgba(4, 120, 87, 0.9));
        border: 1px solid #10B981;
        color: #ECFDF5;
        padding: 16px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 12px 0;
    }}
    .banner-lose {{
        width: 100%;
        box-sizing: border-box;
        background: linear-gradient(135deg, rgba(59, 7, 100, 0.9), rgba(127, 29, 29, 0.9));
        border: 1px solid #F87171;
        color: #FEE2E2;
        padding: 16px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 12px 0;
    }}

    /* Force Single-Row for Orb Strip & Action Row on ALL screen sizes */
    div[data-testid="stHorizontalBlock"]:has([class*="st-key-btn_orb_"]),
    div[data-testid="stHorizontalBlock"]:has(.st-key-btn_undo) {{
        display: flex !important;
        flex-wrap: nowrap !important;
        align-items: flex-start !important;
        gap: 6px !important;
        width: 100% !important;
    }}
    div[data-testid="stHorizontalBlock"]:has([class*="st-key-btn_orb_"]) > div,
    div[data-testid="stHorizontalBlock"]:has(.st-key-btn_undo) > div {{
        min-width: 0 !important;
        overflow: visible !important;
    }}

    /* Mobile Responsive Rules (100% full width, zero x-scroll) */
    @media (max-width: 768px) {{
        .block-container {{
            width: 100% !important;
            max-width: 100% !important;
            padding-left: 0.75rem !important;
            padding-right: 0.75rem !important;
            padding-top: 2.4rem !important;
            box-sizing: border-box !important;
        }}
        .game-title {{
            font-size: 1.85rem;
            letter-spacing: 2px;
        }}
        .subtitle {{
            font-size: 0.8rem;
        }}
        div[data-testid="stHorizontalBlock"]:has(.preview-altar),
        div[data-testid="stHorizontalBlock"]:has(.banner-win),
        div[data-testid="stHorizontalBlock"]:has(.banner-lose) {{
            display: flex !important;
            flex-direction: column-reverse !important;
            gap: 1.2rem !important;
            width: 100% !important;
        }}
        div[data-testid="stHorizontalBlock"]:has(.preview-altar) > div,
        div[data-testid="stHorizontalBlock"]:has(.banner-win) > div,
        div[data-testid="stHorizontalBlock"]:has(.banner-lose) > div {{
            width: 100% !important;
            max-width: 100% !important;
            flex: 1 1 100% !important;
        }}
        .preview-altar {{
            width: 100% !important;
            min-width: 0 !important;
        }}
        .orb {{
            width: 28px !important;
            height: 28px !important;
        }}
        .orb-empty,
        .orb-preview {{
            width: 34px !important;
            height: 34px !important;
        }}
        [class*="st-key-btn_orb_"] button {{
            width: 38px !important;
            height: 38px !important;
        }}
        [class*="st-key-btn_orb_"] button p {{
            font-size: 1.8rem !important;
        }}
        .st-key-btn_toggle_unlimited button,
        .st-key-btn_loss button,
        .st-key-btn_undo button {{
            width: 40px !important;
            height: 40px !important;
            min-height: 40px !important;
        }}
        .st-key-btn_submit button {{
            min-height: 42px !important;
        }}
        .st-key-btn_submit button p {{
            font-size: 0.78rem !important;
            letter-spacing: 1px !important;
        }}
    }}
</style>
""", unsafe_allow_html=True)

# 6. Helper Functions
def evaluate_guess(secret, guess):
    exact = sum(s == g for s, g in zip(secret, guess))
    secret_rem = [s for s, g in zip(secret, guess) if s != g]
    guess_rem = [g for s, g in zip(secret, guess) if s != g]
    partial = 0
    for g in guess_rem:
        if g in secret_rem:
            partial += 1
            secret_rem.remove(g)
    return exact, partial

def calc_score(mode_key, turns_used, max_turns):
    base = 1000 if mode_key == "classic" else 1600
    if max_turns is None:
        attempt_bonus = max(0, (12 - turns_used) * 100)
    else:
        attempt_bonus = (max_turns - turns_used) * (150 if mode_key == "classic" else 200)
    return base + attempt_bonus

def orb_style(hex_c):
    return (
        f"background:radial-gradient(circle at 30% 28%, "
        f"rgba(255,255,255,0.92) 0%, {hex_c} 52%, {hex_c} 100%); "
        f"box-shadow: inset -4px -5px 10px rgba(0,0,0,0.3), "
        f"inset 2px 2px 6px rgba(255,255,255,0.75), 0 0 14px {hex_c}cc;"
    )

t = TEXT[st.session_state.lang]

# 7. Fixed Top-Right Reset Button
if st.button("↻", key="btn_reset_top", help="Reset Game"):
    init_game(st.session_state.mode_key)
    st.rerun()

# 8. Left Sidebar Menu
with st.sidebar:
    st.markdown(f"### {t['how_to_play']}")
    st.markdown(t["rules"])

    st.markdown(f"### 🔮 {t['menu_mode']}")
    m_cols = st.columns(2)
    for col, (m_key, m_label) in zip(m_cols, [("classic", t["mode_classic"]), ("oracle", t["mode_oracle"])]):
        with col:
            btn_type = "primary" if st.session_state.mode_key == m_key else "secondary"
            if st.button(m_label, key=f"mode_{m_key}", type=btn_type, use_container_width=True):
                if st.session_state.mode_key != m_key:
                    init_game(m_key)
                    st.rerun()

    st.markdown(f"### 🌐 {t['menu_lang']}")
    l_cols = st.columns(3)
    for col, (l_key, l_label) in zip(l_cols, LANG_LABELS.items()):
        with col:
            btn_type = "primary" if st.session_state.lang == l_key else "secondary"
            if st.button(l_label, key=f"lang_{l_key}", type=btn_type, use_container_width=True):
                if st.session_state.lang != l_key:
                    st.session_state.lang = l_key
                    st.rerun()

# 9. Title & Subtitle (translated)
st.markdown(f'<div class="game-title">🔮 {t["title"]}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">{t["subtitle"]}</div>', unsafe_allow_html=True)

# 10. Stats Bar (Score / Best / Wins / Losses)
st.markdown(f"""
<div class="stats-bar">
    <div class="stat-card">
        <div class="stat-label">{t["score_label"]}</div>
        <div class="stat-value">{st.session_state.last_score}</div>
    </div>
    <div class="stat-card">
        <div class="stat-label">{t["best_label"]}</div>
        <div class="stat-value">{st.session_state.best_score}</div>
    </div>
    <div class="stat-card">
        <div class="stat-label">{t["wins_label"]}</div>
        <div class="stat-value">{st.session_state.wins}</div>
    </div>
    <div class="stat-card">
        <div class="stat-label">{t["losses_label"]}</div>
        <div class="stat-value">{st.session_state.losses}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# 11. Main Layout: Left = History (DESC order) + bottom TIPS, Right = Preview & Controls
col_history, col_control = st.columns([1.15, 1], gap="large")

with col_history:
    if st.session_state.unlimited or st.session_state.max_turns is None:
        attempts_text = f'{t["attempts_left"]}: {len(st.session_state.history)} / {t["unlimited_label"]}'
    else:
        turns_left = max(0, st.session_state.max_turns - len(st.session_state.history))
        attempts_text = f'{t["attempts_left"]}: {turns_left} / {st.session_state.max_turns}'

    st.markdown(f"""
    <div class="history-header-row">
        <div class="section-heading">{t["history_title"]}</div>
        <div class="attempts-badge">{attempts_text}</div>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.history:
        st.markdown(f'<div class="empty-history">{t["no_history"]}</div>', unsafe_allow_html=True)
    else:
        grid_cls = "feedback-grid feedback-grid-5" if st.session_state.code_len == 5 else "feedback-grid"
        total = len(st.session_state.history)
        for offset, entry in enumerate(reversed(st.session_state.history)):
            idx = total - offset
            is_newest = (offset == 0)
            anim_suffix = "a" if idx % 2 == 0 else "b"
            row_cls = f"board-row board-row-new-{anim_suffix}" if is_newest else "board-row"
            orb_cls = f"orb orb-new-{anim_suffix}" if is_newest else "orb"
            orbs_html = "".join(
                f'<span class="{orb_cls}" style="{orb_style(COLORS[c][0])} '
                f'{"animation-delay:" + str(i*0.05) + "s;" if is_newest else ""}"></span>'
                for i, c in enumerate(entry["guess"])
            )
            hints_html = (
                '<span class="hint-peg hint-exact"></span>' * entry["exact"] +
                '<span class="hint-peg hint-partial"></span>' * entry["partial"] +
                '<span class="hint-peg hint-empty"></span>' * (st.session_state.code_len - entry["exact"] - entry["partial"])
            )
            st.markdown(f"""
            <div class="{row_cls}">
                <span class="row-num">#{idx}</span>
                <div class="orb-row">{orbs_html}</div>
                <div class="{grid_cls}">{hints_html}</div>
            </div>
            """, unsafe_allow_html=True)

    # Bottom-left ~200px spacing + opacity 0.5 "TIPS" button
    st.markdown('<div class="tips-spacer"></div>', unsafe_allow_html=True)
    if st.button(
        t["tips_btn"],
        key="btn_tips",
        disabled=st.session_state.tips_revealed >= st.session_state.code_len or st.session_state.game_over,
    ):
        st.session_state.tips_revealed = min(
            st.session_state.code_len, st.session_state.tips_revealed + 1
        )
        st.rerun()

    if st.session_state.tips_revealed > 0:
        revealed_html = "".join(
            f'<span class="orb" style="{orb_style(COLORS[c][0])}"></span>'
            for c in st.session_state.secret[: st.session_state.tips_revealed]
        )
        st.markdown(f'<div class="tips-row">{revealed_html}</div>', unsafe_allow_html=True)

with col_control:
    if st.session_state.game_over:
        secret_orbs = "".join(
            f'<span class="orb" style="{orb_style(COLORS[c][0])}"></span>'
            for c in st.session_state.secret
        )
        if st.session_state.won:
            st.markdown(
                f'<div class="banner-win">{t["win_msg"].format(n=len(st.session_state.history), pts=st.session_state.last_score)}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(f'<div class="banner-lose">{t["lose_msg"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="orb-row" style="margin-top:10px;">{secret_orbs}</div>', unsafe_allow_html=True)
    else:
        # Preview Tray
        draft = st.session_state.current_draft
        preview_slots = ""
        for i in range(st.session_state.code_len):
            if i < len(draft):
                preview_slots += f'<span class="orb-preview" style="{orb_style(COLORS[draft[i]][0])}"></span>'
            else:
                preview_slots += '<span class="orb-empty"></span>'

        st.markdown(f"""
        <div class="preview-altar">
            <div class="altar-header">
                <span class="altar-label">✦ {t["preview_label"]}</span>
                <span class="altar-count">{len(draft)} / {st.session_state.code_len}</span>
            </div>
            <div class="preview-row">{preview_slots}</div>
        </div>
        """, unsafe_allow_html=True)

        # Single-Row Equal-Size Rainbow Orb Picker
        orb_cols = st.columns(len(st.session_state.available_colors))
        for idx, color_name in enumerate(st.session_state.available_colors):
            _, emoji = COLORS[color_name]
            with orb_cols[idx]:
                disabled = len(st.session_state.current_draft) >= st.session_state.code_len
                if st.button(emoji, key=f"btn_orb_{color_name}", use_container_width=True, disabled=disabled):
                    st.session_state.current_draft.append(color_name)
                    st.rerun()

        # Single-Row Action Bar: Cast Sequence (long) | Unlimited (∞) | Flag (⚑) | Undo (⟲)
        st.write("")
        c_submit, c_unlim, c_flag, c_undo = st.columns([3.4, 0.72, 0.72, 0.72])
        with c_submit:
            ready = len(draft) == st.session_state.code_len
            if st.button(t["submit"], key="btn_submit", type="primary", use_container_width=True, disabled=not ready):
                exact, partial = evaluate_guess(st.session_state.secret, draft)
                st.session_state.history.append({
                    "guess": draft.copy(),
                    "exact": exact,
                    "partial": partial
                })
                st.session_state.current_draft = []
                if exact == st.session_state.code_len:
                    pts = calc_score(
                        st.session_state.mode_key,
                        len(st.session_state.history),
                        st.session_state.max_turns,
                    )
                    st.session_state.last_score = pts
                    st.session_state.best_score = max(st.session_state.best_score, pts)
                    st.session_state.wins += 1
                    st.session_state.game_over = True
                    st.session_state.won = True
                    st.balloons()
                elif (not st.session_state.unlimited) and len(st.session_state.history) >= st.session_state.max_turns:
                    st.session_state.last_score = 0
                    st.session_state.losses += 1
                    st.session_state.game_over = True
                    st.session_state.won = False
                st.rerun()
        with c_unlim:
            btn_type = "primary" if st.session_state.unlimited else "secondary"
            if st.button(t["unlimited_label"], key="btn_toggle_unlimited", help="Unlimited Attempts", type=btn_type, use_container_width=True):
                st.session_state.unlimited = not st.session_state.unlimited
                if st.session_state.unlimited:
                    st.session_state.max_turns = None
                else:
                    st.session_state.max_turns = 10 if st.session_state.mode_key == "classic" else 12
                st.rerun()
        with c_flag:
            if st.button("⚑", key="btn_loss", help=t["loss_help"], use_container_width=True, disabled=st.session_state.game_over):
                st.session_state.last_score = 0
                st.session_state.losses += 1
                st.session_state.game_over = True
                st.session_state.won = False
                st.rerun()
        with c_undo:
            if st.button("⟲", key="btn_undo", help="Undo", use_container_width=True, disabled=len(draft) == 0):
                st.session_state.current_draft.pop()
                st.rerun()
