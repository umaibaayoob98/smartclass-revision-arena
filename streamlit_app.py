import json
import random
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="SmartClass Revision Arena", page_icon="🏆", layout="wide")

DEFAULT_FILE = Path(__file__).parent / "questions.json"

def load_questions():
    try:
        return json.loads(DEFAULT_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []

if "questions" not in st.session_state:
    st.session_state.questions = load_questions()
if "scores" not in st.session_state:
    st.session_state.scores = {"Team 1": 0, "Team 2": 0, "Team 3": 0, "Team 4": 0}
if "current" not in st.session_state:
    st.session_state.current = None
if "revealed" not in st.session_state:
    st.session_state.revealed = False
if "used" not in st.session_state:
    st.session_state.used = []

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#11152f 0%,#20204b 55%,#351d4a 100%); color:#f8f7ff;}
h1,h2,h3,p,label,div {color:inherit;}
.block-container {padding-top:2rem; max-width:1250px;}
div[data-testid="stMetric"] {background:#282d59; border:1px solid #555b91; padding:14px; border-radius:16px;}
.stButton>button {border-radius:12px; font-weight:700; min-height:44px;}
.question-card {background:#252b55; border:1px solid #59619b; padding:24px; border-radius:18px; margin:12px 0;}
</style>
""", unsafe_allow_html=True)

st.title("🏆 SmartClass — Revision Arena")
st.caption("Teacher-controlled classroom quiz • Display on your smartboard • No student devices or accounts needed")

with st.sidebar:
    st.header("Teacher controls")
    class_names = sorted({q.get("cls", "General") for q in st.session_state.questions})
    class_choice = st.selectbox("Choose class", ["All classes"] + class_names)
    categories = sorted({q.get("cat", "general").title() for q in st.session_state.questions})
    category_choice = st.selectbox("Choose topic", ["All topics"] + categories)
    st.divider()
    st.subheader("Question bank")
    uploaded = st.file_uploader("Import a question bank (.json)", type=["json"])
    if uploaded is not None:
        try:
            imported = json.load(uploaded)
            if not isinstance(imported, list):
                raise ValueError("The JSON file must contain a list of questions.")
            st.session_state.questions = imported
            st.session_state.current = None
            st.session_state.used = []
            st.session_state.revealed = False
            st.success(f"Imported {len(imported)} questions.")
        except Exception as exc:
            st.error(f"Could not import this file: {exc}")
    st.download_button(
        "Download current question bank",
        data=json.dumps(st.session_state.questions, ensure_ascii=False, indent=2),
        file_name="smartclass_questions.json",
        mime="application/json",
        use_container_width=True
    )
    if st.button("Reset scores", use_container_width=True):
        st.session_state.scores = {team: 0 for team in st.session_state.scores}
        st.rerun()
    if st.button("Reset used questions", use_container_width=True):
        st.session_state.used = []
        st.session_state.current = None
        st.session_state.revealed = False
        st.rerun()

filtered = [
    q for q in st.session_state.questions
    if (class_choice == "All classes" or q.get("cls", "General") == class_choice)
    and (category_choice == "All topics" or q.get("cat", "general").title() == category_choice)
]

top = st.columns([2,1,1])
with top[0]:
    st.subheader("Team scoreboard")
with top[1]:
    st.metric("Questions available", len(filtered))
with top[2]:
    st.metric("Questions played", len(st.session_state.used))

score_cols = st.columns(4)
for col, (team, score) in zip(score_cols, st.session_state.scores.items()):
    with col:
        st.metric(team, score)

st.divider()

if not filtered:
    st.warning("There are no questions in this selection. Import a JSON question bank or choose another class/topic.")
else:
    left, right = st.columns([3,1])
    with left:
        if st.button("🎲 Pick a question", type="primary", use_container_width=True):
            remaining = [i for i, q in enumerate(filtered) if q not in st.session_state.used]
            if not remaining:
                st.session_state.used = []
                remaining = list(range(len(filtered)))
            chosen = random.choice(remaining)
            st.session_state.current = filtered[chosen]
            st.session_state.used.append(st.session_state.current)
            st.session_state.revealed = False
            st.rerun()
    with right:
        if st.button("🔄 Clear question", use_container_width=True):
            st.session_state.current = None
            st.session_state.revealed = False
            st.rerun()

    q = st.session_state.current
    if q is None:
        st.info("Press **Pick a question** to begin.")
    else:
        st.markdown('<div class="question-card">', unsafe_allow_html=True)
        st.caption(f'{q.get("cls","General")}  •  {q.get("cat","general").title()}')
        st.markdown(f"## {q.get('q','Question')}")
        st.markdown("</div>", unsafe_allow_html=True)

        options = q.get("a", [])
        if options:
            for idx, option in enumerate(options):
                st.markdown(f"**{chr(65+idx)}.** {option}")
        else:
            st.warning("This question has no answer options.")

        st.write("")
        if not st.session_state.revealed:
            if st.button("👀 Reveal answer", type="primary"):
                st.session_state.revealed = True
                st.rerun()
        else:
            correct = q.get("c")
            if isinstance(correct, int) and 0 <= correct < len(options):
                st.success(f"Correct answer: {chr(65+correct)}. {options[correct]}")
            else:
                st.info("Check the explanation or answer key for this question.")
            if q.get("e"):
                st.write(f"**Explanation:** {q['e']}")

            st.markdown("#### Award a point")
            award_cols = st.columns(4)
            for col, team in zip(award_cols, st.session_state.scores):
                with col:
                    if st.button(f"+1 {team}", key=f"award_{team}_{len(st.session_state.used)}"):
                        st.session_state.scores[team] += 1
                        st.rerun()

st.divider()
st.subheader("🎯 Choose a team")
team_names = list(st.session_state.scores.keys())
selected_team = st.selectbox("Team picker", team_names, label_visibility="collapsed")
if st.button("Select a team"):
    st.session_state.selected_team = selected_team
    st.success(f"Selected: {selected_team}")

st.caption("Teacher tip: Connect your computer to the smartboard. Students can answer verbally or through team discussion; only the teacher operates the controls.")
