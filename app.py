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
    st.title("🎯 AI Interview Assistant")
    st.caption("Launched by Thrupthi")
    st.divider()

    st.markdown("**📂 Pages**")
    page = st.radio(
        "Go to",
        ["🎯 Interview Assistant", "📖 About Project", "👩‍💻 My Portfolio"],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown("**👩‍💻 About Me**")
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

# =====================================================
# PAGE 1: THE APP
# =====================================================
if page == "🎯 Interview Assistant":
    st.title("🎯 AI Interview Assistant")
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
# PAGE 2: ABOUT THIS PROJECT (only the AI Interview Assistant)
# =====================================================
elif page == "📖 About Project":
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
| 🎈 **Streamlit** | Building the web interface (dropdowns, slider, button, sidebar) |
| ⚡ **Groq API** | Fast access to LLMs (Qwen, GPT-OSS) for generating answers |
| 🐙 **GitHub** | Storing the code and version control |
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
- Building an app with Streamlit
- Managing secrets and code on GitHub
""")

# =====================================================
# PAGE 3: MY PORTFOLIO (as in resume + skill lab)
# =====================================================
elif page == "👩‍💻 My Portfolio":
    st.header(f"👩‍💻 {NAME}")
    st.caption(f"{DEPARTMENT} Student | Shridevi Institute of Engineering & Technology, Tumakuru")

    st.subheader("🎯 Career Objective")
    st.write(
        "Aspiring AI/ML professional with hands-on experience in Python, data analysis "
        "and building user-focused projects. Passionate about automation, data-driven "
        "applications and solving real-world problems. Eager to grow and contribute in a "
        "fast-paced tech environment."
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

    st.subheader("🤝 Soft skills")
    st.write("Communication, Time Management, Public Speaking")

    st.subheader("🧪 Skill Lab: what I learned")
    st.write(
        "In the skill lab I learned **AI, Machine Learning, Deep Learning, CNN and LLM**, "
        "and built these projects with hand-written code:"
    )

    with st.expander("📊 Machine Learning", expanded=True):
        st.markdown("""
**Linear Regression**
- Car price prediction
- Salary prediction
- Loan prediction

**Classification and analysis**
- Diabetes analysis using Random Forest, Logistic Regression and Decision Tree
""")
    with st.expander("🧠 Deep Learning (CNN)"):
        st.markdown("""
- Brain tumor detection using CNN
- Lung cancer detection using CNN
""")
    with st.expander("🤖 LLM"):
        st.markdown("""
**AI Assistant for Interview** using Groq API and Streamlit (this app)
""")

    st.subheader("🚀 Projects")
    with st.expander("AI Interview Assistant (LLM project)"):
        st.write("Python, Groq API, Streamlit and GitHub. Generates interview questions with answers by job role and difficulty.")
    with st.expander("HealAra: AI-powered healthcare intelligence platform"):
        st.write("MERN stack and AI/ML. Remote patient monitoring, vital tracking, health analytics, medication alerts and role-based access for patients, doctors and admins.")
    with st.expander("AquaRoot: AI-based flood safety and emergency navigation"):
        st.write("Python, AI/ML and geospatial algorithms. Uses satellite imagery, weather predictions and Dijkstra's algorithm for safer routing, with sensor-based fall detection, emergency alerts and offline navigation support.")
    with st.expander("AI Study Pal: AI-based learning assistant"):
        st.write("Python, NLP, APIs and Streamlit. Generates summaries, study plans and quizzes with customization and reduced manual work.")
    with st.expander("Benchmark Platform: interactive AI dictionary"):
        st.write("Next.js, React, Tailwind CSS, GSAP, Framer Motion and Three.js. Interactive AI dictionary with 3D visuals and a responsive interface, deployed on Vercel.")
    with st.expander("Web automation projects"):
        st.write("Python and Selenium. Automation scripts and a Google Form filler to reduce manual tasks and improve accuracy.")
    with st.expander("Data analysis projects"):
        st.write("Pandas, NumPy, Matplotlib and Seaborn. Cleaned and analysed data, created visualizations, and collected data using APIs and web scraping.")
    with st.expander("Web scraping and data collection"):
        st.write("BeautifulSoup and Scrapy. Extracted and organized website data when APIs were not available.")
    with st.expander("Face detection system"):
        st.write("Python and OpenCV. Real-time system to detect and track faces in images and videos.")

    st.subheader("🏅 Certifications and achievements")
    st.markdown("""
- Python Basics: HackerRank
- DSA using C++: Simplilearn
- Python for Data Science: Udemy
- AI Tools Workshop: BE10X
- Smart India Hackathon (SIH): AquaRoot shortlisted at the college-level selection stage
""")

    st.subheader("🌐 Languages")
    st.write("English, Hindi, Kannada, Telugu")
