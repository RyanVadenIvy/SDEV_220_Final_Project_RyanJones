# Kitchen Schedule Builder

A desktop GUI application for managing weekly back-of-house restaurant schedules.

## Description

Kitchen Schedule Builder helps restaurant managers automatically generate weekly shift schedules for back-of-house staff, including Cooks, Prep, and Dishwashers. Users can add or remove employees, mark specific days as unavailable, and view a balanced 7-day shift table.

## Requirements

- Python 3.10 or newer
- `FreeSimpleGUI` (listed in `requirements.txt`)

## Setup

Open a terminal in the folder that contains this README.

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```


## How to run

```powershell
.venv\Scripts\python.exe src\main.py
```


**macOS / Linux (Terminal):**
```bash
.venv/bin/python src/main.py
```



## How to use

1. Enter an employee's name in the input box, choose their role (`Cook`, `Prep`, or `Dishwasher`), and click Add Staff.
2. Watch the schedule table update automatically with assigned `9:00 AM - 4:00 PM` or `11:00 AM - 4:00 PM` shifts across Monday through Sunday.
3. Click any employee row in the table, select a day from the dropdown menu, and click Toggle OFF / Available to mark a day off and regenerate the schedule, or click Remove Selected Staff to delete them from the schedule.

## Project structure

```text
SDEV_220_Final_Project_RyanJones/
├── README.md
├── requirements.txt
├── data/
└── src/
    └── main.py
```

## File paths

Program currently stores all schedule data in memory during runtime and does not open or read external files from the `data/` folder.

## Student information

- Name: Ryan Jones
- Course: SDEV 220
- Date: 12/19/26
