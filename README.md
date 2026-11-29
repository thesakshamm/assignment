# AI Intern Take-Home Assignment

Three parts: a support ticket cleaning pipeline, an API client with error handling, and written answers on prompts, RAG and AI safety.

## Files

```
data/support_tickets.json   input for Task 1
task1_data_pipeline.py      Part 1
task2_api_client.py         Part 2
ANSWERS.md                  Part 3
requirements.txt
```

`data/cleaned_tickets.json` gets created when you run Task 1.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Run everything from the project root, since the file paths are relative.

## Part 1: Ticket pipeline

```bash
python task1_data_pipeline.py
```

It loads the tickets, drops duplicate `ticket_id`s, strips HTML tags from the query text, and removes empty queries. Then it lowercases and tokenizes each query, removes punctuation and stop words, prints the ticket count per category and the top 5 keywords, and saves everything to `data/cleaned_tickets.json`.

NLTK's `punkt` data downloads automatically on the first run, so you need internet that time.

## Part 2: API client

```bash
python task2_api_client.py
```

It fetches posts from jsonplaceholder (10 second timeout), takes the first 5, and turns each into `{doc_id, title, content, word_count}`. It logs when the request starts, succeeds or fails. If anything goes wrong (timeout, no connection, bad status), it logs a warning and returns 2 mock documents so the rest of the program doesn't crash.

To test the fallback, call `fetch_documents("https://jsonplaceholder.typicode.com/wrong-path")` or turn off your internet.



## Assumptions

- `data/support_tickets.json` exists and has `ticket_id`, `query` and `category` columns.
- The stop word list is small on purpose and easy to extend.

## Challenges

- `word_tokenize` crashed until I downloaded the `punkt` data, so I added the download to the top of the script.
- The ticket queries had HTML tags, extra spaces and some empty values, so I cleaned those before tokenizing.
- Timeouts are hard to trigger for real, so I tested the fallback with a wrong URL and with the internet off.

## AI tools

I used an AI assistant to help structure the code and review my answers. I tested everything myself.