
# app.py

from service import add_request, get_requests


def show_menu():
    print("\n===== CITIZENCONNECT =====")
    print("1. Submit a service request")
    print("2. View all requests")
    print("3. Exit")


def submit_request():
    citizen = input("Citizen name: ")
    category = input("Service category: ")
    description = input("Request description: ")

    priority = input("Priority (Low/Medium/High): ").strip().title()

    if not priority:
        priority = "Medium"

    try:
        request = add_request(
            citizen,
            category,
            description,
            priority
        )
        print(f"\nRequest submitted successfully. ID: {request['id']}")
    except ValueError as error:
        print(f"\nError: {error}")


def display_requests():
    all_requests = get_requests()

    if not all_requests:
        print("\nNo requests available.")
        return

    print("\n===== SERVICE REQUESTS =====")

    for request in all_requests:
        print(f"\nID: {request['id']}")
        print(f"Citizen: {request['citizen']}")
        print(f"Category: {request['category']}")
        print(f"Description: {request['description']}")
        print(f"Priority: {request['priority']}")
        print(f"Status: {request['status']}")


def main():
    while True:
        show_menu()
        choice = input("\nSelect an option: ")

        if choice == "1":
            submit_request()
        elif choice == "2":
            display_requests()
        elif choice == "3":
            print("Thank you for using CitizenConnect.")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
