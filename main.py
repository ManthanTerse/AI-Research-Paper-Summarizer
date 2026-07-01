#Research Tool for Summarizing Research Papers using LangChain and HuggingFace

import streamlit as st
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate, load_prompt
from dotenv import load_dotenv


load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Flash",
    task="text-generation",
    max_new_tokens=2048,
    temperature=0.3
)

model = ChatHuggingFace(llm=llm)

st.header("Research Tool") 

paper_input = st.selectbox(
    "Select Research Paper",
    ["Attention Is All You Need", "BERT", "GPT-3", "Word2Vec"]
) 

style_input = st.selectbox(
    "Select Explanation Style",
    ["Simple", "Math Heavy", "Code Oriented", "Intuitive"]
) 

length_input = st.selectbox(
    "Select Explanation Length",
    ["Short", "Medium", "Long"]
) 

template = load_prompt('template.json')

if st.button("Summarize"):
    st.write("Button clicked ✅")

    prompt = template.invoke({
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input
    })

    st.write("Prompt created ✅")

    try:
        st.write("Sending request to model...")
        result = model.invoke(prompt) 
        st.write("Received response ✅")
        st.markdown(result.content)

    except Exception as e:
        st.error(e)