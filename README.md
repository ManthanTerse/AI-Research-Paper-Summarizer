# AI Research Paper Summarizer

An AI-powered web application that generates customizable summaries of research papers using **LangChain, Groq API, Hugging Face, and Streamlit**.

The project also integrates **Prometheus, Grafana, and MLflow** to provide LLM observability, performance monitoring, and experiment tracking as part of Track 4 (Observability for AI) of the Observability Hackathon 2026.

## Features

- **Research Paper Summarization:** Generate summaries of popular AI and ML research papers.
- **Custom Explanation Styles:** Simple, Intuitive, Code-Oriented, and Math Heavy.
- **Adjustable Length:** Short, Medium, and Long summaries.
- **LLM Inference:** Uses Groq API with Llama 3.3 70B.
- **Observability:** Monitor requests, latency, and token consumption using Prometheus and Grafana.
- **Experiment Tracking:** Track model parameters, execution metrics, and generated summaries using MLflow.
- **Interactive Interface:** Streamlit-based UI with streaming responses.

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | Streamlit |
| LLM Framework | LangChain |
| LLM Provider | Groq, Hugging Face |
| Monitoring | Prometheus, Grafana |
| Experiment Tracking | MLflow |
| Infrastructure | Docker, Docker Compose |
| Language | Python 3.12 |

## Project Structure

```text
AI-Research-Paper-Summarizer/
│
├── main.py
├── prompt_template.py
├── template.json
├── prometheus.yml
├── docker-compose.yml
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Application]
    B --> C[Prompt Engineering]
    C --> D[LangChain PromptTemplate]
    D --> E[Groq API]
    E --> F[Generated Summary]
    F --> B

    E --> G[Prometheus Exporter]
    G --> H[Prometheus]
    H --> I[Grafana Dashboard]

    E --> J[MLflow Tracking]
```

--- 

# Screenshots & Demo:

### 1. Streamlit Application

The main interface for selecting research papers, customizing explanation styles, and generating summaries.
![Streamlit Application](images/streamlit_app.png)
![Streamlit Application](images/output.png)

### 2. Grafana Observability Dashboard

Real-time visualization of summarization requests, request distribution, response latency, and token consumption.
![Grafana Dashboard](images/grafana_dashboard.png)

### 3. MLflow Experiment Tracking

Tracks experiment parameters, execution metrics, and generated summary artifacts.
![MLflow Tracking](images/mlflow_tracking.png)
![MLflow Tracking](images/artifacts.png)


### 4. Prometheus Targets

Displays the health status of the application's Prometheus metrics exporter.
![Prometheus Targets](images/prometheus_targets.png)

---

## Observability Architecture

The project uses three tools to monitor and track LLM performance.

### 1. Prometheus

Exposes application metrics on port `8000`.

| Metric | Description |
|---|---|
| `summarizer_requests_total` | Total summarization requests |
| `summarizer_latency_seconds` | Response generation latency |
| `summarizer_tokens_estimated_total` | Estimated token consumption |

### 2. Grafana

Provides dashboards for monitoring:

- Total summarization requests
- Requests by explanation style
- P95 response latency
- Token consumption rate

**Dashboard:** `http://localhost:3000`

### 3. MLflow

Tracks experiments under the `AI_Research_Paper_Summarizer` experiment.

- Parameters: Paper, style, length, and model.
- Metrics: Latency, output character count, and estimated tokens.
- Artifacts: Generated summary text files.

**MLflow UI:** `http://localhost:5000`

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ManthanTerse/AI-Research-Paper-Summarizer.git

cd AI-Research-Paper-Summarizer
```

### 2. Create a Virtual Environment

```bash
python -m venv env

# Windows
.\env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
```

## Running the Application

Start the following services in separate terminals.

**Terminal 1: Prometheus and Grafana**

```bash
docker compose up -d
```

- Prometheus: http://localhost:9090
- Prometheus Targets: http://localhost:9090/targets
- Grafana: http://localhost:3000

**Terminal 2: MLflow**

```bash
python -m mlflow ui --port 5000
```

- MLflow: http://localhost:5000

**Terminal 3: Streamlit Application**

```bash
python -m streamlit run main.py
```

- Application: http://localhost:8501

## Usage

1. Open the Streamlit application.
2. Select a research paper.
3. Choose an explanation style and summary length.
4. Generate the summary.
5. Monitor application metrics through Grafana and Prometheus.
6. View experiment runs and generated artifacts in MLflow.

## Future Improvements

- Support custom research paper PDF uploads.
- Integrate RAG using FAISS or Qdrant.
- Add distributed tracing using OpenTelemetry and Grafana Tempo.
- Integrate centralized logging using Grafana Loki.
- Support PDF export for generated summaries.

## Author

**Manthan Terse**

- GitHub: [ManthanTerse](https://github.com/ManthanTerse)

If you find this project useful, consider giving it a star.