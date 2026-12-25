# ScrapeRAG

A local RAG (retrieval-augmented generation) chatbot. It scrapes a JavaScript-rendered web page with Playwright, stores the content in ChromaDB, and answers questions about it with Llama 3.2, linking to the source.

The current data source is [quotes.toscrape.com/js](https://quotes.toscrape.com/js/), a public site made for scraping practice.

![ScrapeRAG answering a question, with source links](screenshots/app.png)

Each answer also shows the quotes it was based on:

![The retrieved quotes panel, showing the five quotes given to the model](screenshots/retrieved.png)

## How it works

```mermaid
flowchart LR
    A[Web page] -->|Playwright| B[faqs.json]
    B -->|all-MiniLM-L6-v2 embeddings| C[(ChromaDB)]
    Q[Your question] --> D[Retrieve top 5 chunks]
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
| `eval.py` | Checks whether the expected quote is retrieved |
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

## Evaluation

After building the database, run:

```bash
python3 eval.py
```

It asks a set of test questions and reports how often the expected quote appears in the retrieved results.

**Current result:** hit rate@5 of 16/20 (80%), meaning the expected quote was among the top 5 retrieved for 16 of 20 test questions.

## Limitations

- Scrapes one site (all 10 pages, 100 quotes).
- Retrieves only the 5 closest chunks, so answers to "list everything" questions can be incomplete.
- Each question is answered on its own, without earlier chat messages as context.

## Changelog

### 26 Dec 2026: Evaluation and screenshots
- Added `eval.py` with 20 retrieval test questions (hit rate@5: 16/20)
- Retrieves 5 chunks per question instead of 3
- Told the model to say "I don't know" when the context has no answer
- Removed debug prints from the app
- Added screenshots, an evaluation section and this changelog to the README

### 25 Dec 2026: Full scrape and retrieved quotes
- Scrapes all 10 pages (100 quotes), with the correct source link for each
- Added a "Retrieved quotes" panel under each answer
- The scraper now runs without opening a browser window

### 25 Dec 2026: First version
- Playwright scraper, ChromaDB storage, Llama 3.2 answers and a Streamlit chat app
