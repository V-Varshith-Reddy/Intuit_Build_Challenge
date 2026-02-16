"""
PayrollProcessor module for calculating payroll, taxes, and deductions.
"""
from typing import Dict, List, Optional
from .employee import Employee, EmployeeType
from .payslip import PaySlip


class PayrollProcessor:
    """
    Processes payroll calculations including gross pay, taxes, and deductions.
    
    Tax Brackets:
        - 0% for first $1000
        - 10% for $1001-$3000
        - 20% for $3001-$5000
        - 30% above $5000
    
    Deductions:
        - Health Insurance: $150 flat (FULL_TIME only)
        - Retirement: 5% of gross (if employee has_retirement flag is True)
        - Union Dues: $50 flat (if employee is_union_member flag is True)
    """
    
    # Constants for deductions
    HEALTH_INSURANCE_AMOUNT = 150.00
    RETIREMENT_PERCENTAGE = 0.05
    UNION_DUES_AMOUNT = 50.00
    
    # Maximum hours for part-time employees per month
    MAX_PART_TIME_HOURS = 120
    
    # Tax brackets: (upper_limit, rate)
    TAX_BRACKETS = [
        (1000, 0.00),   # 0% for first $1000
        (3000, 0.10),   # 10% for $1001-$3000
        (5000, 0.20),   # 20% for $3001-$5000
        (float('inf'), 0.30),  # 30% above $5000
    ]
    
    def calculate_gross_pay(self, employee: Employee, hours_or_days: float) -> float:
        """
        Calculate gross pay based on employee type and hours/days worked.
        
        Args:
            employee: The employee to calculate pay for
            hours_or_days: Hours worked (PART_TIME), days worked (CONTRACTOR), 
                          or ignored (FULL_TIME uses monthly salary)
        
        Returns:
            Gross pay rounded to 2 decimal places
        """
        if employee.employee_type == EmployeeType.FULL_TIME:
            # Fixed monthly salary
            gross = employee.pay_rate
        elif employee.employee_type == EmployeeType.PART_TIME:
            # Hourly rate × hours worked (max 120 hours/month)
            hours = min(hours_or_days, self.MAX_PART_TIME_HOURS)
            gross = employee.pay_rate * hours
        elif employee.employee_type == EmployeeType.CONTRACTOR:
            # Daily rate × days worked
            gross = employee.pay_rate * hours_or_days
        else:
            raise ValueError(f"Unknown employee type: {employee.employee_type}")
        
        return round(gross, 2)
    
    def calculate_tax(self, gross_pay: float) -> float:
        """
        Calculate tax based on progressive tax brackets.
        
        Tax Brackets:
            - 0% for first $1000
            - 10% for $1001-$3000
            - 20% for $3001-$5000
            - 30% above $5000
        
        Args:
            gross_pay: The gross pay amount to calculate tax on
        
        Returns:
            Total tax amount rounded to 2 decimal places
        """
        if gross_pay <= 0:
            return 0.00
        
        total_tax = 0.00
        previous_limit = 0
        
        for upper_limit, rate in self.TAX_BRACKETS:
            if gross_pay <= previous_limit:
                break
            
            taxable_in_bracket = min(gross_pay, upper_limit) - previous_limit
            total_tax += taxable_in_bracket * rate
            previous_limit = upper_limit
        
        return round(total_tax, 2)
    
    def calculate_deductions(self, employee: Employee, gross_pay: float) -> Dict[str, float]:
        """
        Calculate all applicable deductions for an employee.
        
        Deductions:
            - Health Insurance: $150 flat (FULL_TIME only)
            - Retirement: 5% of gross (if has_retirement is True)
            - Union Dues: $50 flat (if is_union_member is True)
        
        Args:
            employee: The employee to calculate deductions for
            gross_pay: The gross pay amount
        
        Returns:
            Dictionary mapping deduction type to amount (rounded to 2 decimal places)
        """
        deductions = {}
        
        # Health insurance - only for full-time employees
        if employee.employee_type == EmployeeType.FULL_TIME:
            deductions["Health Insurance"] = self.HEALTH_INSURANCE_AMOUNT
        
        # Retirement contribution - 5% of gross if opted in
        if employee.has_retirement:
            deductions["Retirement Contribution"] = round(gross_pay * self.RETIREMENT_PERCENTAGE, 2)
        
        # Union dues - flat $50 if union member
        if employee.is_union_member:
            deductions["Union Dues"] = self.UNION_DUES_AMOUNT
        
        return deductions
    
    def generate_pay_slip(self, employee: Employee, hours_or_days: float) -> PaySlip:
        """
        Generate a complete pay slip for an employee.
        
        Args:
            employee: The employee to generate a pay slip for
            hours_or_days: Hours worked (PART_TIME), days worked (CONTRACTOR),
                          or ignored (FULL_TIME)
        
        Returns:
            A PaySlip object with all calculated values
        """
        # Calculate gross pay
        gross_pay = self.calculate_gross_pay(employee, hours_or_days)
        
        # Calculate tax
        tax_amount = self.calculate_tax(gross_pay)
        
        # Calculate deductions
        deductions = self.calculate_deductions(employee, gross_pay)
        
        # Calculate net pay
        total_deductions = sum(deductions.values())
        net_pay = round(gross_pay - tax_amount - total_deductions, 2)
        
        return PaySlip(
            employee=employee,
            gross_pay=gross_pay,
            tax_amount=tax_amount,
            deductions=deductions,
            net_pay=net_pay
        )
    
    def process_monthly_payroll(self, employee_list: List[tuple]) -> List[PaySlip]:
        """
        Process monthly payroll for a list of employees.
        
        Args:
            employee_list: List of tuples containing (Employee, hours_or_days)
        
        Returns:
            List of PaySlip objects for all employees
        """
        pay_slips = []
        for employee, hours_or_days in employee_list:
            pay_slip = self.generate_pay_slip(employee, hours_or_days)
            pay_slips.append(pay_slip)
        
        return pay_slips
