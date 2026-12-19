from CSV_Reader import (
    get_performers,
    get_stages,
    get_vendors,
    get_tickets,
    get_performances,
    get_ticket_sales,
    get_vendor_allocations
)

def show_dashboard():

    #get data from all csv files
    performers = get_performers()
    stages = get_stages()
    vendors = get_vendors()
    tickets = get_tickets()

    performances = get_performances()
    vendor_allocations = get_vendor_allocations()
    ticket_sales = get_ticket_sales()

    #calculate ticket information
    total_tickets_sold = sum(
        int(sale["PLACEHOLDER"]) for sale in ticket_sales
    )

    total_reveneue = sum(
        float(sale["PLACEHOLDER"]) for sale in ticket_sales 
    )

# display dashboard

print("""
\n===================================
\n     MUSIC FETIVAL DASHBOARD
\n===================================
""")

print("\n---- CORE SYSTEMS ----")

print(f"Total performers: {len(performers)}")
print(f"Total stages: {len(PLACEHOLDER)}") # stage number variable 
print(f"Total Vendors: {len(PLACEHOLDER)}") # vendor number variable 
print(f"Ticket Categories: {len(PLACEHOLDER)}") # name of tickets sold varaible

print("\n ---- COMPOSITE COMPONENTS ----")

print(f"Scheduled performances: {len(PLACEHOLDER)}")
print(f"Vendor allocations: {len(PLACEHOLDER)}")

print("\n ---- TICKETS SALES SUMMARY ----")

print("""Total tickets sold: {total_tickets_sold}
\n Total revenue: £{total_revenue:.2f}""")

print("""\n ===================================
\n END OF DASHBOARD 
\n ===================================""")

print("""
\n===================================
\n          END OF DASHBOARD
\n===================================
""")