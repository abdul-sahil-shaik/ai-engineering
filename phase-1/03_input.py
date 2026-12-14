name_text = input("Your name: ")
hours_studied_text = input("Hours studied today: ")
days_planned_text = input("Days planned to study in this week: ")

print(type(hours_studied_text))
print(type(days_planned_text))

hours_studied_today = float(hours_studied_text)
days_planned = int(days_planned_text)

print(type(hours_studied_today))
print(type(days_planned))

print(f"{name_text} studied {hours_studied_today} hours today. At this pace, that's {hours_studied_today * days_planned} hours this week.")