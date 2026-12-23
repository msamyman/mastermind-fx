import streamlit as st
import random

# 1. Page Config
st.set_page_config(page_title="Arcane Mind", page_icon="🔮", layout="centered")

# 2. Mystical CSS Theme & Animations
st.markdown("""
<style>
    /* Deep Mystical Background */
    .stApp {
        background: radial-gradient(circle at top, #1b1035 0%, #0d0918 55%, #06040b 100%);
        color: #E6DFF5;
    }
    .block-container {
        max-width: 680px;
        padding-top: 1.8rem;
    }

    /* Arcane Title Glow */
    @keyframes arcaneGlow {
        0%   { text-shadow: 0 0 12px #7c3aed, 0 0 24px rgba(124, 58, 237, 0.4); }
        50%  { text-shadow: 0 0 22px #c084fc, 0 0 40px rgba(245, 197, 66, 0.45); }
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
        margin-bottom: 1.4rem;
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

    /* Orbs / Pegs */
    @keyframes popIn {
        0% { transform: scale(0.2); opacity: 0; }
        70% { transform: scale(1.18); }
        100% { transform: scale(1); opacity: 1; }
    }
    .orb {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: inline-block;
        margin-right: 10px;
        border: 2px solid rgba(255, 255, 255, 0.35);
        animation: popIn 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }
    .orb-empty {
        width: 38px;
        height: 38px;
        border-radius: 50%;
        display: inline-block;
        margin: 0 6px;
        border: 2px dashed rgba(192, 132, 252, 0.45);
        background: rgba(255, 255, 255, 0.03);
        box-shadow: inset 0 0 10px rgba(124, 58, 237, 0.25);
    }
    .orb-preview {
        width: 38px;
        height: 38px;
        border-radius: 50%;
        display: inline-block;
        margin: 0 6px;
        border: 2px solid rgba(245, 197, 66, 0.7);
        animation: popIn 0.3s ease-out forwards;
    }

    /* Preview Altar Box */
    .preview-altar {
        background: linear-gradient(145deg, rgba(35, 20, 66, 0.85), rgba(16, 10, 32, 0.9));
        border: 1px solid rgba(245, 197, 66, 0.35);
        border-radius: 18px;
        padding: 14px 20px;
        margin: 12px 0 14px 0;
        text-align: center;
        box-shadow: 0 0 22px rgba(124, 58, 237, 0.22);
    }
    .altar-label {
        font-size: 0.78rem;
        letter-spacing: 2px;
        color: #F5C542;
        text-transform: uppercase;
        margin-bottom: 10px;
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
        background: #F5C542;
        box-shadow: 0 0 10px #F5C542;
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
        border-radius: 12px;
        border: 1px solid rgba(192, 132, 252, 0.35);
        background: rgba(32, 20, 58, 0.8);
        color: #F3E8FF;
        font-weight: 600;
        transition: all 0.25s ease;
    }
    div.stButton > button:hover {
        border-color: #F5C542;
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
        background: linear-gradient(90deg, #6D28D9, #9333EA, #D97706, #7C3AED);
        background-size: 300% 300%;
        animation: shimmer 5s ease infinite;
        border: 1px solid #F5C542;
        color: #FFFFFF;
        font-size: 1.05rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        padding: 0.7rem 1.2rem;
        border-radius: 30px;
        box-shadow: 0 0 20px rgba(168, 85, 247, 0.5);
    }
    div.stButton > button[kind="primary"]:hover {
        box-shadow: 0 0 28px rgba(245, 197, 66, 0.75);
        transform: scale(1.02);
    }

    /* Win / Lose Banners */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.025); }
        100% { transform: scale(1); }
    }
    .banner-win {
        background: linear-gradient(135deg, #4C1D95, #9333EA, #B45309);
        border: 1px solid #F5C542;
        color: #FFF8E7;
        padding: 18px;
        border-radius: 16px;
        text-align: center;
        font-size: 1.25rem;
        font-weight: 700;
        letter-spacing: 1px;
        animation: pulse 2s infinite;
        margin: 14px 0;
        box-shadow: 0 0 25px rgba(245, 197, 66, 0.35);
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

# 3. Mystical Color Palette (Name -> Hex, Emoji)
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

# 4. Initialize Game State
def init_game(difficulty="Classic (4 Orbs, 6 Colors)"):
    if difficulty.startswith("Classic"):
        code_len, color_count, max_turns = 4, 6, 10
    else:
        code_len, color_count, max_turns = 5, 8, 12

    available_colors = list(COLORS.keys())[:color_count]
    st.session_state.difficulty = difficulty
    st.session_state.code_len = code_len
    st.session_state.available_colors = available_colors
    st.session_state.max_turns = max_turns
    st.session_state.secret = [random.choice(available_colors) for _ in range(code_len)]
    st.session_state.history = []
    st.session_state.current_draft = []  # No default color!
    st.session_state.game_over = False
    st.session_state.won = False

if "secret" not in st.session_state:
    init_game()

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

# 5. Header UI
st.markdown('<div class="game-title">🔮 ARCANE MIND</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Unseal the hidden sequence before the stars align</div>', unsafe_allow_html=True)

col_diff, col_reset = st.columns([3, 1])
with col_diff:
    selected_diff = st.selectbox(
        "Mode",
        ["Classic (4 Orbs, 6 Colors)", "Oracle (5 Orbs, 8 Colors)"],
        index=0 if st.session_state.difficulty.startswith("Classic") else 1,
        label_visibility="collapsed"
    )
    if selected_diff != st.session_state.difficulty:
        init_game(selected_diff)
        st.rerun()

with col_reset:
    if st.button("✦ New Ritual", use_container_width=True):
        init_game(st.session_state.difficulty)
        st.rerun()

with st.expander("✧ How to read the runes"):
    st.markdown("""
    - **🟡 Gold rune:** Right orb in the **exact position**.
    - **⚪ Silver rune:** Right orb, **wrong position**.
    - **⚫ Dim rune:** Not present in the sealed sequence.
    - Duplicate orbs *are* allowed in the secret sequence.
    """)

# 6. History Board
for idx, entry in enumerate(st.session_state.history, start=1):
    orbs_html = "".join(
        f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff55, {COLORS[c][0]} 65%); '
        f'box-shadow:0 0 12px {COLORS[c][0]}88; animation-delay:{i*0.06}s;" title="{c}"></span>'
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

# 7. Win / Lose State
if st.session_state.game_over:
    secret_orbs = "".join(
        f'<span class="orb" style="background:radial-gradient(circle at 30% 30%, #ffffff55, {COLORS[c][0]} 65%); '
        f'box-shadow:0 0 16px {COLORS[c][0]};" title="{c}"></span>'
        for c in st.session_state.secret
    )
    if st.session_state.won:
        st.markdown(f'<div class="banner-win">✨ THE SEAL IS BROKEN in {len(st.session_state.history)} attempts! ✨</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="banner-lose">🌑 THE ORACLE REMAINS SILENT — Secret Sequence:</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align:center; margin-bottom:1rem;">{secret_orbs}</div>', unsafe_allow_html=True)
else:
    turns_left = st.session_state.max_turns - len(st.session_state.history)
    st.caption(f"Attempts remaining: **{turns_left} / {st.session_state.max_turns}**")

    # 8. Preview Altar Section (Shows current selected orbs before submit)
    draft = st.session_state.current_draft
    preview_slots = ""
    for i in range(st.session_state.code_len):
        if i < len(draft):
            hex_c = COLORS[draft[i]][0]
            preview_slots += (
                f'<span class="orb-preview" style="background:radial-gradient(circle at 30% 30%, #ffffff66, {hex_c} 65%); '
                f'box-shadow:0 0 14px {hex_c}aa;" title="{draft[i]}"></span>'
            )
        else:
            preview_slots += '<span class="orb-empty"></span>'

    st.markdown(f"""
    <div class="preview-altar">
        <div class="altar-label">✦ Current Sequence Preview ({len(draft)}/{st.session_state.code_len}) ✦</div>
        <div>{preview_slots}</div>
    </div>
    """, unsafe_allow_html=True)

    # 9. Click-to-Select Color Buttons (No dropdown!)
    st.markdown("<div style='font-size:0.85rem; color:#B4A2D6; margin-bottom:6px;'>Choose an orb:</div>", unsafe_allow_html=True)
    color_cols = st.columns(4)
    for idx, color_name in enumerate(st.session_state.available_colors):
        hex_c, emoji = COLORS[color_name]
        with color_cols[idx % 4]:
            disabled = len(st.session_state.current_draft) >= st.session_state.code_len
            if st.button(f"{emoji} {color_name}", key=f"btn_{color_name}", use_container_width=True, disabled=disabled):
                st.session_state.current_draft.append(color_name)
                st.rerun()

    # 10. Undo / Clear / Submit Action Bar
    st.write("")
    c_undo, c_clear, c_submit = st.columns([1, 1, 2.5])

    with c_undo:
        if st.button("↩ Undo", use_container_width=True, disabled=len(draft) == 0):
            st.session_state.current_draft.pop()
            st.rerun()

    with c_clear:
        if st.button("✕ Clear", use_container_width=True, disabled=len(draft) == 0):
            st.session_state.current_draft = []
            st.rerun()

    with c_submit:
        ready = len(draft) == st.session_state.code_len
        if st.button("✦ Cast Sequence ✦", type="primary", use_container_width=True, disabled=not ready):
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
