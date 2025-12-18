from textblob import TextBlob  # [web:2]


def analyze_sentiment(text: str) -> float:
    """
    Analyze sentiment polarity using TextBlob and return a score between -1 and 1. [web:4]
    """
    try:
        blob = TextBlob(text)  # [web:2]
        polarity = float(blob.sentiment.polarity)  # [web:4]
        return polarity
    except Exception as e:
        print(f"[NLP ERROR] Failed to analyze sentiment: {e}")
        # Neutral sentiment fallback
        return 0.0


if __name__ == "__main__":
    # Simple manual test
    sample_text = input("Enter a sentence to analyze sentiment: ")
    score = analyze_sentiment(sample_text)
    print(f"Sentiment polarity score: {score}")
