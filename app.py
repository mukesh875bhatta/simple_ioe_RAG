import streamlit as st
import random

# Page Config
st.set_page_config(
    page_title="IOE Entrance AI Tutor",
    page_icon="📘",
    layout="wide"
)

# Title
st.title("📘 IOE Entrance Preparation Assistant")
st.write("Your AI-powered study companion for IOE Entrance Exam.")

# Sidebar
st.sidebar.header("⚙️ Settings")

mode = st.sidebar.selectbox(
    "Select Mode",
    ["Chat with AI", "MCQ Practice", "Mock Test", "Progress Report"]
)

subject = st.sidebar.selectbox(
    "Select Subject",
    ["Physics", "Chemistry", "Mathematics", "English", "Mixed"]
)

difficulty = st.sidebar.selectbox(
    "Difficulty Level",
    ["Easy", "Medium", "Hard"]
)

st.sidebar.markdown("---")
st.sidebar.info("📌 Note: This is UI only.")

# ===================== CHAT MODE =====================
if mode == "Chat with AI":
    st.subheader("💬 Chat with IOE AI Tutor")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_input = st.text_input("Ask any IOE Entrance Question:")

    if st.button("Send"):
        if user_input:
            # Temporary dummy response (later replaced by RAG)
            bot_response = f"(Dummy Answer) You asked about: {user_input} in {subject} ({difficulty})"

            st.session_state.chat_history.append(("You", user_input))
            st.session_state.chat_history.append(("AI Tutor", bot_response))

    # Display chat history
    for role, msg in st.session_state.chat_history:
        if role == "You":
            st.markdown(f"🧑 **{role}:** {msg}")
        else:
            st.markdown(f"🤖 **{role}:** {msg}")

# ===================== MCQ PRACTICE MODE =====================
elif mode == "MCQ Practice":
    st.subheader("📝 MCQ Practice")

    topic = st.text_input("Enter Topic (Example: Thermodynamics, Integration, Organic Chemistry)")

    num_questions = st.slider("Number of Questions", 5, 50, 10)

    if st.button("Generate MCQs"):
        if topic:
            st.success(f"Generated {num_questions} MCQs on **{topic}** (Dummy Output)")

            for i in range(1, num_questions + 1):
                st.write(f"**Q{i}.** What is the correct option for {topic}?")
                options = ["Option A", "Option B", "Option C", "Option D"]
                st.radio(f"Choose Answer for Q{i}:", options, key=f"mcq_{i}")

        else:
            st.warning("⚠️ Please enter a topic first!")

# ===================== MOCK TEST MODE =====================
elif mode == "Mock Test":
    st.subheader("⏳ IOE Mock Test")

    st.write("This section will simulate a full mock test environment.")

    total_questions = st.slider("Select Number of Questions", 10, 100, 50)

    if st.button("Start Mock Test"):
        st.success("Mock Test Started! (Dummy Mode)")

        for i in range(1, total_questions + 1):
            st.write(f"**Q{i}.** Dummy Question from {subject}?")
            options = ["A", "B", "C", "D"]
            st.radio(f"Answer for Q{i}", options, key=f"mock_{i}")

        st.button("Submit Test")

# ===================== PROGRESS REPORT MODE =====================
elif mode == "Progress Report":
    st.subheader("📊 Progress Report")

    st.write("This will show your performance analytics after mock tests.")

    # Dummy progress
    st.metric("Total Tests Taken", 3)
    st.metric("Average Score", "72%")
    st.metric("Weak Subject", "Chemistry")

    st.progress(0.72)

    st.info("📌 This is a dummy report. Later we will connect real database + results.")

# Footer
st.markdown("---")
st.caption("Developed for IOE Entrance Preparation | RAG Integration Coming Soon 🚀")
