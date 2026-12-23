import streamlit as st
import random
import time

# 1. Page Config
st.set_page_config(page_title="Mastermind", page_icon="🔮", layout="wide")

# 2. Translations (EN / TC / SC)
TEXT = {
    "EN": {
        "subtitle": "Unseal the hidden sequence before the stars align",
        "mode_classic": "Classic 4×6",
        "mode_oracle": "Oracle 5×8",
        "new_game": "✦ New",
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
        "time_label": "Time",
        "wins_label": "Wins",
        "preview_label": "Sequence Preview",
        "choose_orb": "Choose an orb",
        "submit": "✦ Cast Sequence ✦",
        "win_msg": "✨ SEAL BROKEN in {n} tries · +{pts} pts · {sec}s ✨",
        "lose_msg": "🌑 GAME OVER — Secret Sequence:",
    },
    "TC": {
        "subtitle": "在星象排列完成前解開隱藏密碼",
        "mode_classic": "經典 4×6",
        "mode_oracle": "神諭 5×8",
        "new_game": "✦ 新局",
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
        "time_label": "時間",
        "wins_label": "勝場",
        "preview_label": "組合預覽",
        "choose_orb": "點選寶珠",
        "submit": "✦ 施放組合 ✦",
        "win_msg": "✨ 封印已解開 · {n} 次 · +{pts} 分 · {sec}秒 ✨",
        "lose_msg": "🌑 挑戰結束 — 正確密碼是：",
    },
    "SC": {
        "subtitle": "在星象排列完成前解开隐藏密码",
        "mode_classic": "经典 4×6",
        "mode_oracle": "神谕 5×8",
        "new_game": "✦ 新局",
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
        "time_label": "时间",
        "wins_label": "胜场",
        "preview_label": "组合预览",
        "choose_orb": "点选宝珠",
        "submit": "✦ 施放组合 ✦",
        "win_msg": "✨ 封印已解开 · {n} 次 · +{pts} 分 · {sec}秒 ✨",
        "lose_msg": "🌑 挑战结束 — 正确密码是：",
    },
}

LANG_LABELS = {"EN": "EN", "TC": "繁", "SC": "简"}

