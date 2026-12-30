
import csv
import os

FILE_NAME = os.path.join(os.path.dirname(__file__), "vendor_list.csv")


#csv column headings
Fields = [
    "vendor_name",
    "vendor_ID",
    "vendor_product",
    "vendor_preferred_contact",
    "vendor_contact_info"
]

def initialise_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
            writer = csv.DictWriter(file, fieldnames = Fields)
            writer.writeheader()
    return

def read_vendors():
    with open(FILE_NAME, "r", newline = "", encoding = "utf-8") as file:
        return list(csv.DictReader(file))

def save_vendors(vendors):
    with open(FILE_NAME, "w", newline = "", encoding = "utf-8") as file: 
        writer = csv.DictWriter(file, fieldnames = Fields)
        writer.writeheader()
        writer.writerows(vendors)
    return

def generate_ID(vendors):
    numbers = []
    for vendor in vendors:
        number = int(vendor["vendor_ID"][1:])
        numbers.append(number)
    next_number = max(numbers, default = 0) + 1
    return f"V{next_number:03d}"

def add_vendor():
    vendors = read_vendors()
    id = generate_ID(vendors)
    print(f"Vendor ID: {id}")
    print("Enter the vendor's name.")
    name = input(">>>   ").strip().title() # I personally prefer to handle string modification prior to use.
    print(f"Enter {name}'s product.") # This methodology also lets me refer to them without repeating the modification.
    product = input(">>>   ").strip().title()
    print(f"What is {name}'s preferred contact method?")
    method = input(">>>   ").strip().title()
    print(f"And how do we reach {name}'s {method}?")
    contact = input(">>>   ").strip()
    vendor = {
        "vendor_ID": id,
        "vendor_name": name,
        "vendor_product": product,
        "vendor_preferred_contact": method,
        "vendor_contact_info": contact
    }
    return

def view_vendor(dofull):
    vendors = read_vendors()

    if len(vendors) == 0:
        print("There are currently no vendors.")
    else:
        for vendor in vendors:
            print("--------------------------------")
            if dofull:
                for field, answer in vendors.items:
                    field_clean = (field.replace("_", " ")).title()
                    print(f"{field_clean} - {answer}")
            else:
                print(f"{vendor["vendor_ID"]} ({vendor["vendor_name"]})")
    return


def update_vendor():
    vendors = read_vendors()
    view_vendor(False)
    print("Enter a vendor ID to change details.")
    target_vendor = input(">>>   ")
    vendor_data_types = ("vendor_name", "vendor_product", "vendor_preferred_contact", "vendor_contact_info")
    for vendor in vendors:
        if vendor["vendor_ID"].lower() == target_vendor.lower() or vendor["vendor_name"].lower() == target_vendor.lower(): #A contingency in case of user error.
                for datatype in vendor_data_types:
                    datatype_clean = datatype.replace("_", " ")
                    print(f"Enter new {datatype_clean}. Press enter to leave as {vendor[datatype]}")
                    replacement = (">>>   ")
                    if replacement.strip() != "":
                        vendor[datatype] = replacement.strip().title()
    return

def delete_vendor():
    vendors = read_vendors()
    view_vendor(False)
    print("Enter a vendor ID to delete that vendor.")
    target_vendor = input(">>>   ")
    updated_vendor_list = [
        vendor for vendor in vendors if vendor["vendor_ID"].lower() != target_vendor.lower() and vendor["vendor_name"].lower() != target_vendor.lower()
    ]
    if len(updated_vendor_list) == len(vendors):
        print(f"Vendor {target_vendor} not found.")
    else:
        save_vendors(updated_vendor_list)
        print(f"Vendor {target_vendor} removed.")
    return

def main():
    initialise_file()

    while True:
        print("\n --- VENDOR MANAGEMENT ---") # please change COMPONENT to whatever component you are doing
        print("\n 1. Add a vendor")
        print("\n 2. View vendors")
        print("\n 3. Update a vendor")
        print("\n 4. Delete a vendor")
        print("\n 5. Exit program")

        choice = input("Enter an option (1-5): ").strip()

        if choice == "1" or choice.lower().find("add") != -1: # All choices are modified from the original to this for QOL.
            add_vendor()
        elif choice == "2" or choice.lower().find("view") != -1:
            view_vendor(True)
        elif choice == "3" or choice.lower().find("update") != -1:
            update_vendor()
        elif choice == "4" or choice.lower().find("delete") != -1:
            delete_vendor()
        elif choice == "5" or choice.lower().find("exit") != -1:
            break
        else:
            print("invalid choice, try again.")
            continue

if __name__ == "__main__":
    main()
