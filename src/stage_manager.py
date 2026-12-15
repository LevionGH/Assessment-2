import os
import csv


def load_stages(filename="stages.csv"):
    if not os.path.exists(filename):
        return []

    stages = []
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                clean_row = {key.strip(): value.strip() for key, value in row.items() if key}
                if 'capacity' in clean_row:
                    try:
                        clean_row['capacity'] = int(clean_row['capacity'])
                    except ValueError:
                        pass
                stages.append(clean_row)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
    
    return stages

def save_stages(filename, stages):

    pass

def add_stage(stages, name, capacity, location):

    pass

def update_stage(stages, name, new_capacity, new_location):

    pass

def delete_stage(stages, name):

    pass

def view_stages(stages):

    pass