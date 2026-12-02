import os
import time
import mlflow
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import load_prompt

from prometheus_client import (
    Counter,
    Histogram,
    start_http_server
)

load_dotenv()

st.set_page_config(
    page_title="AI Research Paper Summarizer",
    page_icon="📚",
    layout="wide"
)

mlflow.set_experiment("AI_Research_Paper_Summarizer")

MODEL_NAME = "openai/gpt-oss-120b"


@st.cache_resource
def setup_prometheus():
    start_http_server(8000)

    summarize_requests = Counter(
        "summarizer_requests_total",
        "Total summary requests",
        ["style", "length"]
    )
    summary_latency = Histogram(
        "summarizer_latency_seconds",
        "Time spent generating AI summaries",
        ["style"]
    )
    estimated_tokens = Counter(
        "summarizer_tokens_estimated_total",
        "Estimated token consumption",
        ["token_type"]
    )
    return (summarize_requests,summary_latency,estimated_tokens)
(SUMMARIZE_REQUESTS,SUMMARY_LATENCY,ESTIMATED_TOKENS) = setup_prometheus()


@st.cache_resource
def load_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file")
    return ChatGroq(
        temperature=0.3,
        model=MODEL_NAME,
        groq_api_key=api_key
    )


try:
    llm = load_llm()
except Exception as e:
    st.error(f"LLM initialization failed: {e}")
    st.stop()
template = load_prompt("template.json")


st.title("📚 AI Research Paper Summarizer")
st.write(
    "Summarize research papers using LangChain and Groq."
)
paper_input = st.text_area(
    "Enter the research paper text",
    placeholder="Paste your research paper here...",
    height=250
)

col1, col2 = st.columns(2)
with col1:
    style_input = st.selectbox(
        "Select Explanation Style",
        ["Simple", "Math Heavy", "Code Oriented", "Intuitive"]
    )
with col2:
    length_input = st.selectbox(
        "Select Explanation Length",
        ["Short", "Medium", "Long"]
    )

if st.button("Summarize", type="primary"):
    if not paper_input.strip():
        st.warning("Please enter research paper text first.")
        st.stop()
    try:
        prompt = template.invoke({
            "paper_input": paper_input,
            "style_input": style_input,
            "length_input": length_input
        })
        SUMMARIZE_REQUESTS.labels(
            style=style_input,
            length=length_input
        ).inc()
        st.write("Generating summary...")
        start_time = time.perf_counter()
        with mlflow.start_run(run_name="Paper_Summary"):
            mlflow.log_params({
                "style": style_input,
                "length": length_input,
                "model": MODEL_NAME,
                "paper_char_count": len(paper_input)
            })

            full_response = ""
            response_container = st.empty()
            for chunk in llm.stream(prompt):
                if chunk.content:
                    full_response += str(chunk.content)
                    response_container.markdown(
                        full_response
                    )

            latency = time.perf_counter() - start_time

            input_tokens = len(str(prompt).split()) * 1.3
            output_tokens = len(full_response.split()) * 1.3
            total_tokens = input_tokens + output_tokens

            SUMMARY_LATENCY.labels(
                style=style_input
            ).observe(latency)

            ESTIMATED_TOKENS.labels(
                token_type="prompt"
            ).inc(input_tokens)
            ESTIMATED_TOKENS.labels(
                token_type="completion"
            ).inc(output_tokens)

            mlflow.log_metrics({
                "latency_seconds": latency,
                "output_char_count": len(full_response),
                "estimated_tokens": total_tokens
            })
            mlflow.log_text(
                full_response,
                "summary.txt"
            )
        st.success("Summary generated successfully!")
        st.metric(
            "Generation Latency",
            f"{latency:.2f} seconds"
        )
        st.metric(
            "Estimated Tokens",
            f"{total_tokens:.0f}"
        )
    except Exception as e:
        st.error(f"Summary generation failed: {e}")