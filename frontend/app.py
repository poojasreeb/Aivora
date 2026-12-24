
import streamlit as st
import tempfile
import os

from backend.document_processor import process_document
from backend.embedding_engine import EmbeddingEngine
from backend.vector_store import VectorStore
from backend.rag_engine import RAGEngine


st.set_page_config(
    page_title="AIVORA",
    page_icon="📚",
    layout="wide"
)


@st.cache_resource
def initialize_system():

    embedding_engine = EmbeddingEngine()

    vector_store = VectorStore(dimension=384)
    rag_engine = RAGEngine(
        vector_store,
        embedding_engine
    )

    return embedding_engine, vector_store, rag_engine


embedding_engine, vector_store, rag_engine = (
    initialize_system()
)


st.title("AIVORA")
st.caption("Upload documents and ask questions using AI.")


if "messages" not in st.session_state:
    st.session_state.messages = []


if "processed_files" not in st.session_state:
    st.session_state.processed_files = set()


with st.sidebar:

    st.header("Document Manager")

    uploaded_files = st.file_uploader(
        "Upload documents",
        type=["pdf", "docx", "png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    if st.button("Process Documents"):

        if uploaded_files:

            for uploaded_file in uploaded_files:

                if uploaded_file.name in st.session_state.processed_files:
                    continue

                temp_path = None

                try:
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=os.path.splitext(
                            uploaded_file.name
                        )[1]
                    ) as temp_file:

                        temp_file.write(
                            uploaded_file.getvalue()
                        )

                        temp_path = temp_file.name

                    pages = process_document(temp_path)

                    chunks = []

                    for page_data in pages:

                        text = page_data["text"].strip()

                        if not text:
                            continue

                        chunks.append({
                            "text": text,
                            "page": page_data["page"],
                            "filename": uploaded_file.name
                        })

                    if not chunks:
                        st.warning(
                            f"No text found in {uploaded_file.name}"
                        )
                        continue

                    texts = [
                        chunk["text"] for chunk in chunks
                    ]

                    embeddings = (
                        embedding_engine.generate_embeddings(
                            texts
                        )
                    )

                    vector_store.add_documents(
                        embeddings,
                        chunks
                    )

                    st.session_state.processed_files.add(
                        uploaded_file.name
                    )

                    st.success(
                        f"Processed: {uploaded_file.name}"
                    )

                except Exception as error:
                    st.error(
                        f"Error processing {uploaded_file.name}: {error}"
                    )

                finally:
                    if temp_path and os.path.exists(temp_path):
                        os.remove(temp_path)

        else:
            st.warning("Upload a document first.")


    st.divider()

    st.subheader("Processed Documents")

    for filename in st.session_state.processed_files:
        st.write("📄", filename)


st.subheader("Chat with your Documents")


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


question = st.chat_input(
    "Ask anything about your documents..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating answer..."):

            try:
                answer = rag_engine.ask(question)

            except Exception as error:
                answer = f"Error: {error}"

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
