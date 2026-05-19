# LASUSTECH FAQ Chatbot

A lightweight, command-line chatbot written in Python. Built early in my career, this project uses regular expressions to answer frequently asked questions about Lagos State University of Science and Technology (LASUSTECH) and simulates fetching student-specific academic information.

## Features

* **Regex Pattern Matching:** Uses Python's built-in `re` module to identify keywords and phrases in user input, allowing for flexible querying without needing exact string matches.
* **Small Talk Handling:** Includes a dictionary-based system to gracefully respond to basic greetings and conversational pleasantries.
* **Simulated Human Latency:** Implements a brief `time.sleep()` delay before answering to mimic a more natural conversational flow.
* **Dual Information Scopes:** * *General Institutional Info:* Provides details on the school's location, operating hours, vice-chancellor, extracurriculars, and contact information.
    * *Student-Specific Data:* Simulates an academic portal by providing mock data for registered courses, current GPA, course advisors, and the Head of Department.

## Tech Stack

* **Language:** Python 3.x
* **Dependencies:** None (Uses the standard library modules `re` and `time`)

## Local Setup & Usage

Since this script relies purely on built-in Python modules, no virtual environments or external package installations (like `pip install`) are required.

**1. Clone the repository**
```bash
git clone [https://github.com/youniquestar/school_faq_chatbot.git](https://github.com/youniquestar/school_faq_chatbot.git)
cd school_faq_chatbot
```

**2. Run the chatbot**
Execute the script directly from your terminal:
```bash
python faq_chatbot.py
```

## Example Queries

Once the bot is running, you can test its logic by asking questions naturally. Here are a few examples of what it understands:

* *"What is the name of the school?"*
* *"Where are you located?"*
* *"What courses am I taking?"*
* *"Who is the HOD for mechatronics engineering?"*
* *"What is my current GPA?"*
* *"How do I contact the school?"*

Type `exit` at any time to end the program.

## Author

**Alao Jeremiah** *Mechatronics Engineering | Software & AI Development*
