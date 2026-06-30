import streamlit as st
from dotenv import load_dotenv

from summarizer import APIKeyError, SummarizationError, get_llm, summarize_document
from utils import (
    PDFProcessingError,
    cleanup_file,
    count_words,
    load_pdf_documents,
    save_uploaded_file,
    split_documents,
)

load_dotenv()

st.set_page_config(
    page_title="PDF Summarizer",
    page_icon="📄",
    layout="centered",
)


def render_header() -> None:
    st.title("📄 PDF Summarizer")
    st.markdown(
        "Upload a PDF and get a clean, AI-generated summary powered by "
        "**Google Gemini** and **LangChain**. The document is split into "
        "chunks, each chunk is summarized individually, and a final "
        "comprehensive summary is generated from all the pieces."
    )
    st.divider()


def render_stats(num_pages: int, num_chunks: int, total_words: int) -> None:
    col1, col2, col3 = st.columns(3)
    col1.metric("Pages", num_pages)
    col2.metric("Chunks", num_chunks)
    col3.metric("Total Words", f"{total_words:,}")


def render_results(result) -> None:
    render_stats(result.num_pages, result.num_chunks, result.total_words)
    st.divider()

    st.subheader("✨ Final Summary")
    st.markdown(result.final_summary)

    with st.expander(f"📑 View {result.num_chunks} Chunk Summaries"):
        for i, summary in enumerate(result.chunk_summaries, start=1):
            st.markdown(f"**Chunk {i}**")
            st.write(summary)
            st.markdown("---")


def main() -> None:
    render_header()

    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    generate_clicked = st.button("Generate Summary", type="primary", disabled=uploaded_file is None)

    if generate_clicked and uploaded_file is not None:
        saved_path = None
        try:
            with st.spinner("Reading and processing your PDF..."):
                saved_path = save_uploaded_file(uploaded_file)
                page_documents = load_pdf_documents(saved_path)
                total_words = count_words(page_documents)
                chunks = split_documents(page_documents)

            with st.spinner("Initializing Gemini model..."):
                llm = get_llm()

            progress_bar = st.progress(0, text="Summarizing chunks...")

            def update_progress(current: int, total: int) -> None:
                progress_bar.progress(
                    current / total, text=f"Summarizing chunk {current} of {total}..."
                )

            with st.spinner("Generating final summary..."):
                result = summarize_document(
                    llm,
                    page_documents,
                    chunks,
                    total_words,
                    progress_callback=update_progress,
                )

            progress_bar.empty()
            st.success("Summary generated successfully!")
            render_results(result)

        except PDFProcessingError as exc:
            st.error(f"⚠️ PDF Error: {exc}")
        except APIKeyError as exc:
            st.error(f"🔑 API Key Error: {exc}")
        except SummarizationError as exc:
            st.error(f"❌ Summarization Error: {exc}")
        except Exception as exc:
            st.error(f"❌ An unexpected error occurred: {exc}")
        finally:
            cleanup_file(saved_path)


if __name__ == "__main__":
    main()
