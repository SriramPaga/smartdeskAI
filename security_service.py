import re
from html import escape

def sanitize_input(text):
    """Remove HTML tags and escape special characters to prevent XSS."""
    if not text:
        return ""
    # Remove script tags and dangerous attributes
    text = re.sub(r'<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>', '', text, flags=re.IGNORECASE)
    text = re.sub(r'on\w+\s*=', '', text, flags=re.IGNORECASE)
    return escape(str(text))

def mask_pii(text):
    """Mask emails and phone numbers with hash."""
    if not text:
        return ""
    
    # Email pattern
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    # Phone pattern (various formats)
    phone_pattern = r'(\+?1[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})'
    
    def hash_pii(match):
        import hashlib
        return f"[REDACTED#{hashlib.md5(match.group().encode()).hexdigest()[:8]}]"
    
    text = re.sub(email_pattern, hash_pii, text)
    text = re.sub(phone_pattern, hash_pii, text)
    return text
