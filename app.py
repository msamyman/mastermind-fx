import streamlit as st
import random

# 1. Page Config
st.set_page_config(page_title="Mastermind", page_icon="🔮", layout="wide")

# 2. Translations (EN / TC / SC)
TEXT = {
    "EN": {
        "subtitle": "Unseal the hidden sequence before the stars align",
        "mode_classic": "Classic (4 Orbs, 6 Colors)",
        "mode_oracle": "Oracle (5 Orbs, 8 Colors)",
        "new_game": "✦ New Ritual",
        "how_to_play": "✧ How to read the runes",
        "rules": """
- **🟢 Green rune:** Right orb in the **exact position**.
- **⚪ Silver rune:** Right orb, **wrong position**.
- **⚫ Dim rune:** Not present in the sealed sequence.
- Duplicate orbs *are* allowed in the secret sequence.
""",
        "history_title": "✦ History Board",
        "no_history": "No sequences cast yet. Choose your orbs on the right →",
        "attempts_left": "Attempts remaining",
        "preview_label": "✦ Current Sequence Preview",
        "choose_orb": "Choose an orb:",
        "undo": "↩ Undo",
        "clear": "✕ Clear",
        "submit": "✦ Cast Sequence ✦",
        "win_msg": "✨ THE SEAL IS BROKEN in {n} attempts! ✨",
        "lose_msg": "🌑 THE ORACLE REMAINS SILENT — Secret Sequence:",
    },
    "繁": {
        "subtitle": "在星象排列完成前解開隱藏密碼",
        "mode_classic": "經典模式 (4 顆, 6 色)",
        "mode_oracle": "神諭模式 (5 顆, 8 色)",
        "new_game": "✦ 重新開始",
        "how_to_play": "✧ 符文提示說明",
        "rules": """
- **🟢 綠色符文：** 顏色及**位置完全正確**。
- **⚪ 銀色符文：** 顏色正確，但**位置不正確**。
- **⚫ 暗色符文：** 隱藏密碼中不包含此顏色。
- 隱藏密碼中*可能*包含重複顏色。
""",
        "history_title": "✦ 推演紀錄",
        "no_history": "尚未提交任何組合，請在右側選擇寶珠 →",
        "attempts_left": "剩餘次數",
        "preview_label": "✦ 當前組合預覽",
        "choose_orb": "點選寶珠：",
        "undo": "↩ 返回",
        "clear": "✕ 清除",
        "submit": "✦ 施放組合 ✦",
        "win_msg": "✨ 封印已解開！共用了 {n} 次嘗試 ✨",
        "lose_msg": "🌑 神諭保持沉默 — 正確密碼是：",
    },
    "简": {
        "subtitle": "在星象排列完成前解开隐藏密码",
        "mode_classic": "经典模式 (4 颗, 6 色)",
        "mode_oracle": "神谕模式 (5 颗, 8 色)",
        "new_game": "✦ 重新开始",
        "how_to_play": "✧ 符文提示说明",
        "rules": """
- **🟢 绿色符文：** 颜色及**位置完全正确**。
- **⚪ 银色符文：** 颜色正确，但**位置不正确**。
- **⚫ 暗色符文：** 隐藏密码中不包含此颜色。
- 隐藏密码中*可能*包含重复颜色。
""",
        "history_title": "✦ 推演记录",
        "no_history": "尚未提交任何组合，请在右侧选择宝珠 →",
        "attempts_left": "剩余次数",
        "preview_label": "✦ 当前组合预览",
        "choose_orb": "点选宝珠：",
        "undo": "↩ 返回",
        "clear": "✕ 清除",
        "submit": "✦ 施放组合 ✦",
        "win_msg": "✨ 封印已解开！共用了 {n} 次尝试 ✨",
        "lose_msg": "🌑 神谕保持沉默 — 正确密码是：",
    },
}

