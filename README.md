# Booked Sits Manager

A simple tool to manage and check office room seat availability from an Excel booking file.

## Description

This project reads an Excel file containing room bookings and displays the available seats for the upcoming week. 

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone or download this repository

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Configuration

Edit `config/settings.py` to configure:

- `EXCEL_PATH`: Path to your Excel booking file
- `ROOMS_SITS`: Dictionary mapping room IDs to their seat capacity
- `WEEKDAY_TRANSLATIONS`: Day name translations (optional)

## Usage

Run the main script:

```bash
python main.py
```

The script will:
1. Read the Excel booking file
2. Calculate available seats for each day of the upcoming week (starting Monday)
3. Display a summary showing available rooms and total seats per day

## Output Example

```
Lunedì 20: 3.8 (6) + 1.A (10) [16 posti]
Martedì 21: 1.B (6) + 2.D (8) [14 posti]
...
```

