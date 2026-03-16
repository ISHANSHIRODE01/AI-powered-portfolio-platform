# 🚀 AI-Powered Personal Portfolio Platform

[![Next.js](https://img.shields.io/badge/Next.js-15-black?style=for-the-badge&logo=next.js)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-05998b?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4.0-38B2AC?style=for-the-badge&logo=tailwind-css)](https://tailwindcss.com/)
[![Gemini](https://img.shields.io/badge/Google_Gemini-Pro-4285F4?style=for-the-badge&logo=google-gemini)](https://deepmind.google/technologies/gemini/)

> **Elevating Developer Portfolios with Agentic AI and Retrieval Augmented Generation (RAG).**

The **AI-Powered Personal Portfolio Platform** is a sophisticated engineering showcase that transforms manual profile management into an automated, AI-driven experience. By integrating advanced **LLM orchestration**, **vector semantic search**, and **modern full-stack architecture**, this platform doesn't just display projects—it interprets them for recruiters and provides interactive, data-backed insights into a candidate's technical depth.

---

## 🏗️ System Architecture

The platform follows a robust **Decoupled Micro-Architecture** designed for scalability and high performance.

```mermaid
graph TD
    subgraph Frontend [Next.js Client - Vercel]
        UI[Glassmorphic UI / Tailwind 4]
        Dashboard[User Dashboard]
        PublicPage[Public Profile Link]
        Auth[JWT Session Management]
    end

    subgraph Backend [FastAPI Service - AWS/Render]
        API[RESTful API Orchestrator]
        Security[OAuth2 & Passlib Security]
        Parser[GitHub Repository Parser]
        AIEngine[AI Logic Layer]
    end

    subgraph Intelligence [AI & Vector Layer]
        Gemini[Google Gemini Pro - Text Refinement]
        Groq[Llama 3.1 - Ultra-fast RAG Chat]
        FAISS[(FAISS Vector Store - Semantic Search)]
        Embed[Sentence-Transformers - Embeddings]
    end

    subgraph Persistence [Data Tier]
        DB[(PostgreSQL / SQLite - SQLAlchemy)]
        Redis[(Upstash Redis - Session Cache)]
        S3[(Supabase Storage - Assets)]
    end

    %% Flow
    UI --> API
    API --> Security
    API --> Parser
    API --> AIEngine
    AIEngine --> Gemini
    AIEngine --> Groq
    Groq --> FAISS
    Embed --> FAISS
    API --> DB
    API --> Redis
```

---

## ✨ Core Engineering Features

### 🧠 **RAG-Powered AI Interrogator**
Forget static FAQs. This platform implements **Retrieval Augmented Generation (RAG)** using **FAISS** and **LangChain**. Recruiters can talk to an AI clone of the developer, which fetches relevant context from the developer's actual project descriptions and GitHub READMEs to provide evidence-based answers.

### 🤖 **Agentic Description Refinement**
Leveraging **Google Gemini Pro**, the platform analyzes raw technical notes and "agentically" refines them into ATS-optimized, high-impact bullet points. It doesn't just fix grammar—it identifies technical keywords and quantifies achievements.

### 🐙 **GitHub Intelligence Engine**
A custom pipeline that handles:
- **Recursive Repo Analysis**: Detects language distribution, commit frequency, and project complexity.
- **Automated Metadata Extraction**: Instantly populates tech stacks and project impact statements.
- **Async Processing**: Uses Python's `httpx` and `asyncio` for non-blocking repository parsing.

### 🌓 **Next-Gen Aesthetics**
Build with **Tailwind CSS v4** and **Framer Motion**, the UI features:
- **Glassmorpic Dashboard**: A premium, frosted-glass design language.
- **Dynamic Scoring**: Real-time "Portfolio Score" visualization based on data density and skill verification.
- **Theme Persistence**: Smooth transitions between Sleek Dark Mode and Elegant Light Mode.

---

## 🛠️ Tech Stack & Tooling

| Layer | Technologies | Rationale |
| :--- | :--- | :--- |
| **Frontend** | `Next.js 15+`, `React 19`, `Tailwind v4` | High-performance SSR, Turbopack builds, and cutting-edge styling. |
| **Backend** | `FastAPI`, `SQLAlchemy`, `Uvicorn` | Asynchronous, type-safe API with minimal overhead. |
| **AI/ML** | `LangChain`, `FAISS`, `Groq`, `Gemini` | State-of-the-art embedding, vector search, and LLM orchestration. |
| **Database** | `PostgreSQL`, `Supabase`, `SQLite` | Robust relational data and easy integration with cloud services. |
| **DevOps** | `Vercel`, `GitHub Actions`, `Redis` | CI/CD automation and high-speed session caching. |

---

## ⚙️ Engineering Setup

### **1. Environment Configuration**
Clone the repository and create a `.env` file in the `backend/` directory:
```env
GEMINI_API_KEY=your_key
GITHUB_API_KEY=your_key
DATABASE_URL=sqlite:///./portfolio.db
JWT_SECRET=your_secret
```

### **2. Backend Initialization**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### **3. Frontend Initialization**
```bash
cd frontend
npm install
npm run dev
```

---

## 🚀 Performance & ATS Optimization

- **Lighthouse Scores**: Optimized for 95+ performance, accessibility, and SEO.
- **ATS Semantic Structure**: Uses `<article>`, `<section>`, and hierarchical header structures for perfect parsing by recruitment software.
- **Latency**: Sub-500ms response times for AI-enhanced chat via **Groq Llama 3.1**'s inference engine.

---

## 🎯 Strategic Roadmap

- [ ] **Multi-Vector Retrieval**: Support for hybrid BM25 + Vector search for 100% accurate source retrieval.
- [ ] **Interactive Resume Builder**: Export the AI-refined descriptions into PDF format with one click.
- [ ] **GitHub Action Integration**: Automatically update your portfolio whenever you push code to a tracked repo.

## 🤝 Contributing & Support

We follow the **GitHub Flow** for contributions. Please open an issue before submitting a PR.
- **Star the repo** if you find this architecture useful!
- **Feedback?** Find me on [LinkedIn](https://linkedin.com/in/yourprofile).

---
*Architected and Engineered by [Ishan Shirode](https://github.com/ishanshirode)*
