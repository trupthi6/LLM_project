import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant", page_icon="🎯", layout="centered")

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
    st.caption("Made by Thrupthi 💙")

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
# TAB 2: ABOUT THE PROJECT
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
1. The user selects a **job role**, **difficulty** and **number of questions**.
2. The app builds a **prompt** from these choices.
3. The prompt is sent to a **large language model** through the **Groq API**.
4. The model replies with questions and answers.
5. **Streamlit** shows the result on the page.
""")

    st.subheader("🧰 Technologies used")
    st.markdown("""
| Technology | Used for |
|---|---|
| 🐍 **Python** | Main programming language of the project |
| 🎈 **Streamlit** | Building the web interface (dropdowns, slider, button, tabs) |
| ⚡ **Groq API** | Fast access to LLMs (Qwen, GPT-OSS) for generating answers |
| 🐙 **GitHub** | Storing the code and version control |
| ☁️ **Streamlit Cloud** | Deploying the app online from GitHub, with the API key in secrets |
""")

    st.subheader("✨ Features")
    st.markdown("""
- 5 job roles: Python, ML, Data Analyst, Software Engineer, Network Engineer
- 3 difficulty levels: Beginner, Intermediate, Advanced
- Choose 1 to 10 questions
- Choose between different LLM models
- API key kept safe using `st.secrets`
""")

    st.subheader("📚 What I learned from this project")
    st.markdown("""
- Prompt engineering and using system and user messages
- Calling an LLM API from Python
- Building and deploying an app with Streamlit
- Managing secrets and code on GitHub
""")

# =====================================================
# TAB 3: MINI PORTFOLIO
# =====================================================
with tab_portfolio:
    st.header(f"👩‍💻 {NAME}")
    st.write(
        "Aspiring AI/ML professional with hands-on experience in Python, data analysis "
        "and building user-focused projects. Passionate about automation, data-driven "
        "applications and solving real-world problems."
    )

    st.subheader("🎓 Education")
    st.markdown(f"""
- **B.E. in {DEPARTMENT}**: Shridevi Institute of Engineering & Technology, Tumakuru (2024 to 2028), SGPA {SGPA}
- **Pre-University:** Deeksha Vedantu Campus, Bangalore (2022 to 2024), 92.72%
- **School:** Warriors ICSE School, Challakere (2016 to 2022), 84.00%
""")

    st.subheader("💻 Technical skills")
    st.markdown("""
- **Languages:** Python, C++
- **Web:** HTML, CSS, React, Next.js
- **Tools and libraries:** Selenium, OpenCV, Beautiful Soup, Scrapy, GitHub Actions (learning), YAML, N8N
- **Data and visualization:** Pandas, NumPy, Matplotlib, Seaborn, Power BI
- **Concepts:** Machine Learning, NLP basics, OOP, CI/CD basics, data analysis
""")

    st.subheader("🧪 Skill Lab: what I learned")
    st.write("In the skill lab I learned **AI, Machine Learning, Deep Learning, CNN and LLM**, and built these with hand-written code:")

    with st.expander("📊 Machine Learning projects", expanded=True):
        st.markdown("""
**Linear Regression**
- Car price prediction
- Salary prediction
- Loan prediction

**Classification and analysis**
- Diabetes analysis using Random Forest, Logistic Regression and Decision Tree
""")
    with st.expander("🧠 Deep Learning (CNN) projects"):
        st.markdown("""
- Brain tumor detection using CNN
- Lung cancer detection using CNN
""")
    with st.expander("🤖 LLM project"):
        st.markdown("""
- **AI Assistant for Interview** using Groq API and Streamlit (this app)
""")

    st.subheader("🚀 Other projects")
    with st.expander("HealAra: AI healthcare intelligence platform"):
        st.write("MERN stack and AI/ML. Remote patient monitoring, vital tracking, health analytics, medication alerts and role-based access for patients, doctors and admins.")
    with st.expander("AquaRoot: AI flood safety and emergency navigation"):
        st.write("Python, AI/ML and geospatial algorithms. Uses satellite imagery, weather predictions and Dijkstra's algorithm for safer routing. Shortlisted at the college-level Smart India Hackathon selection.")
    with st.expander("AI Study Pal: AI learning assistant"):
        st.write("Python, NLP, APIs and Streamlit. Generates summaries, study plans and quizzes.")
    with st.expander("Benchmark Platform: interactive AI dictionary"):
        st.write("Next.js, React, Tailwind CSS, GSAP, Framer Motion and Three.js. Deployed on Vercel.")
    with st.expander("Face detection, automation and web scraping"):
        st.write("Real-time face detection with OpenCV, Selenium automation and a Google Form filler, data analysis with Pandas, and web scraping with BeautifulSoup and Scrapy.")

    st.subheader("🏅 Certifications and achievements")
    st.markdown("""
- Python Basics: HackerRank
- DSA using C++: Simplilearn
- Python for Data Science: Udemy
- AI Tools Workshop: BE10X
- Smart India Hackathon: AquaRoot shortlisted at college-level selection
""")

    st.subheader("🌐 Languages")
    st.write("English, Hindi, Kannada, Telugu")
