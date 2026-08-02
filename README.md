# Python Report Automation

## Overview

This project automates monthly sales reports using Python.

The program:

- Loads multiple event files
- Cleans and validates data
- Standardizes schemas
- Merges reference tables
- Generates KPI reports
- Render report
- Exports formatted Excel reports

---

## Input

Monthly files

- Enrolled
- Billable
- First Draft Cleared
- Cancelled

Reference files
- Ref: Agent Reference, Vendor Reference

---

## Output

Excel report including

- Pivot Tables


---

## Technologies

- Python
- Pandas
- NumPy
- OpenPyXL

---

## Project Structure

```
ReportAutomation
│
├── modules/
├── templates/
├── data/
├── output/
├── main.py
├── requirements.txt
└── README.md
```