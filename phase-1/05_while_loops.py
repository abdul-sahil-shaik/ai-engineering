total_hours = 0
total_days = 0

while True:
    hours_studied_today_text = input("Hours studied: ").lower().strip()
    
    if hours_studied_today_text == "done":
        if total_days == 0:
            print("Total hours: 0, No. of days: 0, Average: 0")
        else:
            average = total_hours/total_days
            print(f"Total hours: {total_hours}, No. of days: {total_days}, Average: {average:.2f}")
            
        break
    
    hours_studied_today = float(hours_studied_today_text)
    if hours_studied_today < 0:
        print("Enter valid hours.")
        continue
    
    total_hours += hours_studied_today    
    total_days += 1