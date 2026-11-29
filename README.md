# AI Intern Take-Home Assignment

This project has three parts: a support ticket data pipeline, a public API client with error handling, and a short written case study.

## Project Structure

```
.
├── data/
│   ├── support_tickets.json      
│   └── cleaned_tickets.json      
├── task1_data_pipeline.py        
├── task2_api_client.py           
├── ANSWERS.md                    
├── requirements.txt
└── README.md
```

## Setup

1. Make sure Python 3.8 or newer is installed.
2. (Optional) Create a virtual environment with the following code:

   
   python -m venv venv
   source venv/bin/activate        # Windows: venv\Scripts\activate


3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

The NLTK tokenizer data (`punkt`, `punkt_tab`) is downloaded automatically the first time you run Task 1, so an internet connection is needed on the first run.

## Part 1: Support Ticket Pipeline

**Run:**

```bash
python task1_data_pipeline.py
```

**What it does:**

1. Loads tickets from `data/support_tickets.json`.
2. Removes duplicate tickets by `ticket_id`, keeping the first one.
3. Cleans the `query` text: strips HTML tags and whitespace, and drops rows with empty queries.
4. Tokenizes each query: lowercases it and removes punctuation and stop words.
5. Prints the ticket count per category and the top 5 keywords.
6. Saves the cleaned data to `data/cleaned_tickets.json`.

## Part 2: API Client

**Run:**

```bash
python task2_api_client.py
```

**What it does:**

- Fetches posts from `https://jsonplaceholder.typicode.com/posts` with a 10-second timeout.
- Keeps the first 5 posts and converts each into `{doc_id, title, content, word_count}`.
- Logs when the request starts, succeeds, or fails, with timestamps.
- Handles timeouts, connection errors, and bad HTTP status codes.
- If anything fails, logs a warning and returns 2 mock documents, so downstream code does not crash.

**Testing the fallback:** call the function with a broken URL, or turn off your internet connection and run the script.

```python
fetch_documents("https://jsonplaceholder.typicode.com/wrong-path")
```

## Assumptions

- `data/support_tickets.json` exists and contains the columns `ticket_id`, `query`, and `category`.
- The stop word list in Task 1 is small and fixed. It is easy to extend in `STOP_WORDS`.