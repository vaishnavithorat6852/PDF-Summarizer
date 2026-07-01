# 📄 PDF Summarizer 🤖

A clean, modular Streamlit application that summarizes PDF documents using **Google Gemini** via **LangChain**. Upload any PDF and get individual chunk summaries plus one comprehensive final summary — along with document statistics like page count, chunk count, and word count. 📊

---

## 🔍 Overview

PDF Summarizer extracts text from a PDF, splits it into manageable chunks, summarizes each chunk with Gemini, and then synthesizes all chunk summaries into a single coherent final summary. The project is structured so that UI code (Streamlit) is fully separated from business logic (PDF processing and LLM orchestration), making it easy to extend, test, or reuse. 💡

---

## ✨ Features

- 📤 **Upload & Go:** Upload any PDF file directly in the browser.
- 📑 **Text Extraction:** High-quality extraction via LangChain's `PyPDFLoader`.
- ✂️ **Smart Chunking:** Automatic context splitting via `RecursiveCharacterTextSplitter`.
- 🤖 **Gemini AI Summarization:** Per-chunk summarization using the Gemini API.
- 🧩 **Smart Synthesis:** Automatic synthesis of one final, comprehensive summary.
- 📊 **Real-time Statistics:** Displays page count, chunk count, and total word count.
- ⏳ **Visual Progress:** Interactive loading spinner and progress bar during generation.
- 🛡️ **Error Handling:** Graceful handling of corrupted/invalid PDFs.
- 🔑 **API Key Validation:** Clear UI warnings for missing or invalid API keys.
- 🧱 **Modular Architecture:** UI, business logic, prompts, and utilities are cleanly separated.

---

## 📂 Folder Structure

```text
pdf-summarizer/
│── app.py              # 🎨 Streamlit UI (presentation layer only)
│── summarizer.py        # 🧠 Core LLM/LangChain summarization logic
│── prompts.py            # 📝 Centralized LangChain prompt templates
│── utils.py               # 🛠️ PDF loading, splitting, and helper functions
│── requirements.txt      # 📦 Python dependencies
│── README.md              # 📖 Project documentation
│── .env.example            # 🔒 Example environment variable file
│── .gitignore                # 🚫 Files/folders excluded from Git
│── uploads/                   # 📁 Temporary storage for uploaded PDFs
```

---

## 🚀 Installation

### 1️⃣ Clone or download the project
```bash
git clone <your-repo-url>
cd pdf-summarizer
```

### 2️⃣ Create a virtual environment
```bash
python -m venv venv

# Activate it:
# 🍎 macOS / 🐧 Linux
source venv/bin/activate
# 🪟 Windows
venv\Scripts\activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variable Setup

1️⃣ Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2️⃣ Open `.env` and add your Gemini API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

> ⚠️ **Important:** The key is loaded automatically via `python-dotenv` when the app starts. **Never commit your `.env` file or hardcode your API key in source code.** 🚫

---

## 🛠️ How to Get a Google Gemini API Key

1️⃣ Go to **[Google AI Studio](https://aistudio.google.com/app/apikey)**.  
2️⃣ Sign in with your Google account.  
3️⃣ Click **Create API Key** (select or create a Google Cloud project if prompted).  
4️⃣ Copy the generated key.  
5️⃣ Paste it into your `.env` file as shown above.  

---

## 🏃 Running the Application

Once dependencies are installed and your `.env` file is configured:

```bash
streamlit run app.py
```

This will open the app in your default browser (typically at `http://localhost:8501`). 🎈

### 📱 Using the app
1️⃣ Upload a PDF using the file uploader.  
2️⃣ Click **Generate Summary** (primary button).  
3️⃣ Watch the progress bar as each chunk is summarized.  
4️⃣ View the **Final Summary**, expandable **Chunk Summaries**, and document **statistics**.  

---

## 📸 Example Screenshots

| Upload & Generate | Final Summary & Stats |
|---|---|
| `screenshots/upload-screen.png` | `screenshots/summary-screen.png` |

---

## 🛠️ Technologies Used

- **Python 3.10+** 🐍
- **[Streamlit](https://streamlit.io/)** — Web UI framework 🎨
- **[LangChain](https://www.langchain.com/)** — Orchestration framework (LCEL chains, prompt templates, document loaders/splitters) 🦜
- **[langchain-google-genai](https://pypi.org/project/langchain-google-genai/)** — Gemini integration for LangChain 🤖
- **[Google Gemini API](https://ai.google.dev/)** — Large language model used for summarization 🧠
- **[PyPDF](https://pypi.org/project/pypdf/)** — PDF text extraction (used internally by `PyPDFLoader`) 📄
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** — Environment variable management 🔑

---

## 📝 Notes on Implementation

- **LCEL Chains:** Summarization uses modern **LangChain Expression Language (LCEL)** chains (`prompt | llm | output_parser`) rather than the deprecated `LLMChain` class. 🦜
- **Gemini Model:** The app defaults to the `gemini-2.5-flash` model. Google periodically retires older Gemini model versions — if you ever see a `404 NOT_FOUND` error mentioning a model name, check the list of supported models and update the default in `summarizer.py`. 🤖
- **File Cleanup:** Uploaded files are stored temporarily in `uploads/` and deleted automatically after processing. 🧼
- **Robustness:** All error states (corrupted PDFs, missing/invalid API keys, rate limits) are caught and surfaced as clear, user-friendly messages in the UI. 🛡️

---

## 📄 License

This project is provided as-is for educational and personal use. Adapt freely for your own projects. 🎓
