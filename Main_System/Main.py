from CSV_Reader import (
    get_performers,
        get_stages,
        get_vendors,
        get_tickets,
        get_performances,
        get_ticket_sales,
        get_vendor_allocations
)

from Dashboard import show_dashboard

# function to display records

def display_records(title, records):

    print("=" * 20)
    print(title)
    print("=" * 20)

    if not records:
        print("No records found.")
        return

    for record in records:
        for key, value in record.items():
            print(f"{key}: {value}")

        print("-" * 20)

# main menu

def main():

    while True:

        print("""\n===================================
        \n MUSIC FESTIVAL MANAGMENT SYSTEM
        \n===================================""")

        print("""\n1. View performers
        \n2. View stages
        \n3. View vendors
        \n4. View tickets
        \n5. View secheduled performances
        \n6. View vendor allocations
        \n7. view ticket sales
        \n8. Festival dashboard
        \n9. Exit""")

        choice = input("\nEnter your choice (1-9): ")

        if choice == "1":
            display_records("performers", get_performers())
            input("Press enter to continue...")
        elif choice == "2":
            display_records("stages", get_stages())
            input("Press enter to continue...")
        elif choice == "3":
            display_records("vendors", get_vendors())
            input("Press enter to continue...")
        elif choice == "4":
            display_records("tickets", get_tickets())
            input("Press enter to continue...")
        elif choice == "5":
            display_records("scheduled performances", get_performances())
            input("Press enter to continue...")
        elif choice == "6":
            display_records("vendor allocations", get_vendor_allocations())
            input("Press enter to continue...")
        elif choice == "7":
            display_records("ticket sales", get_ticket_sales())
            input("Press enter to continue...")
        elif choice == "8":
            show_dashboard()
            input("Press enter to continue...")
        elif choice == "9":
            print("\nthank you for useing the music festival managment system.")
            break
        else:
            print("\ninvalid choice, please enter a number from 1 to 9.")
            continue

#run the main program

if __name__ == "__main__":
    main()

        