# 3. Mystical CSS Theme & Animations
st.markdown("""
<style>
    /* Deep Mystical Background */
    .stApp {
        background: radial-gradient(circle at top, #1b1035 0%, #0d0918 55%, #06040b 100%);
        color: #E6DFF5;
    }
    .block-container {
        max-width: 1050px;
        padding-top: 1.5rem;
    }

    /* Arcane Title Glow */
    @keyframes arcaneGlow {
        0%   { text-shadow: 0 0 12px #7c3aed, 0 0 24px rgba(124, 58, 237, 0.4); }
        50%  { text-shadow: 0 0 22px #c084fc, 0 0 40px rgba(16, 185, 129, 0.45); }
        100% { text-shadow: 0 0 12px #7c3aed, 0 0 24px rgba(124, 58, 237, 0.4); }
    }
    .game-title {
        text-align: center;
        font-size: 2.7rem;
        font-weight: 800;
        letter-spacing: 3px;
        color: #F5E6FF;
        animation: arcaneGlow 4s infinite ease-in-out;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #B4A2D6;
        font-size: 0.95rem;
        letter-spacing: 1px;
        margin-bottom: 1.2rem;
    }
    .section-heading {
        font-size: 0.85rem;
        letter-spacing: 2px;
        color: #C084FC;
        text-transform: uppercase;
        margin-bottom: 0.7rem;
    }

    /* Mystical Glass Cards for History */
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(-10px) scale(0.98); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }
    .board-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(24, 15, 45, 0.72);
        border: 1px solid rgba(192, 132, 252, 0.22);
        border-radius: 16px;
        padding: 10px 18px;
        margin-bottom: 10px;
        backdrop-filter: blur(8px);
        animation: slideIn 0.45s ease-out forwards;
        box-shadow: 0 4px 18px rgba(0, 0, 0, 0.45);
    }
    .empty-history {
        background: rgba(24, 15, 45, 0.4);
        border: 1px dashed rgba(192, 132, 252, 0.25);
        border-radius: 16px;
        padding: 28px 18px;
        text-align: center;
        color: #8B7AA8;
        font-size: 0.95rem;
    }

    /* Orbs / Pegs */
    @keyframes popIn {
        0% { transform: scale(0.2); opacity: 0; }
        70% { transform: scale(1.18); }
        100% { transform: scale(1); opacity: 1; }
    }
    .orb {
        width: 42px;
        height: 42px;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
        border: 2px solid rgba(255, 255, 255, 0.35);
        animation: popIn 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }
    .orb-empty {
        width: 46px;
        height: 46px;
        border-radius: 50%;
        display: inline-block;
        margin: 0 6px;
        border: 2px dashed rgba(192, 132, 252, 0.45);
        background: rgba(255, 255, 255, 0.03);
        box-shadow: inset 0 0 10px rgba(124, 58, 237, 0.25);
    }
    .orb-preview {
        width: 46px;
        height: 46px;
        border-radius: 50%;
        display: inline-block;
        margin: 0 6px;
        border: 2px solid rgba(16, 185, 129, 0.75);
        animation: popIn 0.3s ease-out forwards;
    }

    /* Preview Altar Box */
    .preview-altar {
        background: linear-gradient(145deg, rgba(35, 20, 66, 0.85), rgba(16, 10, 32, 0.9));
        border: 1px solid rgba(16, 185, 129, 0.35);
        border-radius: 18px;
        padding: 18px 20px;
        margin: 8px 0 16px 0;
        text-align: center;
        box-shadow: 0 0 22px rgba(124, 58, 237, 0.22);
    }
    .altar-label {
        font-size: 0.8rem;
        letter-spacing: 2px;
        color: #10B981;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    /* Feedback Runes */
    .feedback-grid {
        display: flex;
        gap: 7px;
        background: rgba(7, 4, 15, 0.65);
        padding: 7px 12px;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .hint-peg {
        width: 13px;
        height: 13px;
        border-radius: 50%;
        display: inline-block;
    }
    .hint-exact {
        background: #10B981;
        box-shadow: 0 0 10px #10B981;
    }
    .hint-partial {
        background: #E2E8F0;
        box-shadow: 0 0 8px #C084FC;
    }
    .hint-empty {
        background: rgba(255, 255, 255, 0.12);
    }
    .row-num {
        font-weight: 700;
        color: #9F86C0;
        width: 34px;
        font-size: 0.95rem;
    }

    /* Custom Styled Buttons */
    div.stButton > button {
        border-radius: 14px;
        border: 1px solid rgba(192, 132, 252, 0.35);
        background: rgba(32, 20, 58, 0.8);
        color: #F3E8FF;
        font-size: 2.1rem;
        min-height: 64px;
        padding: 0.4rem 0;
        font-weight: 600;
        transition: all 0.25s ease;
    }
    div.stButton > button:hover {
        border-color: #10B981;
        box-shadow: 0 0 14px rgba(192, 132, 252, 0.55);
        transform: translateY(-2px);
    }

    /* Special Designed Submit Button (Primary) */
    @keyframes shimmer {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #6D28D9, #9333EA, #059669, #7C3AED);
        background-size: 300% 300%;
        animation: shimmer 5s ease infinite;
        border: 1px solid #10B981;
        color: #FFFFFF;
        font-size: 1.05rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        padding: 0.7rem 1.2rem;
        border-radius: 30px;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.5);
    }
    div.stButton > button[kind="primary"]:hover {
        box-shadow: 0 0 28px rgba(16, 185, 129, 0.75);
        transform: scale(1.02);
    }

    div.stButton > button p {
        font-size: 2.1rem;
        min-height: 64px;
    }

    /* Win / Lose Banners */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.025); }
        100% { transform: scale(1); }
    }
    .banner-win {
        background: linear-gradient(135deg, #4C1D95, #9333EA, #047857);
        border: 1px solid #10B981;
        color: #ECFDF5;
        padding: 18px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.25rem;
        font-weight: 700;
        letter-spacing: 1px;
        animation: pulse 2s infinite;
        margin: 14px 0;
        box-shadow: 0 0 25px rgba(16, 185, 129, 0.35);
    }
    .banner-lose {
        background: linear-gradient(135deg, #3B0764, #7F1D1D);
        border: 1px solid #F87171;
        color: #FEE2E2;
        padding: 18px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.2rem;
        font-weight: 700;
        margin: 14px 0;
    }
</style>
""", unsafe_allow_html=True)

