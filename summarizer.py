import os
from dataclasses import dataclass, field
from typing import List

from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import CHUNK_SUMMARY_PROMPT, FINAL_SUMMARY_PROMPT


class APIKeyError(Exception):
    pass


class SummarizationError(Exception):
    pass


@dataclass
class SummaryResult:
    chunk_summaries: List[str] = field(default_factory=list)
    final_summary: str = ""
    num_pages: int = 0
    num_chunks: int = 0
    total_words: int = 0


def get_llm(model_name: str = "gemini-2.5-flash", temperature: float = 0.3) -> ChatGoogleGenerativeAI:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or not api_key.strip():
        raise APIKeyError(
            "GOOGLE_API_KEY is missing. Add it to your .env file "
            "(see .env.example) before running the app."
        )

    try:
        return ChatGoogleGenerativeAI(
            model=model_name,
            temperature=temperature,
            google_api_key=api_key,
        )
    except Exception as exc:
        raise APIKeyError(
            f"Failed to initialize the Gemini model. Verify your API key "
            f"is valid. Details: {exc}"
        ) from exc


def summarize_chunk(llm: ChatGoogleGenerativeAI, chunk_text: str) -> str:
    chain = CHUNK_SUMMARY_PROMPT | llm | StrOutputParser()
    try:
        return chain.invoke({"chunk_text": chunk_text}).strip()
    except Exception as exc:
        _raise_friendly_error(exc)


def summarize_final(llm: ChatGoogleGenerativeAI, chunk_summaries: List[str]) -> str:
    combined_text = "\n\n".join(
        f"Section {i + 1}: {summary}" for i, summary in enumerate(chunk_summaries)
    )
    chain = FINAL_SUMMARY_PROMPT | llm | StrOutputParser()
    try:
        return chain.invoke({"combined_summaries": combined_text}).strip()
    except Exception as exc:
        _raise_friendly_error(exc)


def summarize_document(
    llm: ChatGoogleGenerativeAI,
    page_documents: List[Document],
    chunks: List[Document],
    total_words: int,
    progress_callback=None,
) -> SummaryResult:
    chunk_summaries: List[str] = []

    for i, chunk in enumerate(chunks):
        summary = summarize_chunk(llm, chunk.page_content)
        chunk_summaries.append(summary)
        if progress_callback:
            progress_callback(i + 1, len(chunks))

    final_summary = summarize_final(llm, chunk_summaries)

    return SummaryResult(
        chunk_summaries=chunk_summaries,
        final_summary=final_summary,
        num_pages=len(page_documents),
        num_chunks=len(chunks),
        total_words=total_words,
    )


def _raise_friendly_error(exc: Exception):
    message = str(exc).lower()
    if "api key" in message or "permission" in message or "unauthorized" in message:
        raise APIKeyError(
            "Your Gemini API key appears to be invalid or unauthorized. "
            "Please check it in your .env file."
        ) from exc
    if "quota" in message or "rate limit" in message or "429" in message:
        raise SummarizationError(
            "Gemini API quota or rate limit exceeded. Please wait and try again."
        ) from exc
    raise SummarizationError(f"Summarization failed: {exc}") from exc
