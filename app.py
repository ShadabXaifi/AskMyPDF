from pathlib import Path
from shutil import rmtree

import streamlit as st

from src.ingest import DocumentIndexer
from src.query import QueryEngine
from src.config import UPLOAD_DIR, VECTOR_DB_DIR
from src.utils import get_document_name


# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="AskMyPDF",
    page_icon="📚",
    layout="wide"
)

# ==========================================================
# Session State
# ==========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "current_pdf" not in st.session_state:
    st.session_state.current_pdf = None

if "engine" not in st.session_state:
    st.session_state.engine = None

# ⭐ NEW
if "loaded_pdf" not in st.session_state:
    st.session_state.loaded_pdf = None


# ==========================================================
# Create Required Directories
# ==========================================================

UPLOAD_DIR.mkdir(exist_ok=True)

VECTOR_DB_DIR.mkdir(exist_ok=True)


# ==========================================================
# Helper Functions
# ==========================================================

def get_all_pdfs():
    """
    Return all uploaded PDFs.
    """

    return sorted(
        UPLOAD_DIR.glob("*.pdf")
    )


def save_uploaded_pdf(uploaded_file):
    """
    Save uploaded PDF.
    """

    pdf_path = UPLOAD_DIR / uploaded_file.name

    with open(pdf_path, "wb") as file:

        file.write(uploaded_file.getbuffer())

    return pdf_path


def is_indexed(pdf_path):

    document_name = get_document_name(str(pdf_path))

    vector_path = VECTOR_DB_DIR / document_name

    return (
        vector_path.exists()
        and
        any(vector_path.iterdir())
    )


def delete_pdf(pdf_path):

    if pdf_path.exists():

        pdf_path.unlink()

    document_name = get_document_name(str(pdf_path))

    vector_path = VECTOR_DB_DIR / document_name

    if vector_path.exists():

        rmtree(vector_path)

    st.session_state.current_pdf = None

    st.session_state.engine = None

    st.session_state.loaded_pdf = None

    st.session_state.messages = []


def load_engine():

    if st.session_state.current_pdf is None:
        return

    st.session_state.engine = QueryEngine(
        st.session_state.current_pdf
    )

    st.session_state.loaded_pdf = (
        st.session_state.current_pdf
    )


# ==========================================================
# Sidebar
# ==========================================================

with st.sidebar:

    st.title("📚 AskMyPDF")

    st.caption(
        "Chat with your PDF using Google Gemini"
    )

    st.divider()

    uploaded_pdf = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_pdf:

        pdf_path = UPLOAD_DIR / uploaded_pdf.name

        # ⭐ Don't overwrite existing PDF

        if not pdf_path.exists():

            pdf_path = save_uploaded_pdf(uploaded_pdf)

            st.success(
                "PDF Uploaded Successfully."
            )

        else:

            st.info(
                "This PDF already exists."
            )

        st.session_state.current_pdf = str(pdf_path)

        st.session_state.engine = None

        st.session_state.loaded_pdf = None

        st.rerun()

    pdf_files = get_all_pdfs()

    if pdf_files:

        st.subheader("📂 Available PDFs")

        default_index = 0

        if st.session_state.current_pdf:

            current = Path(
                st.session_state.current_pdf
            )

            if current in pdf_files:

                default_index = pdf_files.index(
                    current
                )

        selected_pdf = st.selectbox(
            "Choose PDF",
            pdf_files,
            index=default_index,
            format_func=lambda file: file.name
        )

        st.session_state.current_pdf = str(
            selected_pdf
        )

    else:

        selected_pdf = None

        st.info(
            "No uploaded PDFs found."
        )


# ==========================================================
# Sidebar Actions
# ==========================================================

with st.sidebar:

    if selected_pdf:

        st.divider()

        st.success(
            f"📄 Selected PDF\n\n**{selected_pdf.name}**"
        )

        indexed = is_indexed(selected_pdf)

        if indexed:

            st.success("✅ Indexed")

            index_button_text = "🔄 Re-Index Document"

        else:

            st.warning("⚠ Not Indexed")

            index_button_text = "⚡ Index Document"

        # --------------------------------------------------

        if st.button(
            index_button_text,
            use_container_width=True
        ):

            with st.spinner("Indexing PDF..."):

                try:

                    DocumentIndexer(
                        str(selected_pdf)
                    ).index()

                    # Reset Engine
                    st.session_state.engine = None
                    st.session_state.loaded_pdf = None

                    st.success(
                        "✅ Document Indexed Successfully."
                    )

                    st.rerun()

                except Exception as error:

                    st.error(str(error))

        # --------------------------------------------------

        if st.button(
            "🗑 Delete PDF",
            use_container_width=True
        ):

            delete_pdf(selected_pdf)

            st.success(
                "PDF Deleted Successfully."
            )

            st.rerun()

        # --------------------------------------------------

        if st.button(
            "🧹 Clear Chat",
            use_container_width=True
        ):

            st.session_state.messages = []

            st.rerun()


# ==========================================================
# Main UI
# ==========================================================

st.title("📚 AskMyPDF")

st.caption(
    "Ask questions from your uploaded PDFs using Gemini + ChromaDB."
)

st.divider()


# ==========================================================
# Current Document Card
# ==========================================================

if selected_pdf:

    left, right = st.columns([4, 1])

    with left:

        st.info(
            f"📄 Current Document: **{selected_pdf.name}**"
        )

    with right:

        if indexed:

            st.success("Indexed")

        else:

            st.warning("Not Indexed")

else:

    st.warning(
        "Upload a PDF to begin."
    )


st.divider()


# ==========================================================
# Chat History
# ==========================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )


# ==========================================================
# Chat Input
# ==========================================================

question = st.chat_input(
    "Ask anything about your PDF..."
)


# ==========================================================
# Ask Question
# ==========================================================

if question:

    # ------------------------------------------------------
    # No PDF Selected
    # ------------------------------------------------------

    if selected_pdf is None:

        st.warning(
            "Please upload or select a PDF first."
        )

        st.stop()

    # ------------------------------------------------------
    # Not Indexed
    # ------------------------------------------------------

    if not indexed:

        st.warning(
            "Please index this PDF before asking questions."
        )

        st.stop()

    # ------------------------------------------------------
    # Save User Message
    # ------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    # ------------------------------------------------------
    # Lazy Loading
    # ------------------------------------------------------

    if (
        st.session_state.engine is None
        or
        st.session_state.loaded_pdf != st.session_state.current_pdf
    ):

        with st.spinner("Loading document..."):

            try:

                load_engine()

            except Exception as error:

                st.error(str(error))

                st.stop()

    # ------------------------------------------------------
    # Generate Answer
    # ------------------------------------------------------

    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        with st.spinner("Thinking..."):

            try:

                answer = (
                    st.session_state.engine.ask(
                        question
                    )
                )

                message_placeholder.markdown(
                    answer
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except FileNotFoundError:

                st.error(
                    "No vector database found. Please index the selected PDF."
                )

            except ValueError as error:

                st.warning(str(error))

            except Exception as error:

                st.error(
                    f"Unexpected Error:\n\n{error}"
                )


# ==========================================================
# Footer
# ==========================================================

st.divider()

left, center, right = st.columns(3)

with left:

    st.caption("🚀 LangChain")

with center:

    st.caption("📚 ChromaDB")

with right:

    st.caption("🤖 Gemini")