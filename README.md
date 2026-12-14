# Music Festival Management System - Stage Management Subsystem

## Overview
This repository contains the **Stage Management** core component developed for the CIS1702 Programming One coursework at Edge Hill University. This CLI allows festival operators to securely manage stage infrastructure, ensuring data persistence via CSV files.

## Features
- **Add Stages:** Create new stage entries with a unique name, capacity, and location (includes data validation for positive capacities and unique keys).
- **View Stages:** Display a formatted list/table of all currently registered festival stages.
- **Update Stages:** Modify existing stage capacity or location data.
- **Delete Stages:** Remove obsolete stage records safely with confirmation prompts.
- **CSV Persistence:** Automatically handles file initialization (`stages.csv`) and saves state across runs.

## Prerequisites
- Python 3.10 or higher
- `pytest` (for running unit tests)

## Installation & Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/LevionGH/Assessment-2.git

## Currently a Work in Progress.