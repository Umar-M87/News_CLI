import requests
import sys

api_key = "43edf6c661bd40738cd5f7f9c866ac2d"
base_url = "https://newsapi.org/v2/top-headlines"
# https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=

def fetch_headlines(country="us", limit=5):
    params = {
        "apiKey": api_key,
        "country": country,
        "pageSize": limit
    }

    response = requests.get(base_url, params=params)

    if response.status_code != 200:
        print("❌ Failed to fetch news")
        sys.exit(1)

    data = response.json()
    return data.get("articles", [])


def display_headlines(articles):
    print("\n📰 Latest News Headlines\n" + "-" * 30)

    for index, article in enumerate(articles, start=1):
        title = article.get("title", "No title")
        source = article.get("source", {}).get("name", "Unknown source")

        print(f"{index}. {title}")
        print(f"   Source: {source}\n")


def main():
    try:
        limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    except ValueError:
        print("⚠️ Please provide a valid number of headlines")
        sys.exit(1)

    articles = fetch_headlines(limit=limit)
    display_headlines(articles)


if __name__ == "__main__":
    main()