# 3. CSS: Clean Glass Preview, Single-Row Orbs, Toggle Pills, Responsive Mobile
st.markdown("""
<style>
    /* Hide Streamlit Top GitHub / Fork Bar & Footer */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    #MainMenu,
    footer {
        display: none !important;
        visibility: hidden !important;
        height: 0 !important;
    }

    /* Animated Mystical Background */
    @keyframes bgDrift {
        0% { background-position: 0% 0%; }
        50% { background-position: 100% 100%; }
        100% { background-position: 0% 0%; }
    }
    .stApp {
        background:
            radial-gradient(circle at 20% 15%, rgba(124, 58, 237, 0.2) 0%, transparent 45%),
            radial-gradient(circle at 80% 75%, rgba(16, 185, 129, 0.12) 0%, transparent 45%),
            radial-gradient(circle at top, #1b1035 0%, #0d0918 55%, #06040b 100%);
        background-size: 160% 160%;
        animation: bgDrift 18s ease-in-out infinite;
        color: #E6DFF5;
    }
    .block-container {
        max-width: 1060px;
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
    }

    /* Arcane Title Glow */
    @keyframes arcaneGlow {
        0%   { text-shadow: 0 0 10px rgba(124, 58, 237, 0.55); }
        50%  { text-shadow: 0 0 20px rgba(192, 132, 252, 0.75), 0 0 32px rgba(16, 185, 129, 0.35); }
        100% { text-shadow: 0 0 10px rgba(124, 58, 237, 0.55); }
    }
    .game-title {
        text-align: center;
        font-size: 2.5rem;
        font-weight: 800;
        letter-spacing: 4px;
        color: #F5E6FF;
        animation: arcaneGlow 4s infinite ease-in-out;
        margin: 0.25rem 0 0.15rem 0;
    }
    .subtitle {
        text-align: center;
        color: #B4A2D6;
        font-size: 0.9rem;
        letter-spacing: 1px;
        margin-bottom: 0.9rem;
    }

    /* Segmented Toggle Menu (Radio styled as modern toggle pills) */
    div[data-testid="stRadio"] > div {
        background: rgba(20, 12, 38, 0.85);
        border: 1px solid rgba(192, 132, 252, 0.28);
        border-radius: 14px;
        padding: 4px;
        gap: 4px;
        display: inline-flex;
        flex-wrap: nowrap;
        width: 100%;
        justify-content: center;
    }
    div[data-testid="stRadio"] label {
        flex: 1 1 0;
        justify-content: center;
        background: transparent;
        border-radius: 10px;
        padding: 6px 10px !important;
        margin: 0 !important;
        cursor: pointer;
        transition: all 0.2s ease;
    }
    div[data-testid="stRadio"] label:hover {
        background: rgba(192, 132, 252, 0.15);
    }
    div[data-testid="stRadio"] label:has(input:checked) {
        background: linear-gradient(135deg, #6D28D9, #059669);
        color: #FFFFFF !important;
    }
    div[data-testid="stRadio"] label p {
        font-size: 0.85rem !important;
        font-weight: 600 !important;
        color: #E6DFF5 !important;
        white-space: nowrap;
    }
    /* Hide default radio circle */
    div[data-testid="stRadio"] label > div:first-child {
        display: none !important;
    }

    /* Stats Bar */
    .stats-bar {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 10px;
        margin: 0.4rem 0 1rem 0;
    }
    .stat-card {
        background: rgba(24, 15, 45, 0.65);
        border: 1px solid rgba(192, 132, 252, 0.2);
        border-radius: 12px;
        padding: 8px 10px;
        text-align: center;
    }
    .stat-label {
        font-size: 0.68rem;
        color: #A78BFA;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }
    .stat-value {
        font-size: 1.1rem;
        font-weight: 700;
        color: #F3E8FF;
        margin-top: 2px;
    }

    .section-heading {
        font-size: 0.8rem;
        letter-spacing: 2px;
        color: #C084FC;
        text-transform: uppercase;
        margin-bottom: 0.6rem;
    }

    /* History Cards */
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(-8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .board-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(24, 15, 45, 0.72);
        border: 1px solid rgba(192, 132, 252, 0.2);
        border-radius: 14px;
        padding: 9px 14px;
        margin-bottom: 8px;
        animation: slideIn 0.35s ease-out forwards;
    }
    .empty-history {
        background: rgba(24, 15, 45, 0.35);
        border: 1px dashed rgba(192, 132, 252, 0.28);
        border-radius: 14px;
        padding: 26px 16px;
        text-align: center;
        color: #8B7AA8;
        font-size: 0.9rem;
    }

    /* Inline Orb Rows */
    .orb-row,
    .preview-row {
        display: flex;
        flex-wrap: nowrap;
        justify-content: center;
        align-items: center;
        gap: 10px;
    }
    @keyframes popIn {
        0% { transform: scale(0.3); opacity: 0; }
        70% { transform: scale(1.12); }
        100% { transform: scale(1); opacity: 1; }
    }
    .orb {
        width: 34px;
        height: 34px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        border: 1.5px solid rgba(255, 255, 255, 0.35);
        animation: popIn 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }
    .orb-empty {
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        border: 1.5px dashed rgba(192, 132, 252, 0.45);
        background: rgba(255, 255, 255, 0.03);
    }
    .orb-preview {
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-block;
        flex-shrink: 0;
        border: 2px solid rgba(255, 255, 255, 0.55);
        animation: popIn 0.25s ease-out forwards;
    }

    /* Redesigned Clean Preview Tray (No heavy muddy shadow) */
    .preview-altar {
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(192, 132, 252, 0.32);
        border-radius: 18px;
        padding: 16px 14px 18px 14px;
        margin: 8px 0 14px 0;
        text-align: center;
        backdrop-filter: blur(10px);
    }
    .altar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 14px;
        padding: 0 4px;
    }
    .altar-label {
        font-size: 0.72rem;
        letter-spacing: 1.8px;
        color: #10B981;
        text-transform: uppercase;
        font-weight: 700;
    }
    .altar-count {
        font-size: 0.75rem;
        color: #B4A2D6;
        background: rgba(124, 58, 237, 0.25);
        padding: 2px 8px;
        border-radius: 20px;
    }

    /* Feedback Peg Cluster */
    .feedback-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 5px;
        background: rgba(6, 3, 14, 0.65);
        padding: 6px 8px;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        flex-shrink: 0;
    }
    .feedback-grid-5 {
        grid-template-columns: repeat(3, 1fr);
    }
    .hint-peg {
        width: 11px;
        height: 11px;
        border-radius: 50%;
        display: inline-block;
    }
    .hint-exact { background: #10B981; }
    .hint-partial { background: #E2E8F0; }
    .hint-empty { background: rgba(255, 255, 255, 0.14); }
    .row-num {
        font-weight: 700;
        color: #9F86C0;
        min-width: 26px;
        font-size: 0.88rem;
    }

    /* Orb & Icon Buttons */
    div.stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(192, 132, 252, 0.3);
        background: rgba(32, 20, 58, 0.78);
        color: #F3E8FF;
        font-size: 1.45rem;
        min-height: 50px;
        padding: 0.2rem 0.25rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        border-color: #10B981;
        background: rgba(46, 29, 82, 0.95);
        transform: translateY(-2px);
    }
    div.stButton > button:active {
        transform: scale(0.94);
    }

    /* Animated Shimmer Submit Button */
    @keyframes shimmer {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #6D28D9, #9333EA, #059669, #7C3AED);
        background-size: 300% 300%;
        animation: shimmer 4.5s ease infinite;
        border: 1px solid rgba(16, 185, 129, 0.8);
        color: #FFFFFF;
        font-size: 1rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        min-height: 52px;
        border-radius: 28px;
    }

    /* Win / Lose Banners */
    .banner-win {
        background: linear-gradient(135deg, rgba(76, 29, 149, 0.9), rgba(4, 120, 87, 0.9));
        border: 1px solid #10B981;
        color: #ECFDF5;
        padding: 16px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 12px 0;
    }
    .banner-lose {
        background: linear-gradient(135deg, rgba(59, 7, 100, 0.9), rgba(127, 29, 29, 0.9));
        border: 1px solid #F87171;
        color: #FEE2E2;
        padding: 16px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 12px 0;
    }

    /* Mobile Responsive Rules */
    @media (max-width: 768px) {
        .block-container {
            padding-left: 0.65rem !important;
            padding-right: 0.65rem !important;
            padding-top: 0.6rem !important;
        }
        .game-title {
            font-size: 1.85rem;
            letter-spacing: 2px;
        }
        .subtitle {
            font-size: 0.8rem;
        }
        .stats-bar {
            grid-template-columns: repeat(2, 1fr);
            gap: 6px;
        }
        /* Keep orb-row and icon-row strictly horizontal on mobile */
        div[data-testid="stHorizontalBlock"] {
            gap: 0.28rem !important;
        }
        .orb-strip div[data-testid="stHorizontalBlock"],
        div.action-row div[data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
        }
        .orb-strip div[data-testid="column"],
        div.action-row div[data-testid="column"] {
            min-width: 0 !important;
            flex: 1 1 0% !important;
        }
        .orb {
            width: 28px !important;
            height: 28px !important;
        }
        .orb-empty,
        .orb-preview {
            width: 34px !important;
            height: 34px !important;
        }
        div.stButton > button {
            font-size: 1.25rem !important;
            min-height: 44px !important;
            padding: 0.1rem !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# 4. Color Palette
COLORS = {
    "Crimson":  ("#E11D48", "🔴"),
    "Azure":    ("#2563EB", "🔵"),
    "Emerald":  ("#059669", "🟢"),
    "Amber":    ("#F59E0B", "🟡"),
    "Amethyst": ("#9333EA", "🟣"),
    "Pearl":    ("#E2E8F0", "⚪"),
    "Cyan":     ("#0891B2", "🩵"),
    "Obsidian": ("#334155", "⚫"),
}

# 5. Session State Initialization
def init_stats():
    st.session_state.setdefault("best_score", 0)
    st.session_state.setdefault("last_score", 0)
    st.session_state.setdefault("wins", 0)
    st.session_state.setdefault("best_time", None)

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
    st.session_state.max_turns = max_turns
    st.session_state.secret = [random.choice(available_colors) for _ in range(code_len)]
    st.session_state.history = []
    st.session_state.current_draft = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.start_time = time.time()
    st.session_state.elapsed_time = None

if "secret" not in st.session_state:
    init_game()
if "lang" not in st.session_state:
    st.session_state.lang = "EN"
init_stats()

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

def calc_score(mode_key, turns_used, max_turns, elapsed_sec):
    base = 1000 if mode_key == "classic" else 1600
    attempt_bonus = (max_turns - turns_used) * (150 if mode_key == "classic" else 200)
    speed_bonus = max(0, int(300 - elapsed_sec * 2))
    return base + attempt_bonus + speed_bonus

# 6. Top Controls: Toggle Menu List (Mode | Lang | New Game)
top_mode, top_lang, top_reset = st.columns([2.2, 1.5, 1.1])

with top_lang:
    selected_lang = st.radio(
        "Lang",
        options=["EN", "TC", "SC"],
        format_func=lambda k: LANG_LABELS[k],
        index=["EN", "TC", "SC"].index(st.session_state.lang),
        horizontal=True,
        label_visibility="collapsed"
    )
    st.session_state.lang = selected_lang

t = TEXT[st.session_state.lang]

with top_mode:
    mode_options = {"classic": t["mode_classic"], "oracle": t["mode_oracle"]}
    selected_mode = st.radio(
        "Mode",
        options=list(mode_options.keys()),
        format_func=lambda k: mode_options[k],
        index=0 if st.session_state.mode_key == "classic" else 1,
        horizontal=True,
        label_visibility="collapsed"
    )
    if selected_mode != st.session_state.mode_key:
        init_game(selected_mode)
        st.rerun()

with top_reset:
    if st.button(t["new_game"], use_container_width=True):
        init_game(st.session_state.mode_key)
        st.rerun()

# 7. Title & Subtitle
st.markdown('<div class="game-title">🔮 MASTERMIND</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">{t["subtitle"]}</div>', unsafe_allow_html=True)

# 8. Stats Bar
live_sec = int(st.session_state.elapsed_time if st.session_state.elapsed_time is not None else (time.time() - st.session_state.start_time))
best_time_str = f"{int(st.session_state.best_time)}s" if st.session_state.best_time is not None else "—"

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
        <div class="stat-label">{t["time_label"]}</div>
        <div class="stat-value">{live_sec}s <span style="font-size:0.75rem;color:#8B7AA8;">({best_time_str})</span></div>
    </div>
    <div class="stat-card">
        <div class="stat-label">{t["wins_label"]}</div>
        <div class="stat-value">{st.session_state.wins}</div>
    </div>
</div>
""", unsafe_allow_html=True)

