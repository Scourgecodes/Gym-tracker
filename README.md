# Object-Oriented Gym Workout Tracker

An interactive command-line Python application designed to track gym workouts, arrange data structures, and save persistent logs using JSON files.

---

## Technical Overview

The application utilizes Python classes to represent exercises and the tracking system. When you type in a workout session, the tool updates the data structure and saves it directly into a text-based JSON file on your computer. This ensures that your gym session data is never deleted when you close the terminal.

### Main Features
* **Object-Oriented Setup:** Uses Python classes to handle exercise data and file saving separately.
* **Persistent Local Storage:** Automatically writes and updates your logs inside a file named `gym_log.json`.
* **Automatic Date Assignment:** Uses your computer system clock to add the correct date to your workout logs automatically.
* **Simple Number Validation:** Keeps the program from crashing if a user accidentally types text instead of a number for weights or reps.

---

## Technology Stack

* **Language:** Python 3
* **Built-in Modules:** * `json` — Converts Python data into a text file and reads it back.
  * `datetime` — Fetches the current calendar date for log entries.

---

## Installation and Running the Tool

1. Open your Anaconda Prompt terminal.
2. Change the directory to your project folder:
   ```bash
   cd OneDrive\Desktop\AI_Agents
