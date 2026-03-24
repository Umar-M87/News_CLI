import requests
import sys

api_key = "43edf6c661bd40738cd5f7f9c866ac2d"
url = "https://newsapi.org/v2/top-headlines"
# https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=


def get_news(country="us", limit=5):
    params = {
        "apiKey": api_key,
        "country": "us",
        "pageSize": limit
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("Error fetching news")
        return []

    return response.json()["articles"]


def show_news(articles):
    print("\nLatest News\n" + "-" * 20)

    for i in range(len(articles)):
        title = articles[i]["title"]
        source = articles[i]["source"]["name"]

        print(f"{i + 1}. {title}")
        print(f"   Source: {source}\n")


def main():
    if len(sys.argv) > 1:
        limit = int(sys.argv[1])
    else:
        limit = 5

    news = get_news(limit)
    show_news(news)


main()