with st.expander(t["how_to_play"]):
    st.markdown(t["rules"])

# 9. Main Layout: Left = History, Right = Preview & Controls
col_history, col_control = st.columns([1.15, 1], gap="large")

with col_history:
    st.markdown(f'<div class="section-heading">{t["history_title"]}</div>', unsafe_allow_html=True)
    if not st.session_state.history:
        st.markdown(f'<div class="empty-history">{t["no_history"]}</div>', unsafe_allow_html=True)
    else:
        grid_cls = "feedback-grid feedback-grid-5" if st.session_state.code_len == 5 else "feedback-grid"
        for idx, entry in enumerate(st.session_state.history, start=1):
            orbs_html = "".join(
                f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff66, {COLORS[c][0]} 70%); '
                f'animation-delay:{i*0.05}s;"></span>'
                for i, c in enumerate(entry["guess"])
            )
            hints_html = (
                '<span class="hint-peg hint-exact"></span>' * entry["exact"] +
                '<span class="hint-peg hint-partial"></span>' * entry["partial"] +
                '<span class="hint-peg hint-empty"></span>' * (st.session_state.code_len - entry["exact"] - entry["partial"])
            )
            st.markdown(f"""
            <div class="board-row">
                <span class="row-num">#{idx}</span>
                <div class="orb-row">{orbs_html}</div>
                <div class="{grid_cls}">{hints_html}</div>
            </div>
            """, unsafe_allow_html=True)

