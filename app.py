import streamlit as st
from groq import Groq

st.set_page_config(page_title="MY_OWN_LLM", layout="centered")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("👩‍💻 About Me")
    st.divider()

    tab_profile, tab_projects = st.tabs(["👤 Profile", "📁 Projects"])

    # ---------- PROFILE TAB ----------
    with tab_profile:
        st.subheader("M Thrupthi")
        st.caption("AI & ML Student")

        col1, col2 = st.columns(2)
        col1.metric("Department", "AI & ML")
        col2.metric("SGPA", "8.3")

        st.divider()
        st.markdown("**🎓 Skill Lab Learning**")
        st.markdown("""
- Artificial Intelligence
- Machine Learning
- Deep Learning
- CNN
- LLM
""")

    # ---------- PROJECTS TAB ----------
    with tab_projects:
        with st.expander("📊 Machine Learning (hand-written code)", expanded=True):
            st.markdown("""
**Linear Regression**
- Car price prediction
- Salary prediction
- Loan prediction

**Diabetes Analysis**
- Random Forest
- Logistic Regression
- Decision Tree
""")

        with st.expander("🧠 Deep Learning (CNN)"):
            st.markdown("""
- Brain tumor detection
- Lung cancer detection
""")

        with st.expander("🤖 LLM Project"):
            st.markdown("""
**AI Assistant for Interview**
- Groq API
- Streamlit
- Generates interview Q&A by role and difficulty
""")

    st.divider()
    st.caption("Made by Thrupthi 💙")

# ---------------- MAIN PAGE ----------------
st.title("AI Interview Assistant")
st.caption("Launched by Thrupthi")
st.caption("This application will give you Q&A")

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

if st.button("Generate"):
    with st.spinner("Generating questions..."):
        response = client.chat.completions.create(
            model=mymodel,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert and experienced technical interviewer",
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
            temperature=0.3,
        )
    st.write(response.choices[0].message.content)
