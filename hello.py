from datetime import date

NAME = "Priyanka B"
ABOUT = "I'm learning to code and excited to grow as a developer during this internship."
GOALS = [
    "i want become lawyer",
    "How to write clean, readable Python code",
    "How to build and test a small web API",
  "i want become piolet"
  ]

today = date.today()
target = date(2026, 12, 5)
days_left = (target - today).days

lines = [
    f"Name : {NAME}",
    f"About: {ABOUT}",
    "",
    "Things I want to learn:",
]
for number, goal in enumerate(GOALS, start=1):
    lines.append(f"  {number}. {goal}")
lines += [
    "",
    f"Today: {today.strftime('%d %B %Y')}",
    f"Days until 5th December 2026: {days_left}",
]

width = max(len(line) for line in lines) + 2
border = "+" + "-" * width + "+"

print(border)
for line in lines:
    print("| " + line.ljust(width - 1) + "|")
print(border)
