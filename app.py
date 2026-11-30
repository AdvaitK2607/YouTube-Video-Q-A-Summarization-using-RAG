import os
import re

from dotenv import load_dotenv

from youtube_transcript_api import YouTubeTranscriptApi

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableLambda
)
from langchain_core.output_parsers import StrOutputParser


# ----------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# ----------------------------------

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file.")


# ----------------------------------
# 2. INITIALIZE GEMINI MODELS
# ----------------------------------

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=GOOGLE_API_KEY
)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=GOOGLE_API_KEY
)


# ----------------------------------
# 3. EXTRACT YOUTUBE VIDEO ID
# ----------------------------------

def extract_video_id(url):

    patterns = [
        r"(?:v=)([a-zA-Z0-9_-]{11})",
        r"youtu\.be/([a-zA-Z0-9_-]{11})",
        r"youtube\.com/embed/([a-zA-Z0-9_-]{11})",
        r"youtube\.com/shorts/([a-zA-Z0-9_-]{11})"
    ]

    for pattern in patterns:
        match = re.search(pattern, url)

        if match:
            return match.group(1)

    if re.fullmatch(r"[a-zA-Z0-9_-]{11}", url):
        return url

    raise ValueError("Invalid YouTube URL or video ID.")


# ----------------------------------
# 4. EXTRACT VIDEO TRANSCRIPT
# ----------------------------------

def get_transcript(video_id):

    print("\nExtracting YouTube transcript...")

    try:
        transcript_data = YouTubeTranscriptApi().fetch(
            video_id,
            languages=["en"]
        )

        transcript = " ".join(
            snippet.text for snippet in transcript_data.snippets
        )

        if not transcript.strip():
            raise ValueError("The video transcript is empty.")

        print("Transcript extracted successfully!")

        return transcript

    except Exception as e:
        raise RuntimeError(
            f"Could not extract transcript: {e}"
        )


# ----------------------------------
# 5. SPLIT TRANSCRIPT INTO CHUNKS
# ----------------------------------

def create_chunks(transcript):

    print("\nSplitting transcript into chunks...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.create_documents([transcript])

    print(f"Created {len(chunks)} chunks.")

    return chunks


# ----------------------------------
# 6. CREATE FAISS VECTOR DATABASE
# ----------------------------------

def create_vector_store(chunks):

    print("\nCreating Gemini embeddings...")

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("FAISS vector database created successfully!")

    return vector_store


# ----------------------------------
# 7. CREATE RAG PIPELINE
# ----------------------------------

def create_rag_chain(vector_store):

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    prompt = PromptTemplate(
        template="""
You are an intelligent YouTube video assistant.

Answer the user's question using ONLY the context
provided from the video transcript.

If the answer is not available in the transcript,
clearly say that the video does not provide
enough information.

Context:
{context}

Question:
{question}

Answer:
""",
        input_variables=["context", "question"]
    )

    def format_docs(retrieved_docs):

        context_text = "\n\n".join(
            doc.page_content for doc in retrieved_docs
        )

        return context_text

    parallel_chain = RunnableParallel({
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough()
    })

    parser = StrOutputParser()

    main_chain = (
        parallel_chain
        | prompt
        | llm
        | parser
    )

    return main_chain


# ----------------------------------
# 8. MAIN APPLICATION
# ----------------------------------

def main():

    print("\n====================================")
    print("     YOUTUBE GEMINI RAG SYSTEM")
    print("====================================")

    url = input("\nEnter YouTube video URL: ").strip()

    try:

        video_id = extract_video_id(url)

        # Extract transcript
        transcript = get_transcript(video_id)

        # Split into chunks
        chunks = create_chunks(transcript)

        # Generate embeddings and FAISS database
        vector_store = create_vector_store(chunks)

        # Create RAG chain
        rag_chain = create_rag_chain(vector_store)

        print("\nVideo is ready! Ask questions.")

        # Interactive question-answering loop
        while True:

            question = input(
                "\nAsk a question (or type 'exit'): "
            ).strip()

            if question.lower() in ["exit", "quit"]:
                print("\nThank you for using Gemini YouTube RAG!")
                break

            if not question:
                continue

            print("\nGemini is generating your answer...\n")

            answer = rag_chain.invoke(question)

            print("ANSWER:")
            print("------------------------------------")
            print(answer)
            print("------------------------------------")

    except Exception as e:

        print(f"\nERROR: {e}")


if __name__ == "__main__":
    main()