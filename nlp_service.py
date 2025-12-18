from textblob import TextBlob

def analyze_sentiment(text):
    """Analyze sentiment using TextBlob."""
    blob = TextBlob(str(text))
    polarity = blob.sentiment.polarity
    
    # Map polarity to business labels
    if polarity <= -0.1:
        label = "Urgent"
    elif polarity >= 0.3:
        label = "Medium"
    else:
        label = "Low"
    
    return {
        "polarity": round(polarity, 3),
        "label": label,
        "score": round(abs(polarity), 3)
    }
