# Smart Study Planner
# This program helps students organize their study time.


def get_positive_number(prompt):
    """Ask the user for a positive whole number."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        if number > 0:
            return number

        print("Please enter a number greater than zero.")


def calculate_pages_per_day(total_pages, number_of_days):
    """Calculate the average number of pages per day."""
    return total_pages / number_of_days


def display_daily_schedule(total_pages, number_of_days):
    """Distribute pages fairly across the available days."""
    pages_per_day = total_pages // number_of_days
    remaining_pages = total_pages % number_of_days

    for day in range(1, number_of_days + 1):
        daily_pages = pages_per_day

        if day <= remaining_pages:
            daily_pages += 1

        print(f"Day {day}: {daily_pages} pages")


def main():
    print("=========================")
    print("    SMART STUDY PLANNER")
    print("=========================")
    print("Welcome! Let's organize your study time.")

    number_of_subjects = get_positive_number(
        "How many subjects do you have? "
    )

    subjects = []

    for subject_number in range(1, number_of_subjects + 1):
        subject = input(
            f"Enter the name of subject {subject_number}: "
        ).strip()

        while subject == "":
            print("The subject name cannot be empty.")
            subject = input(
                f"Enter the name of subject {subject_number}: "
            ).strip()

        subjects.append(subject)

    print("\nYour subjects are:")
    for subject in subjects:
        print(f"- {subject}")

    number_of_days = get_positive_number(
        "\nHow many days do you have to study? "
    )

    for subject in subjects:
        total_pages = get_positive_number(
            f"\nHow many pages do you need to study for {subject}? "
        )

        average_pages = calculate_pages_per_day(
            total_pages,
            number_of_days
        )

        print("\n-------------------------")
        print(f"Subject: {subject}")
        print(f"Total pages: {total_pages}")
        print(f"Average pages per day: {average_pages:.2f}")
        print("Daily study schedule:")

        display_daily_schedule(total_pages, number_of_days)

    print("\n===== YOUR STUDY PLANNER =====")
    print(f"Available days: {number_of_days}")
    print("Study plan created successfully!")


main()
