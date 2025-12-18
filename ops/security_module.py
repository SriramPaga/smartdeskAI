import re  # [web:12]
import hashlib  # [web:12]


EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")  # [web:9]


def _hash_email(email: str) -> str:
    """
    Hash an email using SHA-256 and return the first 8 hex characters. [web:12]
    """
    sha_hash = hashlib.sha256(email.encode("utf-8")).hexdigest()  # [web:12]
    return sha_hash[:8]


def mask_sensitive_data(text: str) -> str:
    """
    Find email addresses in the text and replace them with an 8-character SHA-256 hash. [web:9][web:12]
    """

    def replacer(match: re.Match) -> str:
        email = match.group(0)
        return f"[EMAIL_{_hash_email(email)}]"

    try:
        masked_text = EMAIL_PATTERN.sub(replacer, text)  # [web:9]
        return masked_text
    except Exception as e:
        print(f"[SECURITY ERROR] Failed to mask sensitive data: {e}")
        # Fallback to original text if something goes wrong
        return text


if __name__ == "__main__":
    dummy = "Contact user@example.com for more details."
    print("Original:", dummy)
    print("Masked:", mask_sensitive_data(dummy))
