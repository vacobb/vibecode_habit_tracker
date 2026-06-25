# Habit & Mood Tracker

A modern desktop Habit & Mood Tracker built with Python, CustomTkinter, and Matplotlib.

This application allows users to track up to five custom habits, record their daily mood, visualize progress over time, and export historical data. Information is automatically saved between sessions using JSON storage, making it easy to build consistent habits and monitor personal well-being.

---

## Features

### Habit Tracking

* Track up to 5 custom habits
* Mark habits as completed each day
* Automatic saving when habits are updated
* Custom colors for individual habits

### Mood Tracking

* Record daily mood using a simple mood selector
* Five mood levels:

  * 😞 Very Low
  * 🙁 Low
  * 😐 Neutral
  * 🙂 Good
  * 😁 Great

### Calendar View

* Monthly calendar layout
* Clickable day cells
* View and edit previous entries
* Mood heatmap visualization

### Analytics

* Habit completion progress bar
* Current streak tracking
* Monthly habit completion charts
* Historical month navigation

### Data Management

* Persistent JSON storage
* Data remains available between application launches
* Export monthly data to CSV

### User Interface

* Modern CustomTkinter interface
* Rounded cards and components
* Hover effects
* Dark mode toggle
* Responsive layout

---

## Technologies Used

* Python 3
* CustomTkinter
* Tkinter
* Matplotlib
* JSON
* CSV

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/habit-mood-tracker.git
cd habit-mood-tracker
```

### Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate the environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### macOS / Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install customtkinter matplotlib
```

---

## Running the Application

From the project root directory:

```bash
python main.py
```

---

## Project Structure

```text
habit_mood_tracker/
│
├── main.py
│
├── ui/
│   ├── dashboard.py
│   ├── calendar_view.py
│   ├── chart_view.py
│   └── widgets.py
│
├── services/
│   ├── data_manager.py
│   ├── streak_manager.py
│   └── export_manager.py
│
├── themes/
│   └── theme.py
│
├── data/
│   ├── tracker_data.json
│   └── exports/
│
└── assets/
```

---

## How Data Is Stored

All tracking information is saved locally in:

```text
data/tracker_data.json
```

Exported reports are stored in:

```text
data/exports/
```

---

## Future Improvements

Potential future enhancements include:

* Unlimited custom habits
* Individual habit streak tracking
* Yearly heatmap view
* Daily notes/journal entries
* Habit reminders and notifications
* Pie charts for mood distribution
* Search and filtering tools
* Data backup and restore
* Executable installer using PyInstaller

---

## Skills Demonstrated

This project demonstrates:

* Object-Oriented Programming (OOP)
* GUI Development with CustomTkinter
* File Handling
* JSON Data Persistence
* Data Visualization with Matplotlib
* Event-Driven Programming
* Modular Software Design
* User Interface Design
* CSV Export Functionality
* Python Application Architecture

---

## Author

**Vaughn Cobb**

Software Development Student
Columbus State Community College

Expected Graduation: Spring 2027
