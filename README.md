# Build Challenge

Python implementations of two programming assignments demonstrating object-oriented design and file processing.

## Assignments Overview

| Assignment | Description | Key Concepts |
|------------|-------------|--------------|
| [Assignment 1](./Assignment_1/) | Employee Payroll Calculator | OOP, Business Logic, Tax Brackets |
| [Assignment 2](./Assignment_2/) | Text Document Analyzer | File I/O, String Parsing, Statistics |

---

## Assignment 1 — Employee Payroll Calculator

**Objective**: Build a payroll system that computes monthly salary with progressive tax brackets and configurable deductions.

### Key Features
- Three employee types: FULL_TIME, PART_TIME, CONTRACTOR
- Progressive tax brackets (0%, 10%, 20%, 30%)
- Deductions: Health Insurance, Retirement (5%), Union Dues

### Quick Start
```bash
cd Assignment_1
python3 main.py
python3 -m unittest test_payroll -v
```

---

## Assignment 2 — Text Document Analyzer

**Objective**: Create a text analyzer that reads files, counts word frequencies, and generates statistical reports.

### Key Features
- Text normalization and tokenization
- Stop word filtering (60+ words)
- Top N words, prefix search, report export

### Quick Start
```bash
cd Assignment_2
python3 main.py
python3 -m unittest test_analyzer -v
```

---

## Requirements

- Python 3.9+
- No external dependencies (uses standard library only)

## Project Structure

```
├── Assignment_1/              # Payroll Calculator
│   ├── src/                   # Source code package
│   │   ├── employee.py
│   │   ├── payslip.py
│   │   └── payroll_processor.py
│   ├── main.py
│   ├── test_payroll.py
│   └── README.md
├── Assignment_2/              # Text Analyzer
│   ├── src/                   # Source code package
│   │   ├── text_reader.py
│   │   ├── word_counter.py
│   │   └── statistics_report.py
│   ├── main.py
│   ├── sample_text.txt
│   ├── test_analyzer.py
│   └── README.md
└── README.md
```

## Test Results

| Assignment | Tests | Status |
|------------|-------|--------|
| Assignment 1 | 20 | ✅ All Passing |
| Assignment 2 | 21 | ✅ All Passing |