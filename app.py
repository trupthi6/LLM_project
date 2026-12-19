import streamlit as st 
from groq import Groq
st.set_page_config(page_title = "MY_OWN_LLM" , layout = "centered")
st.title("AI interview Assistant")
st.caption("Launched by Thrupthi")
st.caption("this apllication wil give you QnA")   
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"]) 
mymodel = st.selectbox("model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])
sliderr = st.slider("Select your no of questions", 1, 10, 5)
st.write("Selected no number of questions :", sliderr)
key = st.secrets['GROQ_API_KEY']
prompt = "Give " + str(sliderr) + " Frequently asked interview questions with answers for the job role " + role + " with " + difficulty + " difficulty level " 
client = Groq(api_key=key)
if st.button("Generate"):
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
