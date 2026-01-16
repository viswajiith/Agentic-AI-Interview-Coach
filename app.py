import streamlit as st
from question_bank import QUESTIONS
from agent.controller import InterviewAgent
from agent.report import generate_report

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(page_title="Agentic AI Interview Coach", layout="centered")
st.title("Agentic AI Interview Coach")

# -------------------------
# Initialize Session State
# -------------------------
if "started" not in st.session_state:
    st.session_state.started = False
if "answers" not in st.session_state:
    st.session_state.answers = []

# -------------------------
# Candidate Selection
# -------------------------
st.subheader("Candidate Selection")

role_options = ["-- Select Job Role --"] + list(QUESTIONS.keys())
type_options = ["-- Select Interview Type --", "HR", "Technical", "Communication"]

selected_role = st.selectbox(
    "Select Job Role",
    role_options,
    disabled=st.session_state.started
)

selected_category = st.selectbox(
    "Select Interview Type",
    type_options,
    disabled=st.session_state.started
)

# -------------------------
# Start Interview
# -------------------------
if not st.session_state.started and st.button("🎯 Confirm & Start Interview"):
    if selected_role.startswith("--") or selected_category.startswith("--"):
        st.error("Please select both Job Role and Interview Type before starting.")
    else:
        # Initialize interview agent and session data
        st.session_state.agent = InterviewAgent(QUESTIONS[selected_role])
        st.session_state.category = selected_category
        st.session_state.role = selected_role
        st.session_state.question_list = QUESTIONS[selected_role][selected_category].copy()
        st.session_state.answers = [""] * len(st.session_state.question_list)
        st.session_state.started = True
        st.success("Interview Started Successfully!")

# -------------------------
# Display Questions & Collect Answers
# -------------------------
if st.session_state.started:
    st.subheader(f"{st.session_state.category} Questions for {st.session_state.role}")

    for idx, question in enumerate(st.session_state.question_list):
        st.write(f"**Q{idx + 1}:** {question}")
        st.session_state.answers[idx] = st.text_area(
            "Your Answer",
            value=st.session_state.answers[idx],
            key=f"answer_{idx}"
        )

    # -------------------------
    # Generate Performance Report
    # -------------------------
    if st.button("Generate Performance Report"):
        agent_feedback = []

        # Evaluate all answers through the agent
        for idx, answer in enumerate(st.session_state.answers):
            question = st.session_state.question_list[idx]
            score, rule_feedback, llm_feedback, mode = st.session_state.agent.process_answer(
                st.session_state.category,
                question,
                answer
            )
            agent_feedback.append(f"Q{idx + 1}: {llm_feedback}")

        # Generate and display final report
        final_report, overall_score = generate_report(st.session_state.agent.memory)
        st.subheader("Performance Report")
        st.write(final_report)
        st.success(f"Overall Score: {overall_score * 20}%")

        # Display agent hints / feedback
        st.divider()
        st.subheader("Agent Feedback / Hints to Improve")
        for hint in agent_feedback:
            st.info(hint)
