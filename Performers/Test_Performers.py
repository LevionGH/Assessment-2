import csv
import pytest
import sys
import os


TEST_DIR = os.path.dirname(__file__)

sys.path.insert(0, TEST_DIR)

import Performers_csv as Performers

# set up temp CSV file for tests
@pytest.fixture

def setup_file(tmp_path, monkeypatch):

    test_file = tmp_path / "Performers.csv"

    # create sample CSV data

    with open(test_file, "w", newline = "", encoding = "utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Performer_ID",
            "Name",
            "Genre",
            "Contact_email",
            "Status"
        ])
        writer.writerow([
            "P001",
            "starlight",
            "Pop",
            "starlight@email.com",
            "confirmed"
        ])

        # make performers_py use the temp file
        monkeypatch.setattr(Performers, "FILE_NAME", str(test_file))

        return test_file

# Test 1: read performers

def test_read_performers(setup_file):

    data = Performers.read_performers()

    assert len(data) == 1
    assert data[0]["Performer_ID"] == "P001"
    assert data[0]["Name"] == "starlight"

# Test 2: generate next performer ID

def test_generate_ID():

    sample_data = [
        {"Performer_ID": "P001"},
        {"Performer_ID": "P002"}
    ]

    assert Performers.generate_ID(sample_data) == "P003"

# Test 3: generate first performer ID

def test_generate_first_ID():

    assert Performers.generate_ID([]) == "P001"


# Test 4: save performer

def test_save_performers(setup_file):

    sample_date = [
        {
            "Performer_ID": "P001",
            "Name": "starlight",
            "Genre": "Pop",
            "Contact_email": "starlight@email.com",
            "Status": "confirmed"
        }
    ]

    Performers.save_performers(sample_date)
    
    data = Performers.read_performers()

    assert len(data) == 1
    assert data[0]["Name"] == "starlight"


# Test 5: add performer

def test_add_performer(setup_file, monkeypatch):

    inputs = iter([
        "DJ alex",
        "electronic",
        "alex@email.com",
        "confirmed"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    Performers.add_performer()

    data = Performers.read_performers()

    assert len(data) == 2
    assert data[1]["Performer_ID"] == "P002"
    assert data[1]["Name"] == "DJ alex"


# Test 6: update performer

def test_update_performer(setup_file, monkeypatch):

    inputs = iter([
        "P001",
        "starlight updated",
        "Pop",
        "starlight@email.com",
        "confirmed",
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    Performers.update_performer()

    data = Performers.read_performers()

    assert data[0]["Name"] == "starlight updated"
    assert data[0]["Genre"] == "Pop"


# Test 7: delete performer

def test_delete_performer(setup_file, monkeypatch):

    monkeypatch.setattr("builtins.input", lambda _: "P001")

    Performers.delete_performer()

    data = Performers.read_performers()

    assert len(data) == 0

# Test 8: invlaid performer ID when updateing

def test_update_invalid_ID(setup_file, monkeypatch):

    monkeypatch.setattr("builtins.input", lambda _: "P999")

    Performers.update_performer()

    data = Performers.read_performers()

    assert len(data) == 1
    assert data[0]["Performer_ID"] == "P001"

# Test 9: invalid performer ID when deleting

def test_delete_invalid_ID(setup_file, monkeypatch):

    monkeypatch.setattr("builtins.input", lambda _: "P999")

    Performers.delete_performer()
    
    data = Performers.read_performers()
    
    assert len(data) == 1
    assert data[0]["Performer_ID"] == "P001"

# Test 10: check CSV fields

def test_csv_fields(setup_file):

    data = Performers.read_performers()

    expected_fields = [
        "Performer_ID",
        "Name",
        "Genre",
        "Contact_email",
        "Status"
    ]

    assert list(data[0].keys()) == expected_fields