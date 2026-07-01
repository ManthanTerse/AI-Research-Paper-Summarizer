# 📚 AI Research Paper Summarizer

An AI-powered web application that generates intelligent summaries of popular AI research papers using **LangChain**, **Hugging Face**, and **Streamlit**.

Users can customize the explanation style and summary length to better understand complex research papers such as **Attention Is All You Need**, **BERT**, **GPT-3**, and **Word2Vec**.

---

## 🚀 Features

- 📄 Summarize popular AI research papers
- 🎯 Multiple explanation styles
  - Simple
  - Intuitive
  - Code-Oriented
  - Math Heavy
- 📏 Adjustable summary length
  - Short
  - Medium
  - Long
- 🤖 Powered by Large Language Models (LLMs)
- 🎨 Clean and interactive Streamlit interface
- 🔐 Secure API key management using `.env`

---

## 🛠️ Tech Stack

### Languages
- Python

### Frameworks & Libraries
- Streamlit
- LangChain
- Hugging Face
- Python-dotenv

### LLM
- Hugging Face Inference API

---

## 📂 Project Structure

```
AI-Research-Paper-Summarizer/
│
├── main.py
├── prompt_template.py
├── template.json
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## 🏗️ System Architecture

```mermaid
flowchart TD

subgraph User
A["👤 User"]
end

subgraph Frontend
B["🖥️ Streamlit Interface"]
C["📋 Select Research Paper"]
D["🎨 Choose Explanation Style"]
E["📏 Choose Summary Length"]
end

subgraph Prompt_Engineering
F["📄 PromptTemplate"]
G["🔄 Prompt Formatting"]
end

subgraph LangChain
H["🧠 ChatHuggingFace"]
I["⚙️ HuggingFaceEndpoint"]
end

subgraph LLM
J["🤖 Hugging Face Model"]
end

subgraph Output
K["📖 AI Generated Summary"]
L["🖥️ Streamlit Output"]
end

subgraph Environment
M["🔐 .env
API Token"]
end

A --> B
B --> C
B --> D
B --> E

C --> F
D --> F
E --> F

F --> G
G --> H
H --> I
I --> J

M --> I

J --> K
K --> L
L --> A
```

---

## 🚀 Project Workflow

```text
                    ┌────────────────────────────┐
                    │          👤 User           │
                    └─────────────┬──────────────┘
                                  │
                                  ▼
                  ┌──────────────────────────────┐
                  │     🖥️ Streamlit Web App      │
                  │  - Select Research Paper     │
                  │  - Select Style              │
                  │  - Select Length             │
                  └─────────────┬────────────────┘
                                │
                                ▼
                  ┌──────────────────────────────┐
                  │   📄 LangChain PromptTemplate │
                  │  Generates Dynamic Prompt     │
                  └─────────────┬────────────────┘
                                │
                                ▼
                  ┌──────────────────────────────┐
                  │      🧠 LangChain Engine      │
                  │  ChatHuggingFace Wrapper      │
                  └─────────────┬────────────────┘
                                │
                                ▼
                  ┌──────────────────────────────┐
                  │ 🤖 Hugging Face LLM Endpoint  │
                  │   (DeepSeek / GLM / Qwen)     │
                  └─────────────┬────────────────┘
                                │
                                ▼
                  ┌──────────────────────────────┐
                  │    📚 AI Generated Summary    │
                  └─────────────┬────────────────┘
                                │
                                ▼
                    ┌──────────────────────────┐
                    │   🖥️ Streamlit Display    │
                    └──────────────────────────┘
```

--- 


## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/AI-Research-Paper-Summarizer.git

cd AI-Research-Paper-Summarizer
```

---

### Create Virtual Environment

Windows

```bash
python -m venv env
```

Activate

```bash
env\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Create a `.env` file

```env
HUGGINGFACEHUB_API_TOKEN=your_api_key_here
```

---

### Run the application

```bash
streamlit run main.py
```

---

## 💡 How It Works

1. Select a research paper.
2. Choose an explanation style.
3. Select the desired summary length.
4. Click **Summarize**.
5. The application generates a structured AI-powered summary using an LLM.

---

## 📸 Demo

### Home Page

![alt text](<Screenshot 2026-07-01 193335.png>)
![alt text](<Screenshot 2026-07-01 193439.png>)

```
images/home.png
```

---

### Generated Summary

> Add a screenshot here

```
images/output.png
```

---

## 🎯 Example Papers

- Attention Is All You Need
- BERT
- GPT-3
- Word2Vec

---

## 🔮 Future Improvements

- Upload custom research papers (PDF)
- PDF summarization
- Semantic search using embeddings
- Vector Database integration (FAISS/ChromaDB)
- RAG (Retrieval-Augmented Generation)
- Citation generation
- Export summaries as PDF
- Multi-model support (Gemini, Groq, Ollama)

---

## 📚 Concepts Used

- Prompt Engineering
- Prompt Templates
- LangChain
- Large Language Models (LLMs)
- Generative AI
- Streamlit
- Environment Variables

---

## 👨‍💻 Author

**Manthan Terse**

If you found this project helpful, consider giving it a ⭐ on GitHub!