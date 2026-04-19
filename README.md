# Mimo Chat Bot 🤖

An interactive Python chatbot using regex-based intent matching and a JSON-backed memory system to dynamically learn and store user-defined knowledge.

## 🚀 Features

* Rule-based conversation using regex pattern matching
* Learns new information using `X is Y` format
* Persistent memory with JSON storage (`brain.json`)
* Basic conversational responses (greetings, insults handling, etc.)
* User name recognition and recall

## 🧠 How It Works

The chatbot uses:

* **Regex patterns** to detect user intent
* A **rule dictionary** for predefined responses
* A **JSON file** to store learned knowledge

If the bot doesn’t understand something, it can learn:
Example:

```
YOU: sky is blue
CHATBOT: Got it, Learned something new.
```

## 🛠️ Installation & Usage

1. Clone the repository:

```
git clone https://github.com/rcodes-ix/mimo-chat-bot.git
```

2. Navigate to the project folder:

```
cd mimo-chat-bot
```

3. Run the chatbot:

```
python MimoBot.py
```

## 📁 Project Structure

* `MimoBot.py` → Main chatbot logic
* `brain.json` → Stores learned knowledge

## ⚠️ Limitations

* Not an AI model (rule-based only)
* Limited understanding (pattern matching only)
* Can learn incorrect information if given wrong input

## 📌 Future Improvements

* Improve intent detection
* Add NLP capabilities
* Enhance memory validation system
* Build a UI interface

## 👤 Author

Created by Rekik Samson as a Python chatbot project.
