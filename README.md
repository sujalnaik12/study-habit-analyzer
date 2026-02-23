# Study Habit Analyzer 📘

A Python-based CLI application that helps users log their daily study sessions and analyze study habits using weekly analytics and intelligent recommendations.

This project simulates a real-world habit tracking system and demonstrates my ability to design structured programs, handle user input, and generate analytical insights from data.

This project was built to practice:
- Python programming
- Data handling with CSV
- Analytics logic
- Clean software structure
- Portfolio documentation

---

## 🚀 Features

- Manual date input (YYYY-MM-DD)
- Menu-based selections for:
    - Subject
    - Time of day
    - Difficulty
    - Study method
- Input validation for:
    - Date format
    - Duration (numeric)
    - Focus level (1–5)
- Stores data in CSV file
- Weekly study habit analysis:
    - Total study time
    - Average focus
    - Best and worst subject
    - Most productive time slot
    - Rule-based intelligent recommendations
    - Overall study summary

---
## 📂 Project Structure

```
study_habit_analyzer/
├── main.py
├── analytics.py
├── study_log.csv
├── README.md
```

---
## 🛠️ Technologies Used

- Python 3
- CSV file handling
- datetime module

---

## 📦 Requirements

- Python 3.8 or higher

---

## ▶️ How to Run the Project

### Step 1: Clone or download the repository

Download ZIP or clone from GitHub.

---

### Step 2: Run the data logging program
```
python main.py
```

Enter:
- Date (YYYY-MM-DD)
- Subject
- Time of day
- Duration (minutes)
- Focus level (1–5)
- Difficulty
- Study method

---

### Step 3: Run analytics
```
python analytics.py
```
This will generate a weekly study habit report and overall summary in the terminal.

---


## 📊 Sample Output
```
=============================================
📊 Weekly Study Habit Report (2026-Week7)
=============================================
Total Study Time : 265 minutes
Average Focus    : 4.0

Performance Insights
---------------------------------------------
Best Subject     : ML
Worst Subject    : Maths
Best Time Slot   : Late Night (11-1am)

Recommendations
---------------------------------------------
• You focus best during Late Night (11-1am).
• Maths needs improvement. Try changing study method.

=============================================
📈 Overall Study Summary
=============================================
Total weeks analyzed : 1
Overall average focus: 4.0
Most studied subject : ML
Most productive time : Late Night (11-1am)
```

---

## 🎯 Future Improvements

- Data visualization using Matplotlib
- Pandas-based analysis
- Machine Learning-based predictions
- Export reports to file (PDF or text)
- GUI or web interface

--- 

## 👨‍💻 Author

Created by Sujal Naik as a personal portfolio project to practice Python, data analytics, and software engineering fundamentals.