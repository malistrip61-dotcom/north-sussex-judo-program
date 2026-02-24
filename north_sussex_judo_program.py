
# filename - north_sussex_judo_program.py
# North Sussex Judo Program
# Unit 1 Programming (HND Cyber Security)

TRAINING_PLANS = {
    "Beginner": 25.00,
    "Intermediate": 30.00,
    "Elite": 35.00
}

PRIVATE_TUITION = 9.50
COMPETITION_FEE = 22.00
WEEKS_PER_MONTH = 4

athletes = {}
application_running = True


def add_athlete():
    print("\nAdding new athlete to the program")

    name = input("Input Athlete Name: ")
    age = int(input("Input Athlete Age: "))
    weight = int(input("Input Athlete Weight: "))
    coaching_hours = int(input("Enter the amount of Coaching Hours (0-9): "))
    competitions = int(input("How many competitions this month? (0-3): "))

    # Determine weight category
    if weight <= 66:
        weight_category = "Flyweight"
    elif weight <= 73:
        weight_category = "Lightweight"
    elif weight <= 81:
        weight_category = "Light Middleweight"
    else:
        weight_category = "Other"

    coaching_cost = coaching_hours * PRIVATE_TUITION
    competition_cost = competitions * COMPETITION_FEE
    total_cost = coaching_cost + competition_cost

    athlete = {
        "name": name,
        "age": age,
        "weight": weight,
        "weight category": weight_category,
        "coaching hours": coaching_hours,
        "competitions": competitions,
        "total coaching cost": coaching_cost,
        "total competition cost": competition_cost,
        "total cost": total_cost
    }

    athletes[name] = athlete
    print("Successfully added:", name)


def show_athlete():
    name = input("Enter athlete name to search: ")

    if name not in athletes:
        print("Athlete not found.")
        return

    athlete = athletes[name]

    print("\nAthlete Information")
    print("Name:", athlete["name"])
    print("Age:", athlete["age"])
    print("Weight:", athlete["weight"])
    print("Weight Category:", athlete["weight category"])
    print("Coaching Hours:", athlete["coaching hours"])
    print("Competitions This Month:", athlete["competitions"])
    print("Total Coaching Cost £", athlete["total coaching cost"])
    print("Total Competition Cost £", athlete["total competition cost"])
    print("Total Monthly Cost £", athlete["total cost"])


def show_all_athletes():
    if len(athletes) == 0:
        print("No athletes added yet.")
        return

    print("\nCurrent Athletes:", len(athletes))
    for name in athletes:
        print("-", name)


def home_menu():
    while True:
        print("\nNorth Sussex Judo Program")
        print("1. Add Athlete")
        print("2. Show Athlete Details")
        print("3. Show All Athletes")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_athlete()
        elif choice == "2":
            show_athlete()
        elif choice == "3":
            show_all_athletes()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid option, try again.")


home_menu()
