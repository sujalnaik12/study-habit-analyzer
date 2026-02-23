import csv
from datetime import datetime

subjects = ["German", "ML", "Java", "Python", "Math", "Revision", "Reading"]

time_of_day = [
    "Early Morning (4-7am)",
    "Morning (8-10am)",
    "Noon (11-1pm)",
    "Evening (5-7pm)",
    "Night (8-10pm)",
    "Late Night (11-1am)"
]

difficulties = ["Easy", "Medium", "Hard"]

methods = ["Reading", "Coding", "Practice", "Revision", "Watching lecture", "Writing notes"]


def choose_from_menu(options, prompt):
    print(prompt)
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    while True:
        choice = input("Enter number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1]
        else:
            print("Invalid choice. Try again.")


print("📘 Study Habit Analyzer")
print("-" * 40)

# Date input
while True:
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        break
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")

subject = choose_from_menu(subjects, "Choose subject:")
time_slot = choose_from_menu(time_of_day, "Choose time of day:")
difficulty = choose_from_menu(difficulties, "Choose difficulty:")
method = choose_from_menu(methods, "Choose study method:")

while True:
    duration = input("Enter duration (minutes): ")
    if duration.isdigit():
        duration = int(duration)
        break
    else:
        print("Enter a valid number.")

while True:
    focus = input("Enter focus level (1-5): ")
    if focus.isdigit() and 1 <= int(focus) <= 5:
        focus = int(focus)
        break
    else:
        print("Enter number between 1 and 5.")

file_exists = False
try:
    with open("study_log.csv", "r"):
        file_exists = True
except FileNotFoundError:
    pass

with open("study_log.csv", mode="a", newline="") as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["Date", "Subject", "Time_of_Day", "Duration", "Focus", "Difficulty", "Method"])
    writer.writerow([date, subject, time_slot, duration, focus, difficulty, method])

print("✅ Study session saved successfully!")