# 🎥 YouTube Gemini RAG – Video Question Answering System

## 📌 Overview

**YouTube Gemini RAG** is an AI-powered application that allows users to ask questions about YouTube videos and receive contextually relevant answers based on the video's transcript.

The project uses **Retrieval-Augmented Generation (RAG)** to extract a YouTube transcript, split it into smaller chunks, convert those chunks into vector embeddings, and store them in a FAISS vector database. When a user asks a question, the system retrieves the most relevant transcript sections and uses Google's Gemini model to generate an answer.

Instead of relying on general knowledge, the system answers questions using the content of the selected video transcript.

---

## ✨ Features

- 🎬 Accepts YouTube video URLs or video IDs.
- 📝 Automatically extracts English transcripts.
- ✂️ Splits transcripts into smaller chunks for efficient processing.
- 🧠 Generates vector embeddings using Google Gemini.
- 🗄️ Stores embeddings in a FAISS vector database.
- 🔍 Retrieves relevant transcript chunks using similarity search.
- 🤖 Generates answers using Gemini Flash.
- 💬 Interactive question-answering system.
- 📚 Answers questions using video context rather than unrelated external knowledge.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | AI-powered answer generation |
| Gemini Embeddings | Text embedding generation |
| LangChain | Building the RAG pipeline |
| FAISS | Vector storage and similarity search |
| YouTube Transcript API | Extracting video transcripts |
| python-dotenv | Managing environment variables |

---

## ⚙️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) pipeline.

```text
YouTube Video URL
       │
       ▼
Extract YouTube Video ID
       │
       ▼
Fetch Video Transcript
       │
       ▼
Split Transcript into Chunks
       │
       ▼
Generate Gemini Embeddings
       │
       ▼
Store Embeddings in FAISS
       │
       ▼
User Asks a Question
       │
       ▼
Retrieve Relevant Transcript Chunks
       │
       ▼
Pass Context + Question to Gemini
       │
       ▼
Generate Contextual Answer
```

---

## 📂 Project Structure

```text
YouTube-Gemini-RAG/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/YouTube-Gemini-RAG.git
```

Navigate to the project directory:

```bash
cd YouTube-Gemini-RAG
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Google API Key

Create a `.env` file in the project root directory.

Add the following:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

Obtain your API key through Google AI Studio.

**Never commit your actual API key to GitHub.**

### 5. Run the application

```bash
python main.py
```

---

## 📦 Requirements

Create a `requirements.txt` file with the following dependencies:

```txt
python-dotenv
youtube-transcript-api
langchain-text-splitters
langchain-google-genai
langchain-community
langchain-core
faiss-cpu
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## 🧠 How It Works

### 1. Environment Configuration

The application loads the Google API key from the `.env` file using `python-dotenv`.

It verifies that the API key is available before initializing the AI models.

### 2. YouTube Video ID Extraction

The system extracts the video ID from different YouTube URL formats, including:

- Standard YouTube URLs
- Shortened YouTube URLs
- YouTube Embed URLs
- YouTube Shorts URLs
- Direct video IDs

### 3. Transcript Extraction

The `youtube-transcript-api` library retrieves the English transcript of the selected video.

The transcript is then combined into a single text string for further processing.

### 4. Text Chunking

The transcript is split into smaller chunks using `RecursiveCharacterTextSplitter`.

Configuration:

- **Chunk Size:** 1000 characters
- **Chunk Overlap:** 200 characters

Chunking helps the system process long transcripts efficiently and improves the retrieval of relevant information.

### 5. Embedding Generation

The Google Gemini embedding model converts each transcript chunk into a numerical vector representation.

Model used:

`gemini-embedding-001`

These vectors represent the semantic meaning of the text and allow the system to search for relevant information.

### 6. FAISS Vector Database

The generated embeddings are stored in a FAISS vector database.

FAISS enables efficient similarity search and helps identify transcript chunks that are most relevant to a user's question.

### 7. Retrieval-Augmented Generation

When a user asks a question:

1. The question is passed to the retriever.
2. FAISS searches for the four most relevant transcript chunks.
3. The retrieved chunks are combined into context.
4. The context and question are passed to the Gemini model.
5. Gemini generates an answer based on the retrieved transcript content.

### 8. Interactive Question Answering

Users can continuously ask questions about the video.

The application runs until the user enters:

```text
exit
```

or

```text
quit
```

---

## 💻 Usage

After starting the application:

```text
====================================
     YOUTUBE GEMINI RAG SYSTEM
====================================

Enter YouTube video URL:
```

Enter a YouTube video URL.

Example:

```text
https://www.youtube.com/watch?v=VIDEO_ID
```

After transcript extraction and vector database creation, the system displays:

```text
Video is ready! Ask questions.
```

You can then ask questions such as:

- What are the main topics discussed in the video?
- Explain the concept discussed in the video.
- What examples were given by the speaker?
- Summarize the video.
- What are the key takeaways?

The system retrieves relevant transcript content and generates an answer.

---

## 🔧 Models Used

### Embedding Model

**Google Gemini Embedding**

```python
GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)
```

Used to convert transcript chunks into vector representations.

### Language Model

**Google Gemini Flash**

```python
ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)
```

Used to generate answers based on retrieved transcript context.

---

## 📌 Key Concepts

- **Retrieval-Augmented Generation (RAG):** Combines information retrieval with generative AI to produce context-based answers.
- **Embeddings:** Numerical representations of text that capture semantic meaning.
- **FAISS:** A vector search library used for efficient similarity search.
- **Chunking:** Dividing large text documents into smaller sections.
- **Retriever:** Fetches relevant document chunks based on a query.
- **LangChain:** Framework used to connect embeddings, vector databases, prompts, and language models.

---

## ⚠️ Limitations

- The video must have an accessible transcript.
- The application currently retrieves English transcripts only.
- Videos without available transcripts may not work.
- The quality of answers depends on the quality and completeness of the transcript.
- Google API usage may be subject to rate limits and usage costs.
- The FAISS vector database is created for the current execution and is not persisted between runs.

---

## 🔮 Future Improvements

- Add a web-based interface using Streamlit.
- Support multiple languages.
- Generate automatic video summaries.
- Add timestamp-based answers.
- Store FAISS indexes permanently.
- Support uploading PDFs and other documents.
- Add chat history and conversational memory.
- Display source transcript chunks with timestamps.

---

## 👨‍💻 Author

Developed as an AI-powered YouTube video question-answering project using Retrieval-Augmented Generation (RAG), LangChain, Google Gemini, and FAISS.

---

## 📄 License

This project is intended for educational and research purposes.
