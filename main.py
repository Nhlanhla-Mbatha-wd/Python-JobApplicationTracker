import json
from pathlib import Path

DATA_FILE = Path("applications.json")


def load_applications():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []


def save_applications(applications):
    DATA_FILE.write_text(
        json.dumps(applications, indent=2),
        encoding="utf-8",
    )


applications = load_applications()

while True:
    print("\nJob Application Tracker")
    print("1. Add an application")
    print("2. View applications")
    print("3. Quit")

    choice = input("Choose 1, 2, or 3: ").strip()

    if choice == "1":
        company = input("Company: ").strip()
        role = input("Role: ").strip()

        applications.append({
            "company": company,
            "role": role,
            "status": "Applied",
        })

        save_applications(applications)
        print("Application saved!")

    elif choice == "2":
        if not applications:
            print("No applications yet.")
        else:
            for number, application in enumerate(applications, start=1):
                print(
                    f"{number}. {application['role']} at "
                    f"{application['company']} — {application['status']}"
                )

    elif choice == "3":
        print("Good luck with your applications!")
        break

    else:
        print("Please enter 1, 2, or 3.")