with col_control:
    if st.session_state.game_over:
        secret_orbs = "".join(
            f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff66, {COLORS[c][0]} 70%);"></span>'
            for c in st.session_state.secret
        )
        if st.session_state.won:
            st.markdown(
                f'<div class="banner-win">{t["win_msg"].format(n=len(st.session_state.history), pts=st.session_state.last_score, sec=int(st.session_state.elapsed_time))}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(f'<div class="banner-lose">{t["lose_msg"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="orb-row" style="margin-top:10px;">{secret_orbs}</div>', unsafe_allow_html=True)
    else:
        turns_left = st.session_state.max_turns - len(st.session_state.history)
        st.caption(f'{t["attempts_left"]}: **{turns_left} / {st.session_state.max_turns}**')

        # Clean Redesigned Preview Tray
        draft = st.session_state.current_draft
        preview_slots = ""
        for i in range(st.session_state.code_len):
            if i < len(draft):
                hex_c = COLORS[draft[i]][0]
                preview_slots += f'<span class="orb-preview" style="background:radial-gradient(circle at 30% 30%, #ffffff77, {hex_c} 70%);"></span>'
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

        # Single-Row Orb Picker (All available colors in ONE row)
        st.markdown(f"<div style='font-size:0.82rem; color:#B4A2D6; margin-bottom:6px;'>{t['choose_orb']}</div>", unsafe_allow_html=True)
        st.markdown('<div class="orb-strip">', unsafe_allow_html=True)
        orb_cols = st.columns(len(st.session_state.available_colors))
        for idx, color_name in enumerate(st.session_state.available_colors):
            _, emoji = COLORS[color_name]
            with orb_cols[idx]:
                disabled = len(st.session_state.current_draft) >= st.session_state.code_len
                if st.button(emoji, key=f"btn_{color_name}", use_container_width=True, disabled=disabled):
                    st.session_state.current_draft.append(color_name)
                    st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

        # Icon-Only Undo / Clear + Submit Button in Clean Action Row
        st.write("")
        st.markdown('<div class="action-row">', unsafe_allow_html=True)
        c_undo, c_clear, c_submit = st.columns([1, 1, 3.2])
        with c_undo:
            if st.button("↩", key="btn_undo", help="Undo", use_container_width=True, disabled=len(draft) == 0):
                st.session_state.current_draft.pop()
                st.rerun()
        with c_clear:
            if st.button("✕", key="btn_clear", help="Clear", use_container_width=True, disabled=len(draft) == 0):
                st.session_state.current_draft = []
                st.rerun()
        with c_submit:
            ready = len(draft) == st.session_state.code_len
            if st.button(t["submit"], type="primary", use_container_width=True, disabled=not ready):
                exact, partial = evaluate_guess(st.session_state.secret, draft)
                st.session_state.history.append({
                    "guess": draft.copy(),
                    "exact": exact,
                    "partial": partial
                })
                st.session_state.current_draft = []
                if exact == st.session_state.code_len:
                    st.session_state.elapsed_time = time.time() - st.session_state.start_time
                    pts = calc_score(
                        st.session_state.mode_key,
                        len(st.session_state.history),
                        st.session_state.max_turns,
                        st.session_state.elapsed_time
                    )
                    st.session_state.last_score = pts
                    st.session_state.best_score = max(st.session_state.best_score, pts)
                    st.session_state.wins += 1
                    if st.session_state.best_time is None or st.session_state.elapsed_time < st.session_state.best_time:
                        st.session_state.best_time = st.session_state.elapsed_time
                    st.session_state.game_over = True
                    st.session_state.won = True
                    st.balloons()
                elif len(st.session_state.history) >= st.session_state.max_turns:
                    st.session_state.elapsed_time = time.time() - st.session_state.start_time
                    st.session_state.last_score = 0
                    st.session_state.game_over = True
                    st.session_state.won = False
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
