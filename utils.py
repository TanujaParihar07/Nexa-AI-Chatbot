import re

STOP_WORDS = {
    "tell",
    "me",
    "about",
    "what",
    "is",
    "who",
    "are",
    "the",
    "a",
    "an",
    "please",
    "can",
    "you",
    "explain",
    "define",
    "give",
    "information",
    "on",
    "of",
    "to"
}


def extract_keywords(message):
    """
    Extract meaningful keywords from the user's message.
    Example:
    'Tell me about Python'
    -> ['python']
    """

    message = message.lower()

    words = re.findall(r"[a-zA-Z0-9+#.]+", message)

    keywords = []

    for word in words:
        if word not in STOP_WORDS:
            keywords.append(word)

    return keywords


def clean_message(message):
    """
    Remove extra spaces and convert to lowercase.
    """

    return message.lower().strip()