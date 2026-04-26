import sys

# Simple in-memory database
users = {}
health_data = {}

# ---------------- AUTH SYSTEM ----------------
def register():
    print("\n--- Register ---")
    name = input("Enter name: ")
    age = input("Enter age: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    users[email] = {
        "name": name,
        "age": age,
        "password": password
    }

    print("Registration successful!\n")


def login():
    print("\n--- Login ---")
    email = input("Enter email: ")
    password = input("Enter password: ")

    if email in users and users[email]["password"] == password:
        print("Login successful!\n")
        return email
    else:
        print("Invalid credentials!\n")
        return None


# ---------------- MEDICAL HISTORY ----------------
def medical_history(user):
    print("\n--- Medical History ---")
    diseases = input("Enter diseases: ")
    prescriptions = input("Enter prescriptions: ")
    allergies = input("Enter allergies: ")

    health_data[user] = health_data.get(user, {})
    health_data[user]["medical"] = {
        "diseases": diseases,
        "prescriptions": prescriptions,
        "allergies": allergies
    }

    print("Medical data saved!\n")


# ---------------- WELLNESS TRACKING ----------------
def wellness_tracking(user):
    print("\n--- Wellness Tracking ---")
    heart_rate = int(input("Heart Rate: "))
    bp = input("Blood Pressure: ")
    sleep = float(input("Sleep hours: "))
    steps = int(input("Daily steps: "))

    health_data[user] = health_data.get(user, {})
    health_data[user]["wellness"] = {
        "heart_rate": heart_rate,
        "bp": bp,
        "sleep": sleep,
        "steps": steps
    }

    print("Wellness data saved!\n")


# ---------------- ANALYTICS ----------------
def analytics(user):
    print("\n--- Analytics ---")

    data = health_data.get(user, {}).get("wellness", {})

    if not data:
        print("No wellness data available.\n")
        return

    # BMI (dummy calculation)
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (m): "))
    bmi = weight / (height ** 2)

    print(f"BMI: {bmi:.2f}")

    # Simple health score
    score = 100
    if data["heart_rate"] > 100:
        score -= 20
    if data["sleep"] < 6:
        score -= 20

    print(f"Health Score: {score}")

    # Emergency detection
    if data["heart_rate"] > 120:
        print("⚠ Emergency Detected!")
        send_alert(user)
    else:
        print("No emergency.\n")


# ---------------- DOCTOR ACCESS ----------------
def doctor_access(user):
    print("\n--- Doctor Access ---")
    print("1. View Reports")
    print("2. Add Notes")

    choice = input("Choose option: ")

    if choice == "1":
        print(health_data.get(user, {}))
    elif choice == "2":
        note = input("Enter note: ")
        health_data[user]["doctor_note"] = note
        print("Note added!\n")


# ---------------- ALERT SYSTEM ----------------
def send_alert(user):
    print(f"🚨 Alert sent to doctor/family for {user}!\n")


# ---------------- REPORT ----------------
def generate_report(user):
    print("\n--- Health Report ---")
    print(health_data.get(user, {}))
    print("Report generated!\n")


# ---------------- DASHBOARD ----------------
def dashboard(user):
    while True:
        print("\n--- Dashboard ---")
        print("1. Medical History")
        print("2. Wellness Tracking")
        print("3. Analytics")
        print("4. Doctor Access")
        print("5. Generate Report")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            medical_history(user)
        elif choice == "2":
            wellness_tracking(user)
        elif choice == "3":
            analytics(user)
        elif choice == "4":
            doctor_access(user)
        elif choice == "5":
            generate_report(user)
        elif choice == "6":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice!")


# ---------------- MAIN SYSTEM ----------------
def main():
    while True:
        print("\n--- Smart Health System ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user:
                dashboard(user)
        elif choice == "3":
            print("System Ended.")
            sys.exit()
        else:
            print("Invalid choice!")


# Run system
if __name__ == "__main__":
    main()