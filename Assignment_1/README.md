# Assignment 1 — Employee Payroll Calculator (Object-Oriented Design)

## Objective

Implement an employee payroll calculator system using:

- Object-oriented design principles
- Arithmetic calculations with precision
- Conditional business logic
- Enum/Constant usage
- Dataclasses for data modeling
- Progressive tax bracket calculation
- Multiple deduction types

## Key Components

| Class | Responsibility |
|-------|---------------|
| `EmployeeType` | Enum defining FULL_TIME, PART_TIME, CONTRACTOR types |
| `Employee` | Immutable employee record with payroll attributes |
| `PaySlip` | Pay statement with gross, tax, deductions, and net pay |
| `PayrollProcessor` | Core calculation engine for payroll processing |

## Functions Implemented

### PayrollProcessor Methods

| Method | Description |
|--------|-------------|
| `calculate_gross_pay(employee, hours_or_days)` | Calculates gross pay based on employee type |
| `calculate_tax(gross_pay)` | Applies progressive tax brackets |
| `calculate_deductions(employee, gross_pay)` | Calculates all applicable deductions |
| `generate_pay_slip(employee, hours_or_days)` | Generates complete pay statement |
| `process_monthly_payroll(employee_list)` | Batch processes multiple employees |

## Business Rules Implemented

### Tax Brackets

| Income Range | Rate |
|-------------|------|
| $0 - $1,000 | 0% |
| $1,001 - $3,000 | 10% |
| $3,001 - $5,000 | 20% |
| > $5,000 | 30% |

### Deductions

| Deduction Type | Amount | Condition |
|---------------|--------|-----------|
| Health Insurance | $150 flat | FULL_TIME only |
| Retirement Contribution | 5% of gross | If `has_retirement = True` |
| Union Dues | $50 flat | If `is_union_member = True` |

### Employee Type Calculations

| Type | Calculation |
|------|-------------|
| FULL_TIME | Fixed monthly salary |
| PART_TIME | Hourly rate × hours worked (max 120 hrs/month) |
| CONTRACTOR | Daily rate × days worked |

## OOP Constructs Used

- `@dataclass` for immutable data structures
- `Enum` for employee type constants
- Type hints for method signatures
- Encapsulation of business logic
- Dictionary for flexible deduction tracking

## Project Structure

```
Assignment_1/
├── src/                     # Source code package
│   ├── __init__.py          # Package initialization
│   ├── employee.py          # Employee class and EmployeeType enum
│   ├── payslip.py           # PaySlip dataclass
│   └── payroll_processor.py # PayrollProcessor with calculation methods
├── main.py                  # Demo with 6 employees
├── test_payroll.py          # Unit tests (20 tests)
├── requirements.txt         # Dependencies
└── README.md                # This file
```

## Requirements

- Python 3.9+
- No external dependencies (uses standard library only)

## How to Run

```bash
cd Assignment_1

# Run the demo
python3 main.py

# Run tests
python3 -m unittest test_payroll -v
```

## Sample Output

```
+================================================+
|                    PAY SLIP                    |
+================================================+
| Employee ID                              FT001 |
| Employee Name                    Alice Johnson |
| Employee Type                        FULL_TIME |
+------------------------------------------------+
| Gross Pay                            $6,000.00 |
| Tax Amount                             $900.00 |
+------------------------------------------------+
| DEDUCTIONS                                     |
|   Health Insurance                     $150.00 |
|   Retirement Contribution              $300.00 |
|   Union Dues                            $50.00 |
+------------------------------------------------+
| Total Deductions                       $500.00 |
+================================================+
| NET PAY                              $4,600.00 |
+================================================+

======================================================================
PAYROLL SUMMARY
======================================================================
Total Employees Processed: 6
Total Gross Pay:           $33,300.00
Total Tax Collected:       $4,810.00
Total Deductions:          $1,300.00
Total Net Pay:             $27,190.00
```

## Test Coverage

- Gross pay calculation for all employee types
- Part-time hours cap at 120/month
- Progressive tax bracket calculation
- Health insurance for full-time only
- Retirement 5% contribution
- Union dues deduction
- Complete pay slip generation
- Batch payroll processing
