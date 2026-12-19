import streamlit as st
import groq as Groq
st.set_page_config(page_title = "MY_OWN_LLM" , layout = "centered")
st.title("AI interview Assistant")
st.caption("Launched by Thrupthi")
st.caption("this apllication wil give you QnA")   
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"]) 
model = st.selectbox("model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","gpt-oss-20b"])
key = st.secrets['GROQ_API_KEY']
promt =
