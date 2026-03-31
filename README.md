# Keystroke Logging Demonstration (Safe Simulation)

## 📌 Problem Statement
Keyloggers are often used maliciously to capture sensitive information. Many learners don’t understand how they work, which makes them vulnerable. This project demonstrates the concept of keystroke logging in a **safe, controlled environment**.

## 📌 Project Description
This Python project simulates keystroke logging:
- Users type voluntarily into the GUI.
- Each keystroke is logged as **Pressed** and **Released**.
- Logs are saved into **two files**:
  - `logs.txt` → plain text log.
  - `logs.json` → structured JSON log.
- The GUI displays logs live and includes:
  - A **Log Viewer** button to show saved logs.
  - A **Chart Viewer** to visualize frequency of typed characters.
- Each session creates new log files with timestamps.

## 📌 End Users
- Students learning cybersecurity concepts.
- Educators demonstrating risks of keylogging.
- Researchers studying logging mechanisms.
- IT security professionals raising awareness.

## 📌 Technology Used
- **Python**
- **Tkinter** → GUI interface
- **JSON** → structured logging
- **Matplotlib** → visualization
- **File Handling** → text and JSON logs

## 📌 Features
- Safe keystroke simulation (no hidden logging).
- Dual log files per session.
- Interactive GUI with live log display.
- Log viewer inside the app.
- Frequency chart visualization.

## 📌 How to Run
1. Install Python 3.x.
2. Install dependencies:
   ```bash
   pip install matplotlib
3. Run the program:
   ```bash
   python keystroke_demo.py
4. Type into the GUI and explore the features
