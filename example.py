import os
from logiover import RapidApiClient

# Install zero-dependency SDK: pip install logiover
client = RapidApiClient(api_key=os.environ["RAPIDAPI_KEY"])

def search_and_ground(query: str, country: str = "us") -> dict:
    serp = client.google_serp(query, gl=country, hl="en", limit=5)
    news = client.call(
        host="google-serp-ai-overview-real-time-scraper.p.rapidapi.com",
        path="/news",
        params={"q": query, "limit": 5},
    )
    return {
        "query": query,
        "organic_results": serp.get("organic_results", []),
        "people_also_ask": serp.get("people_also_ask", []),
        "latest_news": news.get("articles", []),
    }

if __name__ == "__main__":
    print(search_and_ground("open source mcp servers 2026"))
