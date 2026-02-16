"""
Employee module containing the Employee class and EmployeeType enum.
"""
from enum import Enum
from dataclasses import dataclass


class EmployeeType(Enum):
    """Enum representing the different types of employees."""
    FULL_TIME = "FULL_TIME"      # Fixed monthly salary
    PART_TIME = "PART_TIME"      # Hourly rate × hours worked (max 120 hours/month)
    CONTRACTOR = "CONTRACTOR"    # Daily rate × days worked


@dataclass
class Employee:
    """
    Represents an employee with payroll-related attributes.
    
    Attributes:
        id: Unique identifier for the employee
        name: Full name of the employee
        employee_type: Type of employment (FULL_TIME, PART_TIME, or CONTRACTOR)
        pay_rate: Payment rate (monthly salary, hourly rate, or daily rate)
        is_union_member: Whether the employee is a union member ($50 dues apply)
        has_retirement: Whether the employee has opted for retirement contribution (5% of gross)
    """
    id: str
    name: str
    employee_type: EmployeeType
    pay_rate: float
    is_union_member: bool = False
    has_retirement: bool = False
