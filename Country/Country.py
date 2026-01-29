# Name: Your Name
# Course: Your Course Number
# Lab: Country List Program

def display_menu():
    print("\nThe Country List Program")
    print("\nCOMMAND MENU")
    print("view - View a country")
    print("add  - Add a country")
    print("del  - Delete a country")
    print("exit - Exit program")


def create_dictionary():
    # Prepopulate dictionary with at least 3 countries
    return {
        "US": "United States",
        "CA": "Canada",
        "MX": "Mexico"
    }


def view_country(countries):
    print("\nAll country codes:")
    for key in countries:
        print(key)

    code = input("\nEnter country code: ").upper()
    if code in countries:
        print("Country name:", countries[code])
    else:
        print("Invalid country code.")


def add_country(countries):
    code = input("\nEnter country code: ").upper()
    if code in countries:
        print("Country code already exists.")
        return

    name = input("Enter country name: ")
    countries[code] = name
    print(name, "was added.")


def delete_country(countries):
    code = input("\nEnter country code: ").upper()
    if code in countries:
        name = countries.pop(code)
        print(name, "was deleted.")
    else:
        print("Invalid country code.")


def main():
    countries = create_dictionary()
    display_menu()

    while True:
        command = input("\nCommand: ").lower()

        if command == "view":
            view_country(countries)
        elif command == "add":
            add_country(countries)
        elif command == "del":
            delete_country(countries)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")


# Start the program
main()

