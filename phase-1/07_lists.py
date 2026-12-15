study_log = []

while True:
    hours_studied_text = input("Hours studied today: ").strip().lower()
    
    if hours_studied_text == "done":
        if len(study_log) == 0:
            print("No log entries yet.")
        else:
            print(study_log)
            print(f"No of Days: {len(study_log)}")
            print(f"Total hours: {sum(study_log)}")
            print(f"Best Day: {max(study_log)}")
            print(f"Worst Day: {min(study_log)}")
                    
            print(f"First Day: {study_log[0]}")
            print(f"Last Day: {study_log[-1]}")
        break

    hours_studied = float(hours_studied_text)
        
    if hours_studied < 0:
        print("Enter valid hours.")
        continue
    study_log.append(hours_studied)