# 4. Color Palette (Key -> Hex, Emoji)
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

# 5. Initialize Game State
def init_game(mode_key="classic"):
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

if "secret" not in st.session_state:
    init_game()
if "lang" not in st.session_state:
    st.session_state.lang = "EN"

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

# 6. Top Bar: Language Switcher + Controls
top_diff, top_reset, top_lang = st.columns([3, 1.3, 1.2])

with top_lang:
    lang = st.radio(
        "Lang",
        ["EN", "繁", "简"],
        index=["EN", "繁", "简"].index(st.session_state.lang),
        horizontal=True,
        label_visibility="collapsed"
    )
    st.session_state.lang = lang

t = TEXT[st.session_state.lang]

with top_diff:
    mode_options = {"classic": t["mode_classic"], "oracle": t["mode_oracle"]}
    selected_mode = st.selectbox(
        "Mode",
        options=list(mode_options.keys()),
        format_func=lambda k: mode_options[k],
        index=0 if st.session_state.mode_key == "classic" else 1,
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

with st.expander(t["how_to_play"]):
    st.markdown(t["rules"])

# 8. Two-Column Main Layout: Left = History, Right = Preview & Controls
col_history, col_control = st.columns([1.2, 1], gap="large")

with col_history:
    st.markdown(f'<div class="section-heading">{t["history_title"]}</div>', unsafe_allow_html=True)
    if not st.session_state.history:
        st.markdown(f'<div class="empty-history">{t["no_history"]}</div>', unsafe_allow_html=True)
    else:
        for idx, entry in enumerate(st.session_state.history, start=1):
            orbs_html = "".join(
                f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff55, {COLORS[c][0]} 65%); '
                f'box-shadow:0 0 12px {COLORS[c][0]}88; animation-delay:{i*0.06}s;"></span>'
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
                <div>{orbs_html}</div>
                <div class="feedback-grid">{hints_html}</div>
            </div>
            """, unsafe_allow_html=True)

with col_control:
    if st.session_state.game_over:
        secret_orbs = "".join(
            f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff55, {COLORS[c][0]} 65%); '
            f'box-shadow:0 0 16px {COLORS[c][0]};"></span>'
            for c in st.session_state.secret
        )
        if st.session_state.won:
            st.markdown(
                f'<div class="banner-win">{t["win_msg"].format(n=len(st.session_state.history))}</div>',
                unsafe_allow_html=True
            )
        else:
            st.markdown(f'<div class="banner-lose">{t["lose_msg"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="text-align:center; margin-top:10px;">{secret_orbs}</div>', unsafe_allow_html=True)
    else:
        turns_left = st.session_state.max_turns - len(st.session_state.history)
        st.caption(f'{t["attempts_left"]}: **{turns_left} / {st.session_state.max_turns}**')

        # Preview Altar (Right Column)
        draft = st.session_state.current_draft
        preview_slots = ""
        for i in range(st.session_state.code_len):
            if i < len(draft):
                hex_c = COLORS[draft[i]][0]
                preview_slots += (
                    f'<span class="orb-preview" style="background:radial-gradient(circle at 30% 30%, #ffffff66, {hex_c} 65%); '
                    f'box-shadow:0 0 14px {hex_c}aa;"></span>'
                )
            else:
                preview_slots += '<span class="orb-empty"></span>'

        st.markdown(f"""
        <div class="preview-altar">
            <div class="altar-label">{t["preview_label"]} ({len(draft)}/{st.session_state.code_len})</div>
            <div>{preview_slots}</div>
        </div>
        """, unsafe_allow_html=True)

        # Click-to-Select Color Buttons (No color names!)
        st.markdown(f"<div style='font-size:0.85rem; color:#B4A2D6; margin-bottom:6px;'>{t['choose_orb']}</div>", unsafe_allow_html=True)
        color_cols = st.columns(4)
        for idx, color_name in enumerate(st.session_state.available_colors):
            _, emoji = COLORS[color_name]
            with color_cols[idx % 4]:
                disabled = len(st.session_state.current_draft) >= st.session_state.code_len
                if st.button(emoji, key=f"btn_{color_name}", use_container_width=True, disabled=disabled):
                    st.session_state.current_draft.append(color_name)
                    st.rerun()

        # Undo / Clear / Submit Action Bar
        st.write("")
        c_undo, c_clear = st.columns(2)
        with c_undo:
            if st.button(t["undo"], use_container_width=True, disabled=len(draft) == 0):
                st.session_state.current_draft.pop()
                st.rerun()
        with c_clear:
            if st.button(t["clear"], use_container_width=True, disabled=len(draft) == 0):
                st.session_state.current_draft = []
                st.rerun()

        st.write("")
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
                st.session_state.game_over = True
                st.session_state.won = True
                st.balloons()
            elif len(st.session_state.history) >= st.session_state.max_turns:
                st.session_state.game_over = True
                st.session_state.won = False
            st.rerun()
