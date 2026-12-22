
import csv
import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "vendor_list.csv")


#csv column headings

Fields = [
    "vendor_name",
    "vendor_ID",
    "vendor_product",
    "vendor_location",
]

def initialise_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
            writer = csv.DictWriter(file, fieldnames = Fields)
            writer.writeheader()

def read_vendors():
    with open(FILE_NAME, "r", newline = "", encoding = "utf-8") as file:
        return list(csv.DictReader(file))

def save_vendors(vendors):
    with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
        writer = csv.DictWriter(file, fieldnames = Fields)
        writer.writeheader()
        writer.writerows(vendors)

def generate_ID(vendors):
    numbers = []

    for vendor in vendors:
        number = int(vendor["vendor_ID"][1:])
        numbers.append(number)

    next_number = max(numbers, default = 0) + 1
    return f"V{next_number:03d}"
def add_vendor():
    pass # please fill in with code to add a vendor to the csv file

def view_vendor():
    pass # please fill in with code to view a vendor from the csv file

def update_vendor():
    pass # please fill in with code to update a vendor in the csv file

def delete_vendor():
    pass # please fill in with code to delete a vendor from the csv file    

def main():
    initialise_file()

    while True:
        print("\n --- VENDOR MANAGEMENT ---") # please change COMPONENT to whatever component you are doing
        print("\n 1. Add a vendor")
        print("\n 2. View vendors")
        print("\n 3. Update a vendor")
        print("\n 4. Delete a vendor")
        print("\n 5. Exit program")

        choice = input("Enter an option (1-5): ")

        if choice == "1" or choice.lower().find("add") != -1: # All choices are modified from the original to this for QOL.
            add_vendor() # change to whatever add function is called
        elif choice == "2" or choice.lower().find("view") != -1:
            view_vendor() # change to whatever view function is called
        elif choice == "3" or choice.lower().find("update") != -1:
            update_vendor() # change to whatever update function is called
        elif choice == "4" or choice.lower().find("delete") != -1:
            delete_vendor() # change to whatever delete function is called
        elif choice == "5" or choice.lower().find("exit") != -1:
            break
        else:
            print("invalid choice, try again.")
            continue

if __name__ == "__main__":
    main()