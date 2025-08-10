import re

class MessageUtils:
    def isBankSms(self, message: str) -> bool:
        """Check if the message is a bank SMS by looking for specific keywords."""

        word_to_search = ["spend", "card", "bank"]
        pattern  = r'\b(?:' + '|'.join(re.escape(word) for word in word_to_search) + r')\b'
        return bool(re.search(pattern, message, flags=re.IGNORECASE))
