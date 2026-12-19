import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------------- YOUR DETAILS (edit here) ----------------
NAME = "M Thrupthi"
DEPARTMENT = "AI & ML"
SGPA = "8.3"
GITHUB = "https://github.com/trupthi6"

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("👩‍💻 About Me")
    st.subheader(NAME)
    st.caption("Engineering Student | AI & ML Enthusiast")

    col1, col2 = st.columns(2)
    col1.metric("Department", DEPARTMENT)
    col2.metric("SGPA", SGPA)

    st.divider()
    st.markdown("**🔗 Links**")
    st.link_button("GitHub", GITHUB, use_container_width=True)

    st.divider()
    st.markdown("**🛠️ This app is built with**")
    st.markdown("`Python` `Streamlit` `Groq API` `GitHub`")

    st.divider()
    st.caption("Made by Thrupthi 💛")

# ---------------- MAIN PAGE ----------------
st.title("🎯 AI Interview Assistant")
st.caption("Launched by Thrupthi")

tab_app, tab_project, tab_portfolio = st.tabs(
    ["🎯 Interview Assistant", "📖 About Project", "👩‍💻 My Portfolio"]
)

# =====================================================
# TAB 1: THE APP
# =====================================================
with tab_app:
    st.write("Pick a job role and difficulty, and get interview questions with answers.")

    role = st.selectbox(
        "Job role",
        ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"],
    )
    difficulty = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
    mymodel = st.selectbox(
        "Model",
        ["qwen/qwen3-32b", "openai/gpt-oss-120b", "openai/gpt-oss-20b"],
    )
    sliderr = st.slider("Select your no of questions", 1, 10, 5)
    st.write("Selected number of questions:", sliderr)

    key = st.secrets["GROQ_API_KEY"]
    prompt = (
        "Give " + str(sliderr)
        + " frequently asked interview questions with answers for the job role "
        + role + " with " + difficulty + " difficulty level"
    )
    client = Groq(api_key=key)

    if st.button("Generate", type="primary"):
        with st.spinner("Generating questions..."):
            response = client.chat.completions.create(
                model=mymodel,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert and experienced technical interviewer",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.3,
            )
        st.write(response.choices[0].message.content)

# =====================================================
# TAB 2: ABOUT THIS PROJECT (only the AI Interview Assistant)
# =====================================================
with tab_project:
    st.header("📖 About This Project")
    st.write(
        "**AI Interview Assistant** is an LLM-based web app that generates frequently "
        "asked interview questions with answers. You choose the job role, the difficulty "
        "level and the number of questions, and the app creates a practice set instantly."
    )

    st.subheader("⚙️ How it works")
    st.markdown("""
1. The user selects a **job role**, **difficulty** and **number of
