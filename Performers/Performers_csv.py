import csv
import os

# csv file location

FILE_NAME = os.path.join(
    os.path.dirname(__file__),
    "performers.csv"
)

Fields = [
    "Performer_ID",
    "Name",
    "Genre",
    "Contact_email",
    "Status"
]

#create csv file if it dosent exist
def intialise_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
            writer = csv.DictWriter(file, fieldnames = Fields)
            writer.writeheader()

# read performers from csv

def read_performers():
    with open(FILE_NAME, "r", newline = "", encoding = "utf-8") as file:
        return list(csv.DictReader(file))


# save performers to csv

def save_performers(performers):
    with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
        writer = csv.DictWriter(file, fieldnames= Fields)
        writer.writeheader()
        writer.writerows(performers)

# generate new performer ID

def generate_ID(performers):
    numbers = []

    for performer in performers:
        number = int(performer["Performer_ID"][1:])
        numbers.append(number)

    next_number = max(numbers, default = 0) + 1
    return f"P{next_number:03d}"

# add performer to performers csv

def add_performer():
    performers = read_performers()

    performer = {
        "Performer_ID": generate_ID(performers),
        "Name": input("Enter performer name: "),
        "Genre": input("Enter music genre: "),
        "Contact_email": input("Enter contact email: "),
        "Status": input("Enterstatus (confirmed/pending): ")
    }

    performers.append(performer)
    save_performers(performers)

    print("Performer added succefully")


# read performers csv file

def view_performers():
    performers = read_performers()

    if not performers:
        print("no performers found.")
        return

    for performer in performers:
        print("----------------------------")
        for field, value in performer.items():
            print(f"{field}: {value}")


# update performers csv file

def update_performer():
    view_performers()
    performers = read_performers()
    performer_id = input("Enter performer ID to update: ")

    for performer in performers:
        if performer["Performer_ID"].lower() == performer_id.lower():
            performer["Name"] = input("Enter new name: ")
            performer["Genre"] = input("Enter new genre: ")
            performer["Contact_email"] = input("enter new email: ")
            performer["Status"] = input("Enter new status: ")

            save_performers(performers)
            print("Performer updated succefully")
            return
        
    print("performer not found")
    


#delete performer from csv file

def  delete_performer():
    view_performers()
    performers = read_performers()
    performer_id = input("Enter performer ID to delete: ")

    updated_performers = [
        performer for performer in performers if performer["Performer_ID"].lower() != performer_id.lower()
    ]

    if len(updated_performers) == len(performers):
        print("performer not found.")
    else:
        save_performers(updated_performers)
        print("performer deleted succefully")

# main menu

def main():
    intialise_file()

    while True:
        print("\n==== PERFORMER MANAGMENT ====")
        print("""
        1. Add performer
        2. View performer 
        3. Update performer 
        4. Delete performer 
        5. Exit""")

        choice = input("Choose an option: ")

        if choice == "1":
            add_performer()
        elif choice == "2":
            view_performers()
        elif choice == "3":
            update_performer()
        elif choice == "4":
            delete_performer()
        elif choice == "5":
            print("Exiting performer system.")
            break
        else:
            print("Invalid choice, try again.")
            continue

if __name__ == "__main__":
    main()
