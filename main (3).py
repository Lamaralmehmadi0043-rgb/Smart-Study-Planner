
# Smart Study Planner Project
# This program helps students organize their study time.

# Display the program title
print("=========================")
print("      SMART STUDY PLANNER      ")
print("=========================")

# Display a welcome message
print("Welcome! Let's organize your study time.")

# Ask the user to enter the number of the subjects
try:
    num_subject = int(input("How many subjects do you have? " ))
except ValueError:
    print("Please enter a valid number.")
    exit()

if num_subject <= 0:
    print("-------------------------")
    print("Please enter a number greater than zero.")
    exit()
else:
    print("Number of subjects accepted.")

# Create a list to store subjects
subjects = []

# Ask the user to enter subject names
for i in range(num_subject):
    subject = input("Enter subject name: ")
    subjects.append(subject)

print("\nYour subjects are: ")
for subject in subjects:
     print(subject)

# Ask for the number of days available
try:
    num_days = int(input("How many days do you have to study? "))
except ValueError:
    print("Please enter a valid number")
    exit()

if num_days <= 0:
    print("Please enter a number greater than zero.")
    exit()
else:
    print("Number of days accepted.")

 # Calculate pages for each subject

def calculate_pages_per_day(total_pages, days):
    return total_pages / days

for subject in subjects:
 #Ask the user to enter the number of pages

 try:
     pages = int(input(f"How many pages in {subject}? "))
 except ValueError:
     print("Please enter a valid number.")
     exit()

 if pages <= 0:
     print("Please enter a number greater than zero.")
     exit()
 else:
     print("Number of pages accepted.")
 #Calculate pages per day
     pages_per_day = calculate_pages_per_day(pages , num_days)
     print("-------------------------")
     print("subject:", subject)
     print("Total pages:", pages)
     print("pages per day:", pages_per_day)


 # Distribute pages across the available days
 whole_pages = pages// num_days
 remaining_pages = pages % num_days

 print("\nDaily study schedule:")

 for day in range(1,num_days + 1):
     daily_pages = whole_pages

     if day <= remaining_pages:
         daily_pages += 1
     else:
         daily_pages = remaining_pages

     print("day", day,":", daily_pages,pages)


 # Display the final study plan
print("\n===== YOUR STUDY PLANNER =====")

print("Available days:", num_days)

print("Study plan created successfully!")
