# 📄 PDF Summarizer

A clean, modular Streamlit application that summarizes PDF documents using **Google Gemini** via **LangChain**. Upload any PDF and get individual chunk summaries plus one comprehensive final summary — along with document statistics like page count, chunk count, and word count.

---

## Overview

PDF Summarizer extracts text from a PDF, splits it into manageable chunks, summarizes each chunk with Gemini, and then synthesizes all chunk summaries into a single coherent final summary. The project is structured so that UI code (Streamlit) is fully separated from business logic (PDF processing and LLM orchestration), making it easy to extend, test, or reuse.

---

## Features

- 📤 Upload any PDF file directly in the browser
- 📑 Text extraction via LangChain's `PyPDFLoader`
- ✂️ Smart chunking via `RecursiveCharacterTextSplitter`
- 🤖 Per-chunk summarization using the Gemini API through LangChain
- 🧩 Automatic synthesis of one final, comprehensive summary
- 📊 Live statistics: number of pages, number of chunks, total word count
- ⏳ Loading spinner and progress bar during processing
- 🛡️ Graceful handling of corrupted/invalid PDFs
- 🔑 Clear error messages for missing or invalid API keys
- 🧱 Modular codebase: UI, business logic, prompts, and utilities are cleanly separated

---

## Folder Structure

```text
pdf-summarizer/
│── app.py              # Streamlit UI (presentation layer only)
│── summarizer.py        # Core LLM/LangChain summarization logic
│── prompts.py            # Centralized LangChain prompt templates
│── utils.py               # PDF loading, splitting, and helper functions
│── requirements.txt      # Python dependencies
│── README.md              # Project documentation
│── .env.example            # Example environment variable file
│── .gitignore                # Files/folders excluded from version control
│── uploads/                   # Temporary storage for uploaded PDFs
```

---

## Installation

### 1. Clone or download the project

```bash
git clone <your-repo-url>
cd pdf-summarizer
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Activate it:
# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variable Setup

1. Copy the example environment file:

   ```bash
   cp .env.example .env
   ```

2. Open `.env` and add your Gemini API key:

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

The key is loaded automatically via `python-dotenv` when the app starts. **Never commit your `.env` file or hardcode your API key in source code.**

---

## How to Get a Google Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Sign in with your Google account.
3. Click **Create API Key** (select or create a Google Cloud project if prompted).
4. Copy the generated key.
5. Paste it into your `.env` file as shown above.

> Keep your API key private. Treat it like a password — anyone with the key can make requests billed to your account.

---

## Running the Application

Once dependencies are installed and your `.env` file is configured:

```bash
streamlit run app.py
```

This will open the app in your default browser (typically at `http://localhost:8501`).

### Using the app

1. Upload a PDF using the file uploader.
2. Click **Generate Summary**.
3. Watch the progress bar as each chunk is summarized.
4. View the **Final Summary**, expandable **Chunk Summaries**, and document **statistics**.

---

## Example Screenshots

> Replace these placeholders with actual screenshots once you run the app locally.

| Upload & Generate | Final Summary & Stats |
|---|---|
| `screenshots/upload-screen.png` | `screenshots/summary-screen.png` |

---

## Technologies Used

- **Python 3.10+**
- **[Streamlit](https://streamlit.io/)** — web UI framework
- **[LangChain](https://www.langchain.com/)** — orchestration framework (LCEL chains, prompt templates, document loaders/splitters)
- **[langchain-google-genai](https://pypi.org/project/langchain-google-genai/)** — Gemini integration for LangChain
- **[Google Gemini API](https://ai.google.dev/)** — large language model used for summarization
- **[PyPDF](https://pypi.org/project/pypdf/)** — PDF text extraction (used internally by `PyPDFLoader`)
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** — environment variable management

---

## Notes on Implementation

- Summarization uses modern **LangChain Expression Language (LCEL)** chains (`prompt | llm | output_parser`) rather than the deprecated `LLMChain` class.
- The app defaults to the `gemini-2.5-flash` model. Google periodically retires older Gemini model versions — if you ever see a `404 NOT_FOUND` error mentioning a model name, check [ai.google.dev/gemini-api/docs/models](https://ai.google.dev/gemini-api/docs/models) for the current list of supported models and update the `model_name` default in `summarizer.py` (the `get_llm` function) accordingly.
- Uploaded files are stored temporarily in `uploads/` and deleted automatically after processing.
- All error states (corrupted PDFs, missing/invalid API keys, rate limits) are caught and surfaced as clear, user-friendly messages in the UI.

---

## License

This project is provided as-is for educational and personal use. Adapt freely for your own projects.
