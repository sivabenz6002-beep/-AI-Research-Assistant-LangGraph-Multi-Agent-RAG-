# 🧠 DocuMind AI – Multi-Agent Research Assistant (LangGraph + RAG)

An advanced **GenAI application** that uses **multi-agent workflows** to analyze documents and answer questions intelligently.

Built with:

* ⚡ Groq (LLM inference)
* 🧠 LangGraph (multi-agent orchestration)
* 🔗 LangChain (RAG pipeline)
* 🌐 Streamlit (interactive UI)

---

## 🚀 Features

* 📄 Upload PDF documents
* 💬 Ask questions like ChatGPT
* 🤖 Multi-agent reasoning system
* 🔍 Retrieval-Augmented Generation (RAG)
* 🧠 Step-by-step AI processing (Planner → Retriever → Analyzer → Summarizer)
* ⚡ Fast responses using Groq

---

## 🧠 Architecture

```text
User Query
   ↓
🧠 Planner Agent
   ↓
🔍 Retriever Agent (FAISS)
   ↓
📊 Analyzer Agent
   ↓
📝 Summarizer Agent (LLM)
   ↓
Final Answer
```

---

## 🧩 Tech Stack

| Component     | Tool                  |
| ------------- | --------------------- |
| LLM           | Groq (LLaMA 3.1)      |
| Orchestration | LangGraph             |
| Framework     | LangChain             |
| UI            | Streamlit             |
| Vector DB     | FAISS                 |
| Embeddings    | Sentence Transformers |

---

## 📁 Project Structure

```bash
ai-research-assistant/
│
├── app.py          # Streamlit UI
├── graph.py        # LangGraph workflow
├── agents.py       # AI agents
├── rag.py          # Vector DB + retriever
├── requirements.txt
└── .env
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/documind-ai.git
cd documind-ai
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add Groq API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

---

## 🧪 How It Works

1. Upload a PDF
2. Text is split into chunks
3. Embeddings are created
4. Stored in FAISS vector database
5. User asks a question
6. LangGraph executes multi-agent flow:

   * Planner → decides strategy
   * Retriever → fetches relevant chunks
   * Analyzer → processes content
   * Summarizer → generates answer
7. Final answer is displayed

---

## ⚠️ Important Notes

* Use supported Groq models:

```bash
llama-3.1-8b-instant
```

* Deprecated models (DO NOT USE):

```bash
llama3-8b-8192
llama3-70b-8192
```

---

## 🐛 Troubleshooting

### ❌ Groq API Error

* Ensure `.env` is created
* Check API key is valid

---

### ❌ ModuleNotFoundError

```bash
pip install --upgrade langchain langchain-community langchain-core langchain-groq
```

---

### ❌ PDF not loading

* Ensure file is valid
* Try smaller file

---

## 🚀 Future Improvements

* 💬 Chat history memory
* 🔴 Real-time streaming responses
* 📂 Multiple PDF support
* 📊 Agent step visualization
* 🌐 Deploy to Hugging Face Spaces

---

## 🧠 What Makes This Project Unique

* Uses **LangGraph (multi-agent system)**
* Combines **RAG + reasoning agents**
* Modular and scalable architecture
* Real-world use case

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve.

---

## 📜 License

This project is open-source and free to use.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---
"# -AI-Research-Assistant-LangGraph-Multi-Agent-RAG-" 
