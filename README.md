 
# 🎓 UET Mardan AI Prospectus Guide (RAG Chatbot)

An intelligent **Retrieval-Augmented Generation (RAG)** powered chatbot that helps students query the official university prospectus for accurate academic information.

This assistant answers questions related to:

- Admissions  
- Degree programs  
- Eligibility criteria  
- Fees structure  
- Deadlines  
- Scholarships  
- Faculty details  
- Academic policies  

Built using **Streamlit + LangChain + ChromaDB + HuggingFace Embeddings + OpenRouter LLMs**.

---

## 🚀 Project Overview

University prospectuses are long PDF documents that are difficult to search manually.

Students usually ask repetitive questions like:

- What is the eligibility for BS Software Engineering?
- What are the semester fees?
- What programs are offered?
- What is the admission deadline?

This chatbot solves that problem by converting the university PDF into an AI-powered assistant that answers strictly from official prospectus context.

---

## ✨ Key Features

✅ PDF → Markdown Parsing using **Docling**  
✅ Heading-based Chunking with Metadata  
✅ Persistent Vector Database using **ChromaDB**  
✅ Semantic Search using HuggingFace Embeddings  
✅ History-Aware Conversational Retrieval  
✅ ChatGPT-like Streamlit Chat Interface  
✅ Conversation Memory + Persistent Chat History  
✅ Reset & Clear Controls in Sidebar  
✅ Deployment-ready Modular Code Structure  

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Streamlit Chat Interface]
    B --> C[History-Aware Retriever<br>LangChain]
    C --> D[Chroma Vector Database<br>Prospectus Embeddings]
    D --> E[Relevant Prospectus Chunks]
    E --> F[LLM Answer Generation<br>OpenRouter Model]
    F --> G[Final Answer to Student]
```

---

## 📂 Project Structure

```
uet-prospectus-chatbot/
│
├── app.py                     # Streamlit main application
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
│
├── data/
│   └── prospectus.pdf         # University prospectus source file
│
├── chroma_db/                 # Persistent vectorstore (auto-generated)
│
├── src/
│   ├── ingest.py              # PDF parsing + chunking logic
│   ├── vectorstore.py         # ChromaDB creation/loading
│   ├── rag_chain.py           # History-aware RAG pipeline
│   ├── prompts.py             # Prompt templates
│   └── config.py              # API keys + project settings
│
└── .streamlit/
    └── secrets.toml           # API keys (not pushed to GitHub)
```

---

## ⚙️ Technologies Used

| Component         | Tool                                      |
|------------------|-------------------------------------------|
| UI Framework     | Streamlit                                 |
| LLM Provider     | OpenRouter                                |
| Framework        | LangChain                                 |
| Embeddings       | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector Database  | ChromaDB                                  |
| PDF Parsing      | Docling                                   |
| Memory Support   | History-aware Retriever + Chat History    |

---

## 🔍 How It Works (Step-by-Step)

### 1. Prospectus Parsing
The PDF is converted into Markdown text:

```python
markdown = parse_document(PDF_PATH)
```

### 2. Chunking with Metadata
Markdown is split into meaningful sections and smaller chunks:

```python
docs = chunk_document(markdown)
```

This improves retrieval quality for topics like:
- Admissions
- Fees
- Programs
- Eligibility

### 3. Vectorstore Persistence
Chunks are embedded and stored in ChromaDB:

```python
Chroma.from_documents(...)
```

On future runs, the app loads the existing database:

```python
if vectorstore_exists:
    load_or_create_vectorstore()
```

This prevents rebuilding embeddings every time.

### 4. History-Aware Retrieval
Follow-up questions are supported using LangChain:

```python
create_history_aware_retriever(...)
```

**Example:**

> User: What is the fee?  
> User: What about Software Engineering?

The chatbot understands context automatically.

### 5. Answer Generation (RAG)
Retrieved chunks are injected into the prompt and passed to the LLM:

```python
response = rag_chain.invoke(...)
```

The assistant generates an accurate answer based on the official prospectus.

---

## 💻 Installation & Local Setup

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/uet-prospectus-chatbot.git
cd uet-prospectus-chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API Keys

Create `.streamlit/secrets.toml`:

```toml
HF_TOKEN="your_huggingface_token"
OPENROUTER_API_KEY="your_openrouter_key"

BASE_URL="https://openrouter.ai/api/v1"
MODEL_NAME="arcee-ai/trinity-large-preview:free"
```

### 4. Run the App

```bash
streamlit run app.py
```

---

## ☁️ Deployment on Streamlit Cloud

1. Push the project to GitHub  
2. Go to [Streamlit Cloud](https://streamlit.io/cloud)  
3. Click **New App**  
4. Select your repository  
5. Set main file: `app.py`  
6. Add secrets inside Streamlit Cloud dashboard  
7. Deploy 🎉

---

## 🔮 Future Improvements

- [ ] Upload any university PDF dynamically  
- [ ] Add source citations for every answer  
- [ ] Support multiple universities  
- [ ] Use Pinecone/Qdrant for scalable vector DB  
- [ ] Admin panel for document management  

---

## 👨‍💻 Author

**Muhammad Hammad**  
Software Engineering Student | Full Stack + Generative AI Developer

📧 Email: [your-email@example.com](mailto:your-email@example.com)  
🌐 Portfolio: [your-portfolio-link](https://your-portfolio-link)  
🔗 LinkedIn: [your-linkedin-profile](https://linkedin.com/in/your-profile)

---

## ⭐ Support

If you find this project useful, please give it a ⭐ on GitHub!

---

 