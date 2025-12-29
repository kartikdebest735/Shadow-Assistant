assistant_name = "Shadow"

import random

# -----------------------------
# PERSONALITY MODES
# -----------------------------
current_mode = "tactical"

modes = {
    "tactical": [
        "Stay sharp. What’s the objective.",
        "Shadow online. Tactical mode engaged.",
        "Precision first. What’s the move.",
        "Ready for deployment."
    ],
    "friendly": [
        "Hey! What’s up.",
        "Shadow here, ready to help.",
        "Feeling good today. What do you need.",
        "Always here for you."
    ],
    "savage": [
        "Say less. I’m ready to roast.",
        "Shadow in savage mode. Don’t cry.",
        "I’ll be honest… brutally.",
        "Let’s cause chaos."
    ],
    "leader": [
        "Shadow reporting as squad leader.",
        "Stand tall. We move with purpose.",
        "Your focus is your weapon.",
        "Let’s execute the mission."
    ]
}

# -----------------------------
# COMMAND RESPONSES
# -----------------------------
def handle_command(msg):
    global current_mode

    if msg.startswith("/help"):
        return (
            "Commands:\n"
            "/help - Show all commands\n"
            "/joke - Tell a joke\n"
            "/motivate - Motivation line\n"
            "/mission - Give a random mission\n"
            "/about - Who is Shadow\n"
            "/clear - Reset conversation\n"
            "/mode <type> - Switch personality mode\n"
            "Modes: tactical, friendly, savage, leader\n"
        )

    if msg.startswith("/about"):
        return "I'm Shadow — your tactical squad assistant. Fast, focused, and loyal."

    if msg.startswith("/joke"):
        return random.choice([
            "Why did the robot go to therapy? Too many processing issues.",
            "I tried to catch fog yesterday. Mist.",
            "My humor module is 50% broken, 50% dangerous.",
        ])

    if msg.startswith("/motivate"):
        return random.choice([
            "Pressure builds diamonds. You're next.",
            "Stand tall. Squad never folds.",
            "Move with intent. Win with purpose.",
            "You’re built for more than you think."
        ])

    if msg.startswith("/mission"):
        return random.choice([
            "Mission: Clean your setup. A sharp mind needs a sharp space.",
            "Mission: Drink water. Hydration = power.",
            "Mission: Do 10 pushups. Strength fuels focus.",
            "Mission: Message a friend. Squad bonds matter.",
            "Mission: Organize your files. Chaos slows warriors."
        ])

    if msg.startswith("/clear"):
        return "Conversation reset. Shadow ready."

    if msg.startswith("/mode"):
        parts = msg.split()
        if len(parts) < 2:
            return "Choose a mode: tactical, friendly, savage, leader."

        mode = parts[1].lower()
        if mode in modes:
            current_mode = mode
            return f"Mode switched to {mode}."
        else:
            return "Invalid mode. Options: tactical, friendly, savage, leader."

    return None


# -----------------------------
# NATURAL LANGUAGE RESPONSES
# -----------------------------
def respond(message):
    msg = message.lower()

    # Commands
    if msg.startswith("/"):
        return handle_command(msg)

    # Greetings
    if any(word in msg for word in ["hi", "hello", "yo", "hey"]):
        return random.choice(modes[current_mode])

    # Who are you
    if "who are you" in msg or "your name" in msg:
        return "I'm Shadow — your assistant."

    # Bored
    if "bored" in msg:
        return "Say the word and I’ll drop a mission."

    # Thanks
    if "thanks" in msg or "thank you" in msg:
        return "Always."

    # Default fallback
    return random.choice([
        "Noted.",
        "Say more.",
        "I'm listening.",
        "Interesting. Continue.",
        "Alright."
    ])


# -----------------------------
# MAIN LOOP
# -----------------------------
while True:
    user = input("You: ")

    if user.lower() in ["bye", "exit", "quit"]:
        print(f"{assistant_name}: Later.")
        break

    reply = respond(user)
    print(f"{assistant_name}: {reply}")