import os
import joblib
from textblob import TextBlob

# -----------------------------
# AI Model Loading (SAFE MODE)
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

model = None
vectorizer = None

if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    try:
        model = joblib.load(MODEL_PATH)
        vectorizer = joblib.load(VECTORIZER_PATH)
        print("✅ AI model loaded successfully")
    except Exception as e:
        print("⚠️ AI model load failed, using rule-based system:", e)
        model = None
        vectorizer = None
else:
    print("⚠️ AI model files not found, using rule-based system")

# -----------------------------
# Hardcoded engineer roster
# -----------------------------
ENGINEERS = {
    'Network': 'Alice (Network)',
    'Hardware': 'Bob (Hardware)', 
    'Software': 'Charlie (Software)',
    'Access': 'Charlie (Software)'
}

# -----------------------------
# RULE-BASED FALLBACK SYSTEM
# -----------------------------
def auto_categorize_rule(text):
    """Keyword-based categorization (fallback system)."""
    text_lower = text.lower()
    
    network_keywords = ['network', 'wifi', 'internet', 'connection', 'router', 'lan']
    hardware_keywords = ['hardware', 'computer', 'laptop', 'monitor', 'keyboard', 'printer', 'mouse', 'screen']
    access_keywords = ['login', 'password', 'access', 'account', 'permission']
    
    if any(keyword in text_lower for keyword in network_keywords):
        return 'Network'
    elif any(keyword in text_lower for keyword in hardware_keywords):
        return 'Hardware'
    elif any(keyword in text_lower for keyword in access_keywords):
        return 'Access'
    else:
        return 'Software'

# -----------------------------
# AI SYSTEM
# -----------------------------
def auto_categorize_ai(text):
    """AI-based categorization with safe fallback."""
    # If AI model not available → fallback
    if model is None or vectorizer is None:
        return auto_categorize_rule(text), 0.0

    try:
        vec = vectorizer.transform([text])
        prediction = model.predict(vec)[0]
        confidence = max(model.predict_proba(vec)[0])
        return prediction, round(confidence, 2)
    except Exception:
        # Any AI failure → fallback
        return auto_categorize_rule(text), 0.0

# -----------------------------
# PUBLIC FUNCTION (USED BY app.py)
# -----------------------------
def auto_categorize(text):
    """
    Main categorization function.
    This keeps compatibility with app.py
    """
    category, confidence = auto_categorize_ai(text)
    return category

# -----------------------------
# ASSIGNMENT LOGIC
# -----------------------------
def smart_assign(category):
    """Assign engineer based on category."""
    return ENGINEERS.get(category, ENGINEERS['Software'])

# -----------------------------
# EFFORT ESTIMATION
# -----------------------------
def estimate_effort(priority):
    """SPM effort estimation."""
    effort_map = {
        'Low': '4 Hours',
        'Medium': '12 Hours',
        'High': '24 Hours',
        'Critical': '48 Hours'
    }
    return effort_map.get(priority, '24 Hours')

# -----------------------------
# OPTIONAL FULL PIPELINE (NOT USED BY app.py YET)
# -----------------------------
def aiops_pipeline(issue_text):
    category, confidence = auto_categorize_ai(issue_text)

    # Priority from sentiment
    blob = TextBlob(issue_text)
    polarity = blob.sentiment.polarity
    
    if polarity > 0.2:
        priority = "Low"
    elif polarity > -0.2:
        priority = "Medium"
    elif polarity > -0.5:
        priority = "High"
    else:
        priority = "Critical"

    engineer = smart_assign(category)
    effort = estimate_effort(priority)

    return {
        "issue": issue_text,
        "category": category,
        "confidence": confidence,
        "priority": priority,
        "assigned_engineer": engineer,
        "estimated_effort": effort,
        "engine": "AI" if confidence > 0 else "Rule-Based"
    }
