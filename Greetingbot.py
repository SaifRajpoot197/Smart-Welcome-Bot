import json
import datetime

try:
    with open("users.json", "r") as file:
        users = json.load(file)
except:
    users = {}

print("======= Smart Welcome Bot 🤖 =======")
print("Type 'exit' to stop")

while True:
    name = input("\nWhat is your name? ")

    if name.lower() == "exit":
        print("Goodbye! Bot is sleeping... 😴")
        break

    hour = datetime.datetime.now().hour
    if hour < 12:
        greeting = "Good Morning"
    elif hour < 17:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    if name in users:
        
        users[name] += 1
        print(f"\n{greeting} {name}! Welcome Back! 👋")
        print(f"You have visited {users[name]} times! We missed you!")
    else:
        
        users[name] = 1
        print(f"\n{greeting} {name}! Welcome! 🎉")
        print("You are new here! Nice to meet you!")

    with open("users.json", "w") as file:
        json.dump(users, file)