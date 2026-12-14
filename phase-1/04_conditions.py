hours_studied_today_text = input("Hours studied today: ")
hours_studied_today = float(hours_studied_today_text)

if hours_studied_today > 2:
    print("more than 2 hours.")
elif hours_studied_today >= 1:
    print("between 1 to 2 hours.")
elif hours_studied_today > 0:
    print("under an hour.")
elif hours_studied_today == 0:
    print("Didn't study.")
else:
    print("Wrong input.")
    
pushed_into_github = input("Did you push into GitHub: ").lower().strip()

if pushed_into_github == "yes":
    print("Great work.")
else:
    print("Please push into GitHub.")