# 🩺 Health Insights Agent (HIA)

[![Streamlit](https://img.shields.io/badge/Streamlit-1.42+-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq-Inference-F05A28?style=for-the-badge&logo=fastapi&logoColor=white)](https://groq.com/)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)](https://www.langchain.com/)
[![Supabase](https://img.shields.io/badge/Supabase-Database%20%26%20Auth-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)](https://supabase.com/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

An intelligent, full-stack medical analysis agent that translates complex blood lab reports into structured, accessible health insights. Features automated multi-model AI reasoning, multi-page PDF tabular extraction, and interactive follow-up Q&A powered by Retrieval-Augmented Generation (RAG).

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Environment Configuration](#environment-configuration)
  - [Database Setup](#database-setup)
  - [Running Locally](#running-locally)
- [Deployment](#-deployment)
- [Project Structure](#-project-structure)
- [Medical Disclaimer](#-medical-disclaimer)
- [Author & License](#-author--license)

---

## 💡 Overview

Routine blood work is one of the most common diagnostic tools in modern healthcare, yet lab reports are filled with clinical jargon, reference ranges, and abbreviations that can be difficult for patients to interpret.

**Health Insights Agent (HIA)** bridges this gap by providing:
1. **Clinical Biomarker Interpretation**: Evaluates complete blood counts (CBC), metabolic panels, lipid profiles, thyroid panels, and organ markers against standardized reference ranges.
2. **Personalized Health Risk Categorization**: Synthesizes multi-parameter evidence to assess potential risks (e.g. metabolic syndrome, cardiovascular indicators, anemia, liver/kidney function).
3. **Conversational Follow-Up**: Allows patients to ask follow-up questions directly grounded in their specific report context using a local RAG vector pipeline.

---

## ✨ Key Features

- **Multi-Page PDF & Table Parser**: Intelligent text and table extraction using `pdfplumber` that aggregates tabular lab values across multi-page clinical documents without failing on logo/cover pages.
- **Multi-Model Inference Cascade**: Utilizes Groq's low-latency LPU inference with an automatic fallback hierarchy (`qwen/qwen3.8-27b` → `openai/gpt-oss-120b` → `openai/gpt-oss-20b`) to guarantee high availability and uptime.
- **RAG-Powered Follow-Up Chat**: Follow-up conversations index extracted patient data into a FAISS CPU vector store with `all-MiniLM-L6-v2` embeddings, ensuring answers remain strictly grounded in the uploaded report.
- **Secure Cloud Persistence**: Supabase authentication and PostgreSQL backend securely store user accounts, chat sessions, and timestamped conversation history.
- **Built-in Sample Testing**: Test the complete analysis and conversational pipeline with a single click using pre-loaded standardized blood reports.
- **Daily Usage & Rate Limiting**: Built-in quota tracking with automatic reset windows to prevent abuse and manage API consumption.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[Patient / User] -->|Uploads PDF / Sample Report| B[Streamlit Frontend]
    B --> C[PDF Extraction & Validation Engine]
    C -->|Extracts Tabular Text & Biomarkers| D[Analysis Agent]
    D -->|Cascading Inference| E[Groq LPU Models]
    E -->|Structured Medical Insights| B
    C -->|Report Text Chunks| F[LangChain RAG Pipeline]
    F -->|HuggingFace Embeddings| G[FAISS Vector Store]
    A -->|Follow-up Questions| H[Chat Agent]
    G -->|Context Retrieval| H
    H -->|Grounded Answers| B
    B <--->|Auth & Session History| I[(Supabase PostgreSQL)]
```

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend** | Streamlit (1.42+) | Interactive responsive UI, state management, session handling |
| **Inference Engine** | Groq LPU API | Ultra-low latency LLM inference cascade (`qwen/qwen3.8-27b`, `openai/gpt-oss-120b`) |
| **RAG & Vector Store** | LangChain & FAISS (CPU) | Context chunking, vector indexing, conversational retrieval |
| **Embeddings** | HuggingFace `sentence-transformers` | `all-MiniLM-L6-v2` local semantic embedding generation |
| **Database & Auth** | Supabase (PostgreSQL) | User authentication, chat session metadata, persistent message storage |
| **Document Processing** | PDFPlumber & FileType | PDF structure validation, multi-page text and table extraction |

---

## 🚀 Getting Started

### Prerequisites

- **Python**: Version 3.10, 3.11, or 3.12 installed
- **Supabase Account**: Free project created at [supabase.com](https://supabase.com)
- **Groq API Key**: Free API key generated at [console.groq.com/keys](https://console.groq.com/keys)

---

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Sirivennela04/Health-Insights-Agent.git
   cd Health-Insights-Agent
   ```

2. **Create a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

### Environment Configuration

Create a file named `.streamlit/secrets.toml` in your project root with your credentials:

```toml
# Supabase Configuration
SUPABASE_URL = "https://your-project-id.supabase.co"
SUPABASE_KEY = "your-supabase-service-role-or-anon-key"
SUPABASE_PUBLISHABLE_KEY = "your-publishable-key"
SUPABASE_JWKS_URL = "https://your-project-id.supabase.co/auth/v1/.well-known/jwks.json"

# Groq API Configuration
GROQ_API_KEY = "gsk_your_groq_api_key_here"
```

> **Security Note**: `.streamlit/secrets.toml` is listed in `.gitignore` and must never be committed to public version control.

---

### Database Setup

1. Open your [Supabase Dashboard](https://supabase.com/dashboard) and navigate to the **SQL Editor**.
2. Run the migration script located at `public/db/script.sql`:

```sql
-- Create users table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email TEXT NOT NULL,
    name TEXT,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- Create chat_sessions table
CREATE TABLE chat_sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL,
    title TEXT,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Create chat_messages table
CREATE TABLE chat_messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID NOT NULL,
    content TEXT,
    role TEXT,
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES chat_sessions(id)
);

-- Indexes & constraints
CREATE INDEX idx_chat_sessions_user_id ON chat_sessions(user_id);
CREATE INDEX idx_chat_messages_session_id ON chat_messages(session_id);
ALTER TABLE users ADD CONSTRAINT unique_email UNIQUE (email);
```

3. *(Optional for instant signup)*: Go to **Authentication** → **Providers** → **Email** and toggle off **Confirm email**.

---

### Running Locally

Launch the application:

```bash
python -m streamlit run src/main.py
```

The application will open in your browser at `http://localhost:8501`.

---

## ☁️ Deployment

### Streamlit Community Cloud (Recommended)

1. Push your repository to GitHub:
   ```bash
   git push -u origin main
   ```
2. Go to **[share.streamlit.io](https://share.streamlit.io/)** and sign in with your GitHub account.
3. Click **New app** and configure:
   - **Repository**: `Sirivennela04/Health-Insights-Agent`
   - **Branch**: `main`
   - **Main file path**: `src/main.py`
4. Expand **Advanced settings...** → **Secrets**, and paste the contents of your `.streamlit/secrets.toml`.
5. Click **Deploy!**

---

## 📁 Project Structure

```
Health-Insights-Agent/
├── .streamlit/
│   └── secrets.toml          # App secrets (Supabase, Groq)
├── public/
│   └── db/
│       ├── script.sql        # Supabase database schema
│       └── schema.png        # Entity relationship diagram
├── src/
│   ├── main.py               # Main application entry point & session routing
│   ├── agents/
│   │   ├── analysis_agent.py # Blood report analysis & knowledge base
│   │   ├── chat_agent.py     # RAG conversational retrieval pipeline
│   │   └── model_manager.py # Groq multi-model cascade & fallback logic
│   ├── auth/
│   │   ├── auth_service.py   # Supabase authentication & message persistence
│   │   └── session_manager.py# Client session state & token management
│   ├── components/
│   │   ├── analysis_form.py  # Report upload and patient intake form
│   │   ├── auth_pages.py     # Login and registration interface
│   │   ├── footer.py         # Application footer with responsive styling
│   │   ├── header.py         # Navigation & user profile greeting
│   │   └── sidebar.py        # Chat session management & usage limits
│   ├── config/
│   │   ├── app_config.py     # Application constants & limits
│   │   ├── prompts.py        # Clinical specialist prompts
│   │   └── sample_data.py    # Standardized sample lab report data
│   ├── services/
│   │   └── ai_service.py     # Analysis & chat agent dispatching
│   └── utils/
│       ├── pdf_extractor.py  # Tabular PDF extraction pipeline
│       └── validators.py     # Clinical report keyword & input validation
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── LICENSE                   # MIT License
```

---

## ⚠️ Medical Disclaimer

> **IMPORTANT**: Health Insights Agent (HIA) is designed for **educational and informational purposes only**. It is not a substitute for professional medical advice, clinical diagnosis, or treatment. Always consult with a qualified physician or healthcare provider regarding any questions about a medical condition or lab test results. Never disregard professional medical advice or delay seeking care because of information provided by this application.

---

## 👩‍💻 Author & License

- **Developer**: [Sirivennela Chethireddy](https://github.com/Sirivennela04)
- **License**: Distributed under the [MIT License](LICENSE).
