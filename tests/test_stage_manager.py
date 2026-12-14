import os
import pytest
from src.stage_manager import load_stages, save_stages, add_stage, update_stage, delete_stage, view_stages, save_stages

def test_load_stages_file_not_found(tmp_path): # I'll figure out better names later
    # Test T01, Loading a non existent file safely returns an empty list
    non_existent_file = tmp_path / "missing_stages.csv"
    result = load_stages(str(non_existent_file))
    assert result == []

def test_load_stages_valid_file(tmp_path):
    # Test T02, Loading a populated CSV file correctly makes the rows into dictionaries
    csv_file = tmp_path / "stages.csv"
    csv_file.write_text("name, capacity, location\nMain Stage, 5000, North Field\nAcoustic Tent, 500, Woods Area\n")

    result = load_stages(str(csv_file))

    assert len(result) == 2
    assert result[0]["name"] == "Main Stage"
    assert result[0]["capacity"] == 5000
    assert result[1]["location"] == "Woods Area"

def test_add_stage_normal():
    # Test T03, Add stage with valid data
    stages = []
    success, msg = add_stage(stages, "Main Stage", 5000, "North Field")
    assert success is True
    assert len(stages) == 1
    assert stages[0]["name"] == "Main Stage"
    assert stages[0]["capacity"] == 5000

def test_add_stage_boundary():
    # Test T04, Add stage at minimum boundary capacity (1)
    stages = []
    success, msg = add_stage(stages, "Small Stage", 1, "Corner")
    assert success is True
    assert stages[0]["capacity"] == 1

def test_add_stage_erroneous_zero_capacity():
    # Test T05, Add stage with zero capacity
    stages = []
    success, msg = add_stage(stages, "Bad Stage", 0, "Field")
    assert success is False
    assert len(stages) == 0

def test_add_stage_erroneous_negative_capacity():
    # Test T06, Add stage with negative capacity
    stages = []
    success, msg = add_stage(stages, "Bad Stage", -50, "Field")
    assert success is False
    assert len(stages) == 0

def test_add_stage_erroneous_duplicate_name():
    # Test T07, Add stage with duplicate name
    stages = [{"name": "Main Stage", "capacity": 5000, "location": "North Field"}]
    success, msg = add_stage(stages, "Main Stage", 2000, "East Field")
    assert success is False
    assert len(stages) == 1

def test_view_stages_populated(capsys):
    # Test T09, view stages when list is populated
    stages = [{"name": "Main Stage", "capacity": 5000, "location": "North Field"}]
    view_stages(stages)
    captured = capsys.readouterr()
    assert "Main Stage" in captured.out
    assert "5000" in captured.out

def test_view_stages_empty(capsys):
    # Test T10, View stages when list is empty
    stages = []
    view_stages(stages)
    captured = capsys.readouterr()
    assert "No stages found" in captured.out

def test_update_stage_normal():
    # Test T11, update existing stage details
    stages = [{"name": "Main Stage", "capacity": 5000, "location": "North Field"}]
    success, msg = update_stage(stages, "Main Stage", 6000, "Updated Field")
    assert success is True
    assert stages[0]["capacity"] == 6000
    assert stages[0]["location"] == "Updated Field"

def test_update_stage_not_found():
    # Test T12, update stage that does not exist
    stages = []
    success, msg = update_stage(stages, "Ghost Stage", 1000, "No where")
    assert success is False

def test_delete_stage_normal():
    # Test T14, delete an existing stage
    stages = [{"name": "Main Stage", "capacity": 5000, "location": "North Field"}]
    success, msg = delete_stage(stages, "Main Stage")
    assert success is True
    assert len(stages) == 0

def test_delete_stage_not_found():
    # Test T15, delete a stage that doesn't exist
    stages = []
    success, msg = delete_stage(stages, "Ghost Stage")
    assert success is False

def test_save_stages_persists_data(tmp_path):
    # Test T16, file saving
    csv_file = tmp_path / "stages.csv"
    stages = [{"name": "Stage A", "capacity": 1000, "location": "Field A"}]
    
    success = save_stages(str(csv_file), stages)
    assert success is True
    
    # verify file contents
    content = csv_file.read_text()
    assert "Stage A" in content
    assert "1000" in content