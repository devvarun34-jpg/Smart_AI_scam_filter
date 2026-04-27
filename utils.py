import re

def extract_behavior_features(text):
    text = text.lower()

    # Keywords for urgency, authority, and common scam actions
    urgency_words = ["urgent", "now", "immediately", "blocked", "final", "overdue", "locked", "expire", "power cut", "disconnected"]
    authority_words = ["bank", "rbi", "account", "kyc", "official", "government", "support", "security", "sbi", "hdfc", "icici", "pan", "electricity", "income tax"]
    action_words = ["click", "verify", "send", "update", "claim", "pay", "login", "unlock", "redeem", "whatsapp"]
    financial_words = ["money", "cash", "transaction", "otp", "upi", "refund", "gift", "crypto", "won", "offer", "cashback", "neft", "imps", "lottery", "points"]


    urgency = sum(word in text for word in urgency_words)
    authority = sum(word in text for word in authority_words)
    action = sum(word in text for word in action_words)
    financial = sum(word in text for word in financial_words)
    
    # URL detection (common in scams)
    url_found = 1 if re.search(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text) else 0
    
    # Check for short URLs which are often suspicious
    short_url = 1 if re.search(r'bit\.ly|t\.co|goo\.gl|tinyurl', text) else 0

    return [urgency, authority, action, financial, url_found, short_url]