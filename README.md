# ScrapeRAG

A local RAG (retrieval-augmented generation) chatbot. It scrapes a JavaScript-rendered web page with Playwright, stores the content in ChromaDB, and answers questions about it with Llama 3.2, linking to the source.

The current data source is [quotes.toscrape.com/js](https://quotes.toscrape.com/js/), a public site made for scraping practice.

## How it works

```mermaid
flowchart LR
    A[Web page] -->|Playwright| B[faqs.json]
    B -->|all-MiniLM-L6-v2 embeddings| C[(ChromaDB)]
    Q[Your question] --> D[Retrieve top 3 chunks]
    C --> D
    D --> E[Llama 3.2 via Ollama]
    E --> F[Answer + source link]
```

| File | Purpose |
|---|---|
| `scrapper.py` | Scrapes the page and saves it to `faqs.json` |
| `data_handler.py` | Chunks, embeds, stores and retrieves the data |
| `utils.py` | Builds the prompt and calls the model |
| `app.py` | Streamlit chat interface |
| `run.sh` | Runs the whole pipeline in order |

## Setup

You need Python 3 and [Ollama](https://ollama.com).

```bash
git clone https://github.com/abhinavgoyat/scrape-rag.git
cd scrape-rag

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
ollama pull llama3.2
```

## Run

With Ollama running:

```bash
bash run.sh
```

This scrapes the page, builds the database and opens the chat app. Try asking: *"What did Albert Einstein say?"*

## Limitations

- Scrapes one site (all 10 pages, 100 quotes).
- Retrieves only the 3 closest chunks, so answers to "list everything" questions can be incomplete.
- Each question is answered on its own, without earlier chat messages as context.
