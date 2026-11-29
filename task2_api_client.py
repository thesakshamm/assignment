

import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()   
        return response.json()       

    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server.")
    except requests.exceptions.HTTPError as e:
        print(f"Error: Bad HTTP response -> {e}")
    except ValueError:
        print("Error: Response was not valid JSON.")
    except requests.exceptions.RequestException as e:
        print(f"Error: Something went wrong -> {e}")

    return []


def transform_post(post):
    return {
        "doc_id": post["id"],
        "title": post["title"].strip(),
        "content": post["body"].replace("\n", " ").strip(),
        "word_count": len(post["body"].split()),
    }


def main():
    posts = fetch_posts()

    if not posts:
        print("No posts to process.")
        return

    first_five = posts[:5]
    clean_posts = [transform_post(p) for p in first_five]

    for doc in clean_posts:
        print(doc)


if __name__ == "__main__":
    main()