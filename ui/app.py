import streamlit as st

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Student AI Mentor",
    page_icon="🎓",
    layout="wide"
)

# ------------------ Sidebar ------------------
st.sidebar.title("🎓 Student AI Mentor")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "💬 AI Chat",
        "📚 Study Planner",
        "📝 Quiz Generator",
        "📄 Resume Analyzer",
        "🎯 Career Roadmap",
        "📈 Progress Tracker"
    ]
)

st.sidebar.markdown("---")
st.sidebar.write("👤 Student")
st.sidebar.info("Welcome!")

# ------------------ Dashboard ------------------

if menu == "🏠 Dashboard":

    st.title("🎓 Student AI Mentor")

    st.markdown(
        "### Welcome to your AI-Powered Learning Assistant 🚀"
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📚 Courses", "12")

    with col2:
        st.metric("📝 Quizzes", "25")

    with col3:
        st.metric("🎯 Progress", "70%")

    st.divider()

    st.subheader("🔥 Features")

    c1, c2 = st.columns(2)

    with c1:
        st.success("📚 Study Planner")
        st.success("📝 AI Quiz Generator")
        st.success("📄 Resume Analyzer")

    with c2:
        st.success("💬 AI Chatbot")
        st.success("🎯 Career Roadmap")
        st.success("📊 Progress Tracker")

    st.divider()

    st.subheader("📅 Today's Goal")

    st.info("Complete Python Basics")

    progress = 70

    st.progress(progress)

    st.write(f"Progress : {progress}%")

# ------------------ AI Chat ------------------

elif menu == "💬 AI Chat":

    st.title("💬 Student AI Mentor")

    st.write("Ask any academic question and your AI mentor will help you.")

    question = st.text_area(
        "💭 Type your question...",
        height=150,
        placeholder="Example: Explain Machine Learning"
    )

    if st.button("🚀 Ask AI"):

        if question == "":
            st.warning("Please enter a question.")

        else:

            st.chat_message("user").write(question)

            response = """
👋 Hello!

I'm your Student AI Mentor.

This is currently a demo response.

Soon I will help you with:

✅ Python Programming

✅ AI & Machine Learning

✅ Interview Preparation

✅ Career Guidance

✅ Study Planning

✅ Quiz Generation
"""

            st.chat_message("assistant").write(response)
# ------------------ Study Planner ------------------

elif menu == "📚 Study Planner":

    st.title("📚 Smart Study Planner")

    st.write("Generate your daily study schedule.")

    st.divider()

    subjects = st.multiselect(
        "📚 Select Subjects",
        [
            "Python",
            "Machine Learning",
            "Data Structures",
            "DBMS",
            "Operating System",
            "Computer Networks",
            "Mathematics"
        ]
    )

    hours = st.slider(
        "⏰ Study Hours Per Day",
        1, 10, 4
    )

    priority = st.selectbox(
        "⭐ Priority",
        ["High", "Medium", "Low"]
    )

    if st.button("📅 Generate Study Plan"):

        if len(subjects) == 0:
            st.warning("Please select at least one subject.")

        else:

            st.success("Study Plan Generated Successfully!")

            time_per_subject = round(hours / len(subjects), 1)

            st.subheader("📖 Today's Study Plan")

            for subject in subjects:
                st.write(f"✅ {subject} → {time_per_subject} Hours")

            st.info("💧 Take a 10-minute break after every hour.")
# ------------------ Quiz Generator ------------------

elif menu == "📝 Quiz Generator":

    st.title("📝 AI Quiz Generator")

    st.write("Generate practice quizzes for your subjects.")

    topic = st.selectbox(
        "📚 Choose a Subject",
        [
            "Python",
            "Machine Learning",
            "DBMS",
            "Data Structures",
            "Operating System",
            "Computer Networks"
        ]
    )

    difficulty = st.selectbox(
        "🎯 Select Difficulty",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

    if st.button("📝 Generate Quiz"):

        st.success(f"{difficulty} Quiz Generated for {topic}")

        st.subheader("Question 1")

        st.write("What does AI stand for?")

        answer = st.radio(
            "Choose the correct answer:",
            [
                "Artificial Intelligence",
                "Automatic Internet",
                "Artificial Internet",
                "Advanced Interface"
            ]
        )

        if st.button("Submit Answer"):

            if answer == "Artificial Intelligence":
                st.success("✅ Correct Answer!")

            else:
                st.error("❌ Wrong Answer!")
# ------------------ Resume ------------------

# ------------------ Resume Analyzer ------------------

elif menu == "📄 Resume Analyzer":

    st.title("📄 AI Resume Analyzer")

    st.write("Upload your resume for analysis.")

    uploaded_file = st.file_uploader(
        "📄 Upload Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("✅ Resume uploaded successfully!")

        if st.button("🔍 Analyze Resume"):

            st.subheader("📊 Resume Analysis")

            st.metric("Resume Score", "82/100")

            st.success("✅ Strengths")
            st.write("- Good academic background")
            st.write("- Basic Python knowledge")
            st.write("- Interest in AI & Machine Learning")

            st.warning("⚠️ Areas to Improve")
            st.write("- Add more projects")
            st.write("- Include technical skills")
            st.write("- Add GitHub profile")

            st.info("💡 Recommendation")
            st.write(
                "Build 2-3 AI projects and improve your resume with certifications."
            )

# ------------------ Career ------------------

# ------------------ Career Roadmap ------------------

elif menu == "🎯 Career Roadmap":

    st.title("🎯 AI Career Roadmap")

    st.write("Get a personalized career roadmap.")

    year = st.selectbox(
        "🎓 Select Year",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    goal = st.selectbox(
        "🎯 Career Goal",
        [
            "AI Engineer",
            "Data Scientist",
            "Software Developer",
            "Web Developer",
            "Cyber Security"
        ]
    )

    if st.button("🚀 Generate Roadmap"):

        st.success(f"Career Roadmap for {goal}")

        st.subheader("📚 Skills to Learn")

        if goal == "AI Engineer":
            st.write("✅ Python")
            st.write("✅ Machine Learning")
            st.write("✅ Deep Learning")
            st.write("✅ Data Structures")
            st.write("✅ SQL")

        elif goal == "Data Scientist":
            st.write("✅ Python")
            st.write("✅ Statistics")
            st.write("✅ SQL")
            st.write("✅ Pandas")
            st.write("✅ Machine Learning")

        elif goal == "Software Developer":
            st.write("✅ Python / Java")
            st.write("✅ DSA")
            st.write("✅ DBMS")
            st.write("✅ Operating Systems")
            st.write("✅ Git & GitHub")

        elif goal == "Web Developer":
            st.write("✅ HTML")
            st.write("✅ CSS")
            st.write("✅ JavaScript")
            st.write("✅ React")
            st.write("✅ Node.js")

        else:
            st.write("✅ Networking")
            st.write("✅ Linux")
            st.write("✅ Ethical Hacking")
            st.write("✅ Python")
            st.write("✅ Security Tools")

        st.info("💡 Complete one project every month and practice coding regularly.")
# ------------------ Progress ------------------
# ------------------ Progress Tracker ------------------

elif menu == "📈 Progress Tracker":

    st.title("📈 Student Progress Tracker")

    st.write("Track your learning progress.")

    st.metric("📚 Courses Completed", "5")

    st.metric("📝 Quizzes Completed", "12")

    st.metric("🎯 Overall Progress", "70%")

    st.progress(70)

    st.divider()

    st.subheader("📅 Weekly Progress")

    st.write("✅ Monday - Python")

    st.write("✅ Tuesday - DBMS")

    st.write("✅ Wednesday - Machine Learning")

    st.write("🟡 Thursday - Data Structures")

    st.write("⚪ Friday - Pending")

    st.divider()

    st.success("🏆 Keep Learning! You're making great progress.")
