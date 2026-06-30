from langchain_core.prompts import PromptTemplate

CHUNK_SUMMARY_PROMPT = PromptTemplate(
    input_variables=["chunk_text"],
    template=(
        "You are an expert technical summarizer.\n"
        "Summarize the following section of a document in 3-5 concise "
        "sentences. Focus only on the key facts, arguments, and ideas. "
        "Do not add information that isn't present in the text.\n\n"
        "Section:\n"
        "\"\"\"\n{chunk_text}\n\"\"\"\n\n"
        "Summary:"
    ),
)

FINAL_SUMMARY_PROMPT = PromptTemplate(
    input_variables=["combined_summaries"],
    template=(
        "You are an expert technical writer. Below are summaries of "
        "sequential sections of a single document.\n\n"
        "Combine them into one comprehensive, well-structured summary of "
        "the entire document. Organize it into clear paragraphs, remove "
        "redundancy, and preserve the most important details, conclusions, "
        "and any numerical facts.\n\n"
        "Section summaries:\n"
        "\"\"\"\n{combined_summaries}\n\"\"\"\n\n"
        "Final comprehensive summary:"
    ),
)
