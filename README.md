# Shop Web Assistant

A web page where customers ask questions and a local AI model answers from a text file.

![Screenshot](screenshot.png)

## Features
- Simple web interface built with Flask
- Answers from notes.txt
- Custom CSS design
- Runs on your own computer

## How to use
1. Install Ollama from ollama.com
2. Run: ollama pull llama3.2:3b
3. Run: python -m pip install flask ollama
4. Run: python app.py
5. Open http://127.0.0.1:5000

## Limitations
It uses a small model, so answers can be wrong. It runs locally only and answers one question at a time.

## What I learned
Flask, HTML forms, CSS, and connecting a web page to an AI model.
