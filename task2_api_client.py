# task2_api_client.py

import logging
import requests

URL = "https://jsonplaceholder.typicode.com/posts"

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")

FALLBACK_DOCUMENTS = [
    {"doc_id": 1, "title": "Mock document one",
     "content": "This is a fallback document.", "word_count": 5},
    {"doc_id": 2, "title": "Mock document two",
     "content": "This is another fallback document.", "word_count": 5},
]


def fetch_documents(url=URL):
    logging.info("Request started: %s", url)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        posts = response.json()[:5]

        documents = []
        for post in posts:
            documents.append({
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": post["body"].replace("\n", " ").strip(),
                "word_count": len(post["body"].split()),
            })

        logging.info("Request succeeded: %d documents fetched", len(documents))
        return documents

    except requests.exceptions.Timeout:
        logging.error("Request failed: timeout")
    except requests.exceptions.ConnectionError:
        logging.error("Request failed: connection error")
    except requests.exceptions.HTTPError as e:
        logging.error("Request failed: bad status code (%s)", e)
    except Exception as e:
        logging.error("Request failed: %s", e)

    logging.warning("Returning fallback documents")
    return FALLBACK_DOCUMENTS


#fetch_documents("https://jsonplaceholder.typicode.com/wrong-path") 
if __name__ == "__main__":
    for doc in fetch_documents():
        print(doc)