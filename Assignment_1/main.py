"""
Main demonstration script for the Employee Payroll Calculator.
Demonstrates all employee types and deduction combinations.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.employee import Employee, EmployeeType
from src.payroll_processor import PayrollProcessor


def main():
    """Run the payroll demonstration with various employee types and configurations."""
    processor = PayrollProcessor()
    
    # Create 6 employees covering all types and deduction combinations
    employees_with_hours = [
        # 1. Full-time employee with all deductions
        (Employee(
            id="FT001",
            name="Alice Johnson",
            employee_type=EmployeeType.FULL_TIME,
            pay_rate=6000.00,  # Monthly salary
            is_union_member=True,
            has_retirement=True
        ), 0),  # hours_or_days not used for full-time
        
        # 2. Full-time employee without optional deductions
        (Employee(
            id="FT002",
            name="Bob Smith",
            employee_type=EmployeeType.FULL_TIME,
            pay_rate=4500.00,  # Monthly salary
            is_union_member=False,
            has_retirement=False
        ), 0),
        
        # 3. Part-time employee with retirement
        (Employee(
            id="PT001",
            name="Carol Williams",
            employee_type=EmployeeType.PART_TIME,
            pay_rate=35.00,  # Hourly rate
            is_union_member=False,
            has_retirement=True
        ), 100),  # 100 hours worked
        
        # 4. Part-time employee with union membership (max hours)
        (Employee(
            id="PT002",
            name="David Brown",
            employee_type=EmployeeType.PART_TIME,
            pay_rate=40.00,  # Hourly rate
            is_union_member=True,
            has_retirement=False
        ), 130),  # 130 hours (will be capped at 120)
        
        # 5. Contractor without any deductions
        (Employee(
            id="CT001",
            name="Eve Davis",
            employee_type=EmployeeType.CONTRACTOR,
            pay_rate=350.00,  # Daily rate
            is_union_member=False,
            has_retirement=False
        ), 20),  # 20 days worked
        
        # 6. Contractor with all applicable deductions
        (Employee(
            id="CT002",
            name="Frank Miller",
            employee_type=EmployeeType.CONTRACTOR,
            pay_rate=500.00,  # Daily rate
            is_union_member=True,
            has_retirement=True
        ), 15),  # 15 days worked
    ]
    
    print("=" * 70)
    print("MONTHLY PAYROLL PROCESSING")
    print("=" * 70)
    print()
    
    # Process monthly payroll
    pay_slips = processor.process_monthly_payroll(employees_with_hours)
    
    # Display all pay slips
    for pay_slip in pay_slips:
        print(pay_slip)
        print()
    
    # Summary statistics
    print("=" * 70)
    print("PAYROLL SUMMARY")
    print("=" * 70)
    total_gross = sum(ps.gross_pay for ps in pay_slips)
    total_tax = sum(ps.tax_amount for ps in pay_slips)
    total_deductions = sum(sum(ps.deductions.values()) for ps in pay_slips)
    total_net = sum(ps.net_pay for ps in pay_slips)
    
    print(f"Total Employees Processed: {len(pay_slips)}")
    print(f"Total Gross Pay:           ${total_gross:,.2f}")
    print(f"Total Tax Collected:       ${total_tax:,.2f}")
    print(f"Total Deductions:          ${total_deductions:,.2f}")
    print(f"Total Net Pay:             ${total_net:,.2f}")
    print("=" * 70)


if __name__ == "__main__":
    main()
