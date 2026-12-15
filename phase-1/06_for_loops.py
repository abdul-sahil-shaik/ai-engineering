multiplication_text = input("Enter the number: ")
multiplication_number = int(multiplication_text)

for number in range(1, 11):
    print(f"{multiplication_number} x {number} = {multiplication_number * number}")
    
days_log_text = input("How many days to log: ")
days_log_number = int(days_log_text)

total_hours = 0

if days_log_number <= 0:
    print("Total hours: 0, Average: 0")
else:
    for day in range(1, days_log_number+1):
        total_hours_text = input(f"Day {day} hours: ")
        total_hours += float(total_hours_text)

    average = total_hours/days_log_number
    print(f"Total hours: {total_hours}, Average: {average:.2f}")

my_name = input("Enter your name: ").lower().strip()
vowels_count = 0

for ch in my_name:
    if ch in "aeiou":
        vowels_count += 1
        
print(f"Total vowels: {vowels_count}")