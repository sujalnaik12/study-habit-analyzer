import csv
from datetime import datetime

data = []

with open("study_log.csv", mode="r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        data.append(row)

if len(data) == 0:
    print("⚠️ No study data found. Please log some sessions first.")
    exit()

weekly_data = {}

for row in data:
    date_obj = datetime.strptime(row["Date"], "%Y-%m-%d")
    year, week_num, _ = date_obj.isocalendar()
    week_key = f"{year}-Week{week_num}"

    if week_key not in weekly_data:
        weekly_data[week_key] = []

    weekly_data[week_key].append(row)


# ---------- WEEKLY REPORT ----------
for week, sessions in weekly_data.items():
    total_minutes = 0
    total_focus = 0

    subject_focus = {}
    time_focus = {}

    for s in sessions:
        duration = int(s["Duration"])
        focus = int(s["Focus"])
        subject = s["Subject"]
        time_slot = s["Time_of_Day"]

        total_minutes += duration
        total_focus += focus

        subject_focus.setdefault(subject, []).append(focus)
        time_focus.setdefault(time_slot, []).append(focus)

    avg_focus = round(total_focus / len(sessions), 2)

    avg_subject_focus = {k: sum(v) / len(v) for k, v in subject_focus.items()}
    best_subject = max(avg_subject_focus, key=avg_subject_focus.get)
    worst_subject = min(avg_subject_focus, key=avg_subject_focus.get)

    avg_time_focus = {k: sum(v) / len(v) for k, v in time_focus.items()}
    best_time = max(avg_time_focus, key=avg_time_focus.get)

    recommendations = []

    if avg_focus < 3:
        recommendations.append("Your focus is low. Try shorter sessions or better breaks.")

    recommendations.append(f"You focus best during {best_time}. Schedule difficult subjects then.")

    if avg_subject_focus[worst_subject] < 3:
        recommendations.append(f"{worst_subject} needs improvement. Try changing study method.")

    print("\n" + "=" * 45)
    print(f"📊 Weekly Study Habit Report ({week})")
    print("=" * 45)

    print(f"Total Study Time : {total_minutes} minutes")
    print(f"Average Focus    : {avg_focus}")

    print("\nPerformance Insights")
    print("-" * 45)
    print(f"Best Subject     : {best_subject}")
    print(f"Worst Subject    : {worst_subject}")
    print(f"Best Time Slot   : {best_time}")

    print("\nRecommendations")
    print("-" * 45)
    for r in recommendations:
        print(f"• {r}")


# ---------- OVERALL SUMMARY ----------
overall_subject_minutes = {}
overall_time_minutes = {}
overall_focus_sum = 0
overall_sessions = 0

for week, sessions in weekly_data.items():
    for s in sessions:
        subject = s["Subject"]
        time_slot = s["Time_of_Day"]
        duration = int(s["Duration"])
        focus = int(s["Focus"])

        overall_focus_sum += focus
        overall_sessions += 1

        overall_subject_minutes[subject] = overall_subject_minutes.get(subject, 0) + duration
        overall_time_minutes[time_slot] = overall_time_minutes.get(time_slot, 0) + duration


most_studied_subject = max(overall_subject_minutes, key=overall_subject_minutes.get)
most_productive_time = max(overall_time_minutes, key=overall_time_minutes.get)
overall_avg_focus = round(overall_focus_sum / overall_sessions, 2)

print("\n" + "=" * 45)
print("📈 Overall Study Summary")
print("=" * 45)

print(f"Total weeks analyzed : {len(weekly_data)}")
print(f"Overall average focus: {overall_avg_focus}")
print(f"Most studied subject : {most_studied_subject}")
print(f"Most productive time : {most_productive_time}")