import random
import nltk
from nltk.chat.util import Chat, reflections

# Download NLTK data (only first time)
nltk.download('punkt', quiet=True)

# Smarter responses with more patterns
pairs = [
    # Greetings
    [r"hi|hello|hey|hlo", [
        "Hey there!", 
        "Hello 👋", 
        "Hi! How’s your day going?"
    ]],
    
    # Well-being
    [r"how are you(.*)", [
        "I'm doing great! Thanks for asking.",
        "All good here! What about you?",
        "Feeling chatty today 😄"
    ]],

    # Name
    [r"(.*)your name(.*)", [
        "I'm YabiBot — your chill NLTK chatbot 😎",
        "People call me YabiBot, powered by Python.",
    ]],

    # Capability
    [r"(.*)can you do(.*)", [
        "I can chat, joke, and even scold you in Malayalam 😜",
        "I’m still learning, but I can respond to your questions and keep you entertained.",
    ]],

    # Fun + Custom local flavor
    [r"yendha da", [
        "POYI valla pani NOKKI PODA!",
        "Yenda da ne! 😂",
    ]],
    [r"da", ["PODA!", "Da parayalle 😏"]],
    [r"poda", ["yedha da!", "Poda poyi!"]],
    [r"ninne njn", ["poyi thadathil kaliyada!"]],
    
    # Small talk
    [r"(.*)doing(.*)", [
        "Just chatting with you 😎",
        "Trying to make your day better!",
    ]],
    [r"(.*)age(.*)", [
        "I was created just seconds ago — I'm timeless 😆",
        "I’m too young to have an age!",
    ]],
    [r"(.*)favourite(.*)food(.*)", [
        "Python bytes! (Get it?) 😂",
        "I’d say data and coffee ☕ + 💾"
    ]],
    [r"(.*)favourite(.*)color(.*)", [
        "Definitely blue — like your terminal!",
        "Black and green, hacker style 😏"
    ]],

    # Gratitude
    [r"thank(.*)", [
        "You're welcome! 😄",
        "No problem at all!",
        "Anytime, friend 👊"
    ]],

    # Goodbye
    [r"(bye|exit|quit)", [
        "Goodbye! Have a productive day 🚀",
        "See you soon 👋",
        "Bye-bye! Take care ✌️"
    ]],

    # Default fallback (auto smart reply)
    [r"(.*)", [
        "Hmm... interesting 🤔",
        "Tell me more about that.",
        "I'm not sure I get it — can you explain?",
        "That’s deep. You sound like a philosopher 😅"
    ]],
]

def main():
    print("🤖 YabiBot is ready! Type 'quit' to exit.\n")
    chatbot = Chat(pairs, reflections)

    while True:
        user_input = input("> ").strip().lower()
        if user_input in ["quit", "exit", "bye"]:
            print(random.choice(["Goodbye 👋", "See you later!", "Bye!"]))
            break
        response = chatbot.respond(user_input)
        if response:
            print(response)
        else:
            print(random.choice([
                "I didn’t catch that. Try again?",
                "Hmm... not sure what that means 😅",
                "Interesting, go on..."
            ]))

if __name__ == "__main__":
    main()
