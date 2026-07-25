# 🎥 YouTube Video Summarizer & Q&A using RAG

A Retrieval-Augmented Generation (RAG) application that allows users to summarize YouTube videos and ask questions about their content using only the YouTube video ID.

The application extracts the video's transcript, converts it into vector embeddings, stores them in a FAISS vector database, retrieves the most relevant transcript chunks, and uses the OpenAI API to generate accurate, context-aware responses.

---

## 🚀 Features

- 📺 Retrieve transcripts directly from a YouTube video using its Video ID
- 📝 Generate concise AI-powered summaries of long videos
- 💬 Ask natural language questions about the video
- 🔍 Semantic search using vector embeddings
- ⚡ Fast Retrieval-Augmented Generation (RAG) pipeline
- 🤖 Context-aware responses powered by OpenAI GPT models

---

## 🛠️ Tech Stack

- **Python**
- **LangChain**
- **OpenAI API (GPT-4o Mini)**
- **OpenAI Embeddings**
- **FAISS**
- **YouTube Transcript API**
- **Jupyter Notebook**

---

## 🏗️ Architecture

```
YouTube Video ID
        │
        ▼
Retrieve Transcript
        │
        ▼
Split Transcript into Chunks
        │
        ▼
Generate Embeddings
(OpenAI Embeddings)
        │
        ▼
Store in FAISS Vector Database
        │
        ▼
User Query
        │
        ▼
Semantic Similarity Search
        │
        ▼
Relevant Transcript Chunks
        │
        ▼
GPT-4o Mini
        │
        ▼
Summary / Answer
```

---

## 📂 Project Workflow

1. Enter a YouTube Video ID.
2. Fetch the transcript of the video.
3. Split the transcript into smaller chunks.
4. Generate embeddings using OpenAI Embeddings.
5. Store embeddings in a FAISS vector database.
6. Retrieve the most relevant chunks based on the user's query.
7. Generate a context-aware response using the OpenAI API.

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/youtube-rag.git
cd youtube-rag
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file and add your OpenAI API key.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## ▶️ Usage

Open the notebook

```bash
jupyter notebook
```

Run all cells and provide:

- YouTube Video ID
- Your question (optional)

Example:

```
Video ID:
dQw4w9WgXcQ

Question:
What are the main topics discussed in this video?
```

---

## 📁 Project Structure

```
youtube-rag/
│
├── rag_using_langchain.ipynb
├── README.md
```

---

## 💡 Example Use Cases

- Summarize educational lectures
- Understand technical conference talks
- Analyze podcasts
- Extract key insights from webinars
- Ask questions without watching the entire video

---

## 🔮 Future Improvements

- Streamlit Web Application
- Chat history and memory
- google chrome plugin
---


---

## ⭐ If you found this project useful, consider giving it a star!
