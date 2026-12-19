# PLEASE DO NOT RUN IT WILL MAKE A CSV, PLEASE MAKE YOUR CSV IN THE CORRECT FILE (STAGES, TICKETS, VENDORS) 

import csv
import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "COMPONENT.csv") # please change COMPONENT to whatever you want to name the csv


#csv column headings

Fields = [ # please fill in with required fields in csv format "title1", "title2", "title3"
    "",
    "",
    "",
    "",
]

def initialise_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
            writer = csv.DictWriter(file, fieldnames = Fields)
            writer.writeheader()

def read_records(): # change records to whatever component you are doing (ensure it is the same throughout the file)
    with open(FILE_NAME, "r", newline = "", encoding = "utf-8") as file:
        return list(csv.DictReader(file))

def save_records(records): # change records to whatever component you are doing (ensure it is the same throughout the file)
    with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
        writer = csv.DictWriter(file, fieldnames = Fields)
        writer.writeheader()
        writer.writerows(records) # change records to whatever component you are doing (ensure it is the same throughout the file)

def generate_ID(records): # change records to whatever component you are doing (ensure it is the same throughout the file)
    numbers = []

    for record in records: # change record to whatever component you are doing (ensure it is the same throughout the file)
        number = int(record["ID"][1:]) # change ID to whatever the ID field is called in your csv
        numbers.append(number)

    next_number = max(numbers, default = 0) + 1
    return f"C{next_number:03d}" # change C to whatever letter you want to use for your component (preferasbly the first letter of the component name)

def add_record(): # change record to whatever component you are doing (ensure it is the same throughout the file)
    pass # please fill in with code to add a record to the csv file

def view_record(): # change record to whatever component you are doing (ensure it is the same throughout the file)
    pass # please fill in with code to view a record from the csv file

def update_record(): # change record to whatever component you are doing (ensure it is the same throughout the file)
    pass # please fill in with code to update a record in the csv file

def delete_record(): # change record to whatever component you are doing (ensure it is the same throughout the file)
    pass # please fill in with code to delete a record from the csv file    

def main():
    initialise_file()

    while True:
        print("\n --- COMPONENT MANAGEMENT ---") # please change COMPONENT to whatever component you are doing
        print("\n 1. add record")
        print("\n 2. view record")
        print("\n 3. update record")
        print("\n 4. delete record")
        print("\n 5. exit")

        choice = input("enter an option (1-5): ")

        if choice == "1":
            add_record() # change to whatever add function is called
        elif choice == "2":
            view_record() # change to whatever view function is called
        elif choice == "3":
            update_record() # change to whatever update function is called
        elif choice == "4":
            delete_record() # change to whatever delete function is called
        elif choice == "5":
            break
        else:
            print("invalid choice, try again.")
            continue

if __name__ == "__main__":
    main()