# chat/ai_engine.py

import random
import re

# -----------------------------
# KEYWORD SETS
# -----------------------------
CRISIS_KEYWORDS = {
    "suicide", "kill myself", "end my life", "self harm",
    "hurt myself", "die", "worthless", "no reason to live"
}

MOOD_KEYWORDS = {
    "stress": ["stress", "stressed", "pressure", "deadline", "overworked"],
    "anxiety": ["anxious", "anxiety", "panic", "nervous", "worried"],
    "sad": ["sad", "down", "depressed", "unhappy", "low"],
    "angry": ["angry", "mad", "annoyed", "frustrated"],
    "lonely": ["lonely", "alone", "isolated", "ignored"],
    "hopeless": ["hopeless", "helpless", "nothing works"]
}

# Context memory (simple but effective)
conversation_state = {
    "last_mood": None,
    "turns": 0
}

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def detect_crisis(message: str) -> bool:
    msg = message.lower()
    return any(keyword in msg for keyword in CRISIS_KEYWORDS)


def detect_mood(message: str):
    msg = message.lower()
    for mood, words in MOOD_KEYWORDS.items():
        if any(w in msg for w in words):
            return mood
    return None


def supportive_reflection(mood):
    responses = {
        "stress": [
            "It sounds like you’re carrying a heavy workload. Anyone would feel overwhelmed in that situation.",
            "Deadlines can pile up fast — I’m really glad you’re talking about it."
        ],
        "anxiety": [
            "Anxiety can make everything feel urgent and intense. You’re not alone here.",
            "That uneasy feeling can be exhausting. Let’s slow things down together."
        ],
        "sad": [
            "I’m really sorry you’re feeling this way. It’s okay to feel low sometimes.",
            "That sounds emotionally heavy. Thank you for trusting me with it."
        ],
        "angry": [
            "It makes sense to feel frustrated when things don’t go your way.",
            "Anger often hides deeper stress — want to talk about what triggered it?"
        ],
        "lonely": [
            "Feeling alone can hurt deeply. I’m here with you right now.",
            "You deserve connection and support."
        ],
        "hopeless": [
            "When things feel hopeless, it can be really scary. You’re not broken for feeling this way.",
            "I’m really glad you reached out instead of keeping this inside."
        ]
    }
    return random.choice(responses.get(mood, []))


# -----------------------------
# MAIN RESPONSE GENERATOR
# -----------------------------
def generate_reply(user_message: str) -> str:
    conversation_state["turns"] += 1

    # Crisis detection (highest priority)
    if detect_crisis(user_message):
        return (
            "I’m really sorry you’re feeling this much pain. "
            "You’re not alone, and help is available.\n\n"
            "If you’re in immediate danger, please contact your local emergency number.\n"
            "In India: AASRA 24/7 Helpline – 91-22-27546669\n"
            "If you’re elsewhere, I can help you find support.\n\n"
            "Would you be open to talking about what’s making things feel unbearable right now?"
        )

    # Mood detection
    mood = detect_mood(user_message)
    if mood:
        conversation_state["last_mood"] = mood
        return supportive_reflection(mood) + " What’s been weighing on you the most?"

    # Context-aware follow-ups
    if conversation_state["last_mood"]:
        follow_ups = [
            "Can you tell me more about when this started?",
            "How long have you been feeling this way?",
            "What usually helps you cope, even a little?",
            "Have you been able to get any rest lately?"
        ]
        return random.choice(follow_ups)

    # Default empathetic responses
    generic_responses = [
        "I’m listening. Tell me more about what you’re experiencing.",
        "That sounds important — I want to understand better.",
        "You don’t have to rush. Take your time."
    ]

    return random.choice(generic_responses)
