print("----- AI Study Planner -----")

# Step 1: Input
subjects = input("Enter subjects (comma separated): ").split(",")
hours_per_day = int(input("Enter study hours per day: "))
days = int(input("Enter number of days: "))

# Step 2: Clean input
subjects = [sub.strip() for sub in subjects]

# Step 3: Plan generation
print("\n--- Study Plan ---")

for day in range(1, days + 1):
    print(f"\nDay {day}:")
    
    for sub in subjects:
        time_per_subject = hours_per_day // len(subjects)
        print(f"{sub}: {time_per_subject} hours")