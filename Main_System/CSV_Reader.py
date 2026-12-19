import csv
import os

# get main project folder
Base_Dir = os.path.dirname(os.path.dirname(__file__)
)

# Folder locations
Performers.Dir = os.path.join(Base_Dir, "Performers")
Stages.Dir = os.path.join(Base_Dir, "stages")
Tickets.Dir = os.path.join(Base_Dir, "tickets")
Vendors.Dir = os.path.join(Base_Dir, "vendors")
Composite.Dir = os.path.join(Base_Dir, "Composite_Components")

# General function to read csv file
def read_csv(folder, filename):
    filepath = os.path.join(folder, filename)

    if not os.path.exists(filepath):
        print(f"warning: {filename} not found.")
        return []
    with open(filepath, "r", newline = "", encoding = "utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)

# read core components csv files (PLACEHOLDER USED UNTIL OTHER CSV FILES MADE)

def get_performers():
    return read_csv(Performers.dir, "performers.csv")

def get_stages():
    return read_csv(Stages.dir, "PLACEHOLDER")

def get_vendors():
    return read_csv(Vendors.dir, "PLACEHOLDER")

def get_tickets():
    return read_csv(Tickets.dir, "PLACEHOLDER")

# read composite components csv files (PLACEHOLDER used until csv files are made)

def get_performances():
    return read_csv(Composite_Dir, "PLACEHOLDER")

def get_vendor_allocations():
    return read_csv(Composite_Dir, "PLACEHOLDER")

def get_ticket_sales():
    return read_csv(Composite_Dir, "PLACEHOLDER")