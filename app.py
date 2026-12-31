import random
import streamlit as st

# =====================================================
# CONFIGURATION
# =====================================================
st.set_page_config(
    page_title="For My Meenu 💗",
    page_icon="💗",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# PERSONAL DETAILS - EDIT THESE
HER_NAME = "Meenu"
YOUR_NAME = "Jawad"

FINAL_LETTER = """
My dearest Meenu, ❤️

I know that not every day is perfect.
Sometimes things get difficult, sometimes you feel low,
and sometimes you just need a little break from everything.

I wish I could take away all the things that make you sad.

But until then, I hope this little corner of happiness
reminds you how special you are.

Never forget that your smile is precious,
your happiness matters, and you deserve all the
beautiful things life has to offer.

You don't have to be happy all the time.
You can have bad days, quiet days, and difficult days too.

Just keep being yourself, my favourite human.

With lots and lots of love,

Your Jawad ❤️
"""

# =====================================================
# THEME
# =====================================================
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,600&family=Kalam:wght@400;700&family=Quicksand:wght@500;600;700&display=swap');

:root { --plum:#57163F; --rose:#C93A6E; --blush:#FFE3EC; --cream:#FFF9FA; --lilac:#E8DAF5; --gold:#D9A441; }

.stApp {
    background:
        radial-gradient(circle at 10% 8%, #FFC9DB 0, transparent 38%),
        radial-gradient(circle at 92% 30%, var(--lilac) 0, transparent 40%),
        radial-gradient(circle at 30% 95%, #FFE0C7 0, transparent 40%),
        var(--cream);
    background-attachment: fixed;
}
.stApp, .stApp p, .stApp button { font-family:'Quicksand', sans-serif; color:var(--plum); }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:720px; padding-top:4rem; padding-bottom:3rem; }
.stApp h1, .stApp h2, .stApp h3 {
    font-family:'Fraunces', serif !important; color:var(--plum) !important; text-align:center;
}
.stApp h1 { font-style:italic; font-size:clamp(2rem, 7vw, 3rem); line-height:1.2; }

/* Arched hero, like an invitation card with a gold inner frame */
.hero {
    background:rgba(255,255,255,.88);
    padding:44px 24px 28px;
    border-radius:180px 180px 28px 28px;
    text-align:center;
    border:1px solid var(--gold);
    outline:1px solid var(--gold);
    outline-offset:6px;
    margin:8px 6px 18px;
    box-shadow:0 18px 40px rgba(87,22,63,.14);
}
.hero-emoji { font-size:52px; animation:float 3.5s ease-in-out infinite; }
.stApp .hero p { font-size:17px; line-height:1.8; font-weight:600; max-width:44ch; margin:0 auto 12px; }

.card {
    background:rgba(255,255,255,.85); padding:22px; border-radius:22px;
    border-left:6px solid var(--rose); margin:14px 0; text-align:center;
    box-shadow:0 8px 22px rgba(87,22,63,.09);
}

.stButton button {
    background:#fff; border:2px solid #F3A6C0; border-radius:999px;
    min-height:54px; transition:all .25s ease;
    box-shadow:0 4px 0 #F3A6C0;
}
.stButton button p { font-weight:700; font-size:16px; color:inherit; }
.stButton button:hover {
    background:linear-gradient(135deg, var(--rose), #8E2A72);
    border-color:var(--rose); color:#fff; transform:translateY(-2px);
    box-shadow:0 8px 18px rgba(201,58,110,.35);
}
.stButton button:focus-visible { outline:3px solid var(--gold); outline-offset:3px; }
.stButton button:disabled { background:var(--blush); box-shadow:none; transform:none; }

div[data-testid="stProgress"] [role="progressbar"] > div > div { background:var(--blush); }
div[data-testid="stProgress"] [role="progressbar"] > div > div > div {
    background:linear-gradient(90deg, #F58CAF, var(--rose), var(--gold));
}

.stApp .small { text-align:center; font-size:14px; font-weight:700; color:#9B2F62; }
.heart { text-align:center; font-size:36px; letter-spacing:6px; }

/* Ruled writing paper */
.letter {
    background:repeating-linear-gradient(#FFFDF8 0 33px, #F4D5DF 33px 34px);
    border-radius:8px; padding:34px 28px; margin:10px 0;
    border-top:8px solid var(--rose);
    box-shadow:0 16px 36px rgba(87,22,63,.16);
}
.stApp .letter p { font-family:'Kalam', cursive; font-size:18px; line-height:34px; margin:0; }

@keyframes float { 0%,100% {transform:translateY(0);} 50% {transform:translateY(-8px);} }
@media (prefers-reduced-motion: reduce) { .hero-emoji { animation:none; } }
.sticker { display:table; margin:14px auto; padding:8px 22px; font-size:56px;
    background:#fff; border-radius:40px; transform:rotate(-5deg);
    box-shadow:0 8px 20px rgba(87,22,63,.2); }
.stApp .sticker small { display:block; font:700 18px 'Kalam', cursive; text-align:center; }
footer, #MainMenu { visibility:hidden; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# =====================================================
# SESSION STATE AND HELPERS
# =====================================================
defaults = {"stage": 0, "mood": "", "hearts": [], "quiz_index": 0,
            "quiz_answers": [], "gift": "", "reveal_message": False,
            "score": 0, "heart_spots": [], "opened": []}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value, list) else value


def go_to(stage):
    st.session_state.stage = stage
    st.rerun()


def html(code):
    st.markdown(code, unsafe_allow_html=True)


def note(text):
    html(f"<p class='small'>{text}</p>")


def show_progress(step, title):
    st.progress(step / 4)
    note(f"🎮 Level {step} of 4: {title} · 💗 {st.session_state.score}/100 love points")


def show_hero(emoji, title, description):
    # One-line HTML, so Streamlit never shows it as a code block
    paragraphs = "".join(
        f"<p>{' '.join(part.split())}</p>"
        for part in description.strip().split("\n\n")
    )
    html(f'<div class="hero"><div class="hero-emoji">{emoji}</div>'
         f'<h1>{title}</h1>{paragraphs}</div>')


def sticker(picture, words):
    html(f'<div class="sticker">{picture}<small>{words}</small></div>')


# STAGE 0 - WELCOME
if st.session_state.stage == 0:
    html("<div class='heart'>♡ ✧ ♡ ✿ ♡</div>")
    show_hero("🌷💗✨", f"Heyyy, {HER_NAME}!", """
        Someone has created a tiny magical world especially for you.

        A little laughter, a little adventure, some surprises and lots of love.

        Are you ready, Babli? 🥹
    """)
    sticker("👩‍❤️‍👨", "Jawad + Meenu")
    note("A special invitation for a very special girl.")
    if st.button("Enter My Little Pink World 💗", use_container_width=True):
        go_to(2)

# STAGE 2 - HEART HUNT
elif st.session_state.stage == 2:
    show_hero("🧺💖", "Poqsi's Heart Hunt!",
              "Three hearts are hiding behind six flowers. Can you find them all?")

    if not st.session_state.heart_spots:
        st.session_state.heart_spots = random.sample(range(6), 3)
    spots = st.session_state.heart_spots
    opened = st.session_state.opened
    found = sum(i in spots for i in opened)

    html(f"<div class='heart'>{'💗' * found}{'🤍' * (3 - found)}</div>")
    if opened:
        note("Yay, you found a heart! 💗" if opened[-1] in spots
             else "Oops, just a butterfly! Try another one 🦋")

    cols = st.columns(3)
    for i in range(6):
        label = ("💗" if i in spots else "🦋") if i in opened else "🌷"
        with cols[i % 3]:
            if st.button(label, key=f"flower_{i}", disabled=i in opened or found == 3,
                         use_container_width=True):
                opened.append(i)
                st.rerun()

    if found == 3:
        st.balloons()
        sticker("💑", "Together, we found them all")
        note("You matter, you are special and you deserve love ❤️")
        if st.button("Open my secret 💌", use_container_width=True):
            go_to(5)

# STAGE 5 - THE FINAL REVEAL
elif st.session_state.stage == 5:
    html("<div class='heart'>🌹💗🌷💗🌹</div>")
    show_hero("💌✨", "A Little Secret...", """
        Did you enjoy your little adventure?

        Well, there's something you should know...
    """)
    if st.button("Reveal the Secret 💗", use_container_width=True):
        st.session_state.reveal_message = True
        st.balloons()

    if st.session_state.reveal_message:
        html(f'<div class="hero"><div class="hero-emoji">🥹❤️🌷</div>'
             f'<h1>IT WAS ME!</h1><h2>{YOUR_NAME}</h2>'
             '<p>Your Jawad made this little world especially for you.</p>'
             '<p>For my Meenu.<br>For my Meen.<br>For my Poqsi.<br>For my Babli.</p>'
             '<p>All four nicknames, one very special girl. ❤️</p></div>')
        sticker("👩‍❤️‍👨", "You and me")
        st.markdown("### 💌 A Letter From Jawad")
        letter = FINAL_LETTER.strip().replace("\n", "<br>")
        html(f'<div class="letter"><p>{letter}</p></div>')

        show_hero("🌟🤍", "Thank You, 2026", """
            Of everything this year brought me, meeting you is what I'm most thankful for.

            2026 gave me your smile, your company and my favourite human.

            Thank you for coming into my life, Meenu. ❤️
        """)

        sticker("💑", "Us, in 2027 and beyond")
        show_hero("🎆💗🥂", "Happy New Year 2027!", """
            May 2027 bring you good health, a peaceful heart and many reasons to smile.

            May your dreams come closer, your worries grow lighter and your good days be plenty.

            We met in 2026, and I can't wait to make more memories with you in 2027.

            Happy New Year, my Meenu. With love, Jawad ❤️
        """)

        show_hero("🧸💗🌸", "One Last Thing...", """
            You don't have to smile every second. You don't have to pretend everything is okay.

            You are wonderful even on your difficult days.

            I hope this little adventure made you smile, even if just for a moment.

            Sending you the biggest hug ever! ❤️
        """)
        if st.button("Play Again, My Meenu! 💗", use_container_width=True):
            for key in defaults:
                del st.session_state[key]
            st.rerun()

# FOOTER
html("<br><p class='small'>♡ Made with love, pink magic and a little craziness ♡<br>"
     "Especially for one very special girl. 🌷</p>")
