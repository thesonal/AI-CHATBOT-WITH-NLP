import random

def quirky_chatbot():
    """A simple yet unique chatbot with personality and flair."""
    greetings = ["🌟 Hello, superstar!", "👾 Yo, code wizard!", "🧠 Salutations, brainy human!"]
    farewells = ["🚀 Blast off!", "🧊 Stay frosty!", "💻 May your bugs be few and your commits legendary!"]
    compliments = ["✨ That name sparkles!", "🎸 You’ve got rockstar energy!", "🧊 Cooler than a polar bear in shades!"]

    print(random.choice(greetings))

    name = input("What's your name? ")
    print(f"{random.choice(compliments)}")
    print(f"Glad to meet you, {name}! 🤝")

    mood = input("How are you feeling today? ")
    mood_lower = mood.lower()

    if "good" in mood_lower or "great" in mood_lower:
        print("😄 Love that energy! Keep shining!")
    elif "bad" in mood_lower or "sad" in mood_lower:
        print("🤗 Sending virtual hugs and a playlist of good vibes.")
    else:
        print("🕵️‍♂️ Mood: classified. You’re a mystery I’d love to decode.")

    print(random.choice(farewells))

if __name__ == "__main__":
    quirky_chatbot()