import streamlit as st
from src.generator import compile_quiz_data
from src.database import setup_and_populate_db

@st.cache_resource
def prepare_knowledge_base():
    setup_and_populate_db()

prepare_knowledge_base()

st.set_page_config(page_title="Sports Quiz Agent", page_icon="🏆")
st.title("🏆 AI-Powered Sports Quiz Generator")

st.sidebar.header("Quiz Settings")
sport_choice = st.sidebar.selectbox("Select Sport", ["Cricket", "Football", "Badminton"])
difficulty = st.sidebar.select_slider("Select Difficulty", options=["Easy", "Medium", "Hard"])

if "quiz_data" not in st.session_state:
    st.session_state.update({"quiz_data": None, "quiz_context": None})

if st.sidebar.button("Generate Fresh Quiz", use_container_width=True):
    with st.spinner("Executing RAG Pipeline..."):
        try:
            questions, context_used = compile_quiz_data(sport_choice, difficulty)
            st.session_state.update({"quiz_data": questions, "quiz_context": context_used})
            st.success("Quiz compiled successfully!")
        except Exception as e:
            st.error(f"Generation framework failed: {e}")

if st.session_state.quiz_data:
    for idx, q_obj in enumerate(st.session_state.quiz_data):
        st.markdown(f"**Q{idx+1}. {q_obj['question']}**")
        opts = q_obj["options"]
        selected = st.radio(f"Opts Q{idx+1}", [f"{k}) {v}" for k, v in opts.items()], index=None, key=f"q_{idx}", label_visibility="collapsed")
        
        if selected:
            if selected[0] == q_obj["correct_answer"]:
                st.success(f"🎯 Correct! Answer is {q_obj['correct_answer']}")
            else:
                st.error(f"❌ Incorrect. Correct Answer is {q_obj['correct_answer']}")
            with st.container(border=True):
                st.markdown(f"**Context Explanation:** {q_obj['explanation']}")
        st.markdown("---")

    with st.expander("🔍 Inspect Ground Truth (RAG Context Used)"):
        st.code(st.session_state.quiz_context, language="markdown")