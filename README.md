# 🤖 Smart Welcome Bot

A lightweight Python command-line application that greets users based on the current time of day and remembers returning visitors using local JSON storage.

## ✨ Features

* **Time-Aware Greetings:** Automatically greets users with *Good Morning*, *Good Afternoon*, or *Good Evening* based on the system clock.
* **Visitor Tracking:** Remembers user names and tracks how many times each person has visited.
* **Persistent Storage:** Saves user data locally in a `users.json` file so visit counts are retained across sessions.
* **Zero External Dependencies:** Built entirely using Python's built-in `json` and `datetime` modules.

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your system.

### Installation & Usage
1. Clone the repository or download the script:
   ```bash
   git clone https://github.com
   cd smart-welcome-bot
   ```
2. Run the Python script:
   ```bash
   python welcome_bot.py
   ```
3. Enter your name when prompted, or type `exit` to stop the bot.

## 📂 Project Structure

```text
smart-welcome-bot/
│
├── welcome_bot.py   # Main Python script
├── users.json       # Auto-generated file storing user visit counts
└── README.md        # Project documentation
```

## 💡 Example Output

```text
======= Smart Welcome Bot 🤖 =======
Type 'exit' to stop

What is your name? Jason

Good Evening Jason! Welcome! 🎉
You are new here! Nice to meet you!

What is your name? Jason

Good Evening Jason! Welcome Back! 👋
You have visited 2 times! We missed you!

What is your name? exit
Goodbye! Bot is sleeping... 😴
```
