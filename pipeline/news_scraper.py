import feedparser
import pandas as pd
from datetime import datetime
import os

# List of stock tickers
TICKERS = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS",
    "AAPL",
    "NVDA",
    "MSFT",
    "TSLA",
    "GOOGL"
]

def get_news(ticker):
    """
    Fetch Google News RSS headlines for a stock ticker
    """

    url = f"https://news.google.com/rss/search?q={ticker}+stock&hl=en-IN&gl=IN&ceid=IN:en"

    feed = feedparser.parse(url)

    headlines = []

    for entry in feed.entries[:10]:

        headlines.append({
            "ticker": ticker,
            "headline": entry.title,
            "published": entry.get("published", "N/A"),
            "link": entry.link,
            "source": "Google News",
            "scraped_at": datetime.now()
        })

    return headlines


def run_news_pipeline():

    all_news = []

    for ticker in TICKERS:

        try:
            print(f"Fetching news for {ticker}...")

            news = get_news(ticker)

            all_news.extend(news)

            print(f"Collected {len(news)} headlines for {ticker}")

        except Exception as e:

            print(f"Error fetching {ticker}: {e}")

    # Convert to DataFrame
    df = pd.DataFrame(all_news)

    # Remove duplicates
    df.drop_duplicates(subset=["headline"], inplace=True)

    # Create directory if not exists
    os.makedirs("data/raw", exist_ok=True)

    # Save CSV
    output_path = "data/raw/google_news.csv"

    df.to_csv(output_path, index=False)

    print("\nPipeline completed successfully.")
    print(f"Saved {len(df)} headlines to {output_path}")

    return df


# Run directly
if __name__ == "__main__":
    run_news_pipeline()