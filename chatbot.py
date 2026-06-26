import random
import re
from datetime import datetime

from rapidfuzz import fuzz

from intents import INTENTS
from utils import extract_keywords


# ======================================
# Session Memory
# ======================================

memory = {
    "name": None
}


# ======================================
# Calculator
# ======================================

def calculate(expression):

    try:

        expression = expression.replace(" ", "")

        if re.fullmatch(r"[0-9+\-*/().]+", expression):

            answer = eval(expression)

            return f"🧮 Answer : {answer}"

    except Exception:

        return None

    return None


# ======================================
# Date Time Helper
# ======================================

def date_time_response(message):

    message = message.lower()

    if "time" in message:

        return datetime.now().strftime(
            "⏰ Current Time : %I:%M %p"
        )

    if "date" in message:

        return datetime.now().strftime(
            "📅 Today's Date : %d-%m-%Y"
        )

    if "day" in message:

        return datetime.now().strftime(
            "📆 Today is %A"
        )

    return None


# ======================================
# Name Memory
# ======================================

def memory_response(message):

    message = message.lower()

    if "my name is" in message:

        name = message.replace(
            "my name is",
            ""
        ).strip().title()

        if name:

            memory["name"] = name

            return f"😊 Nice to meet you {name}!"

    if "who am i" in message:

        if memory["name"]:

            return f"😊 You are {memory['name']}."

        return (
            "I don't know your name yet.\n"
            "Type : My name is <your name>"
        )

    return None


# ======================================
# Main Function
# ======================================

def get_response(message):

    message = message.strip()

    # ------------------------
    # Date & Time
    # ------------------------

    reply = date_time_response(message)

    if reply:
        return reply

    # ------------------------
    # Memory
    # ------------------------

    reply = memory_response(message)

    if reply:
        return reply

    # ------------------------
    # Calculator
    # ------------------------

    result = calculate(message)

    if result:
        return result
    # ------------------------
    # Exact Match
    # ------------------------

    message_lower = message.lower()

    for intent in INTENTS.values():

        for pattern in intent["patterns"]:

            if message_lower == pattern.lower():
                return random.choice(intent["responses"])

    # ------------------------
    # Keyword Match
    # ------------------------

    keywords = extract_keywords(message)

    for keyword in keywords:

        for intent in INTENTS.values():

            for pattern in intent["patterns"]:

                if keyword == pattern.lower():
                    return random.choice(intent["responses"])

    # ------------------------
    # Fuzzy Match
    # ------------------------

    best_score = 0
    best_response = None

    for intent in INTENTS.values():

        for pattern in intent["patterns"]:

            score = fuzz.ratio(message_lower, pattern.lower())

            if score > best_score:

                best_score = score
                best_response = random.choice(intent["responses"])

    if best_score >= 90:

        return best_response

    # ------------------------
    # Default Replies
    # ------------------------

    default_responses = [

        "🤔 Sorry, I couldn't understand that.",

        "💡 Try asking about Python, Java, AI, HTML, CSS, JavaScript, SQL, Physics, Maths or Machine Learning.",

        "😊 I'm still learning. Please try asking in another way.",

        "You can also ask me for jokes, quotes, motivation, date, time or basic calculations."

    ]

    return random.choice(default_responses)    