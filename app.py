import streamlit as st
import random
import time

# 1. Page Config
st.set_page_config(page_title="Mastermind FX", page_icon="🧠", layout="centered")

# 2. Custom CSS & Animations
st.markdown("""
<style>
    /* Main Container Polish */
    .block-container {
        max-width: 650px;
        padding-top: 2rem;
    }
    
    /* Animated Title */
    @keyframes glow {
        0% { text-shadow: 0 0 10px #6C63FF; }
        50% { text-shadow: 0 0 25px #00D2FF, 0 0 10px #6C63FF; }
        100% { text-shadow: 0 0 10px #6C63FF; }
    }
    .game-title {
        text-align: center;
        font-size: 2.8rem;
        font-weight: 800;
        color: #FFFFFF;
        animation: glow 3s infinite ease-in-out;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #A0A0B0;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    /* Row Card Animation */
    @keyframes slideIn {
        from { opacity: 0; transform: translateY(-12px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .board-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(30, 32, 44, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 14px;
        padding: 10px 18px;
        margin-bottom: 10px;
        animation: slideIn 0.4s ease-out forwards;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }

    /* Peg Pop Animation */
    @keyframes popIn {
        0% { transform: scale(0.3); opacity: 0; }
        70% { transform: scale(1.15); }
        100% { transform: scale(1); opacity: 1; }
    }
    .peg {
        width: 34px;
        height: 34px;
        border-radius: 50%;
        display: inline-block;
        margin-right: 8px;
        border: 2px solid rgba(255,255,255,0.25);
        box-shadow: inset -4px -4px 8px rgba(0,0,0,0.4), 0 0 8px rgba(255,255,255,0.15);
        animation: popIn 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }

    /* Feedback Pegs (Bulls & Cows) */
    .feedback-grid {
        display: flex;
        gap: 6px;
        background: rgba(0, 0, 0, 0.3);
        padding: 6px 12px;
        border-radius: 20px;
    }
    .hint-peg {
        width: 14px;
        height: 14px;
        border-radius: 50%;
        display: inline-block;
    }
    .hint-exact {
        background: #FF4B4B;
        box-shadow: 0 0 8px #FF4B4B;
    }
    .hint-partial {
        background: #FFFFFF;
        box-shadow: 0 0 6px #FFFFFF;
    }
    .hint-empty {
        background: rgba(255,255,255,0.12);
    }
    .row-num {
        font-weight: bold;
        color: #7D8597;
        width: 32px;
        font-size: 0.95rem;
    }

    /* Win / Lose Banner */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.03); }
        100% { transform: scale(1); }
    }
    .banner-win {
        background: linear-gradient(135deg, #00b09b, #96c93d);
        color: white;
        padding: 18px;
        border-radius: 14px;
        text-align: center;
        font-size: 1.3rem;
        font-weight: bold;
        animation: pulse 1.5s infinite;
        margin: 15px 0;
    }
    .banner-lose {
        background: linear-gradient(135deg, #ff416c, #ff4b2b);
        color: white;
        padding: 18px;
        border-radius: 14px;
        text-align: center;
        font-size: 1.3rem;
        font-weight: bold;
        margin: 15px 0;
    }
</style>
""", unsafe_allow_html=True)

# 3. Color Palette
COLORS = {
    "Red": "#FF4B4B",
    "Blue": "#3B82F6",
    "Green": "#10B981",
    "Yellow": "#F59E0B",
    "Purple": "#8B5CF6",
    "Pink": "#EC4899",
    "Cyan": "#06B6D4",
    "Orange": "#F97316",
}

# 4. Initialize Game State
def init_game(difficulty="Classic (4 pegs, 6 colors)"):
    if difficulty == "Classic (4 pegs, 6 colors)":
        code_len, color_count, max_turns = 4, 6, 10
    else:
        code_len, color_count, max_turns = 5, 8, 12

    available_colors = list(COLORS.keys())[:color_count]
    st.session_state.difficulty = difficulty
    st.session_state.code_len = code_len
    st.session_state.available_colors = available_colors
    st.session_state.max_turns = max_turns
    st.session_state.secret = [random.choice(available_colors) for _ in range(code_len)]
    st.session_state.history = []  # List of dicts: {guess, exact, partial}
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
st.markdown('<div class="game-title">🧠 MASTERMIND FX</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Crack the secret color sequence before turns run out</div>', unsafe_allow_html=True)

# Top Controls Bar
col_diff, col_reset = st.columns([3, 1])
with col_diff:
    selected_diff = st.selectbox(
        "Mode",
        ["Classic (4 pegs, 6 colors)", "Pro (5 pegs, 8 colors)"],
        index=0 if st.session_state.difficulty.startswith("Classic") else 1,
        label_visibility="collapsed"
    )
    if selected_diff != st.session_state.difficulty:
        init_game(selected_diff)
        st.rerun()

with col_reset:
    if st.button("🔄 New Game", use_container_width=True):
        init_game(st.session_state.difficulty)
        st.rerun()

# Legend
with st.expander("How to play"):
    st.markdown("""
    - **🔴 Red dot:** Right color in the **exact right spot**.
    - **⚪ White dot:** Right color, **wrong spot**.
    - **⚫ Empty dot:** Not in the secret code.
    - Duplicate colors *are* allowed in the secret code.
    """)

# 6. Render Guess History Board
for idx, entry in enumerate(st.session_state.history, start=1):
    pegs_html = "".join(
        f'<span class="peg" style="background:{COLORS[c]}; animation-delay:{i*0.06}s;" title="{c}"></span>'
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
        <div>{pegs_html}</div>
        <div class="feedback-grid">{hints_html}</div>
    </div>
    """, unsafe_allow_html=True)

# 7. Win / Lose State
if st.session_state.game_over:
    secret_pegs = "".join(
        f'<span class="peg" style="background:{COLORS[c]};" title="{c}"></span>'
        for c in st.session_state.secret
    )
    if st.session_state.won:
        st.markdown(f'<div class="banner-win">🎉 CODE CRACKED in {len(st.session_state.history)} tries!</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="banner-lose">💥 GAME OVER! Secret Code Was:</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align:center; margin-bottom:1rem;">{secret_pegs}</div>', unsafe_allow_html=True)
else:
    # 8. Input Controls for Current Turn
    turns_left = st.session_state.max_turns - len(st.session_state.history)
    st.caption(f"Attempts remaining: **{turns_left} / {st.session_state.max_turns}**")

    # Preview Row of Selected Colors
    cols = st.columns(st.session_state.code_len)
    current_guess = []
    for i, col in enumerate(cols):
        with col:
            choice = st.selectbox(
                f"Slot {i+1}",
                st.session_state.available_colors,
                key=f"slot_{len(st.session_state.history)}_{i}",
            )
            current_guess.append(choice)
            st.markdown(
                f'<div style="text-align:center; margin-top:4px;">'
                f'<span class="peg" style="background:{COLORS[choice]}; width:38px; height:38px;"></span></div>',
                unsafe_allow_html=True
            )

    st.write("")
    if st.button("🚀 Submit Guess", type="primary", use_container_width=True):
        exact, partial = evaluate_guess(st.session_state.secret, current_guess)
        st.session_state.history.append({
            "guess": current_guess,
            "exact": exact,
            "partial": partial
        })
        if exact == st.session_state.code_len:
            st.session_state.game_over = True
            st.session_state.won = True
            st.balloons()
        elif len(st.session_state.history) >= st.session_state.max_turns:
            st.session_state.game_over = True
            st.session_state.won = False
        st.rerun()
