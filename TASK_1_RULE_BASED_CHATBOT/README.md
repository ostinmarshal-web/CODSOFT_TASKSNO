
# CodBot - Rule-Based Conversational Chatbot

## Project Overview

CodBot is a Python-based rule-driven chatbot
developed as part of the CodSoft Artificial
Intelligence Internship.

It uses predefined patterns and responses to
identify user messages and provide appropriate
replies.

## Features

- Greeting recognition
- General conversation
- Predefined FAQ responses
- Artificial Intelligence information
- Python-related information
- Date and time responses
- Randomised chatbot responses
- Unknown query handling
- Interactive Streamlit interface
- Conversation history
- Clear conversation option

## Technologies Used

- Python
- Regular Expressions
- Streamlit
- Random module
- Datetime module

## Project Structure

TASK_1_RULE_BASED_CHATBOT/
│
├── chatbot.py
├── app.py
├── requirements.txt
└── README.md

## Installation

1. Clone the repository.

2. Navigate to the project folder.

3. Create a virtual environment:

   python -m venv .venv

4. Activate the environment:

   .venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

## Run the Application

streamlit run app.py

## How It Works

The chatbot receives user input and processes
the message using lowercase conversion,
regular expressions and predefined patterns.

When a matching pattern is identified, the
chatbot selects an appropriate predefined
response.

If no pattern matches, it returns a fallback
response.

## Project Purpose

This project demonstrates fundamental
Natural Language Processing concepts,
pattern matching and rule-based conversation
flow using Python.

## Internship

CodSoft Artificial Intelligence Internship

Task 1 - Chatbot with Rule-Based Responses
