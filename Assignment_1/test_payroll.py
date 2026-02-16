"""
Unit tests for the Payroll Calculator system.
Tests gross pay calculation, tax calculation, deductions, and pay slip generation.
"""
import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.employee import Employee, EmployeeType
from src.payslip import PaySlip
from src.payroll_processor import PayrollProcessor


class TestGrossPay(unittest.TestCase):
    """Tests for gross pay calculation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PayrollProcessor()
    
    def test_full_time_gross_pay(self):
        """Full-time employees should receive their fixed monthly salary."""
        employee = Employee(
            id="FT001", name="Test", employee_type=EmployeeType.FULL_TIME,
            pay_rate=5000.00
        )
        gross = self.processor.calculate_gross_pay(employee, 0)
        self.assertEqual(gross, 5000.00)
    
    def test_part_time_gross_pay(self):
        """Part-time employees should receive hourly rate × hours worked."""
        employee = Employee(
            id="PT001", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=25.00
        )
        gross = self.processor.calculate_gross_pay(employee, 80)
        self.assertEqual(gross, 2000.00)
    
    def test_part_time_max_hours_cap(self):
        """Part-time hours should be capped at 120 per month."""
        employee = Employee(
            id="PT002", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=30.00
        )
        # 150 hours should be capped at 120
        gross = self.processor.calculate_gross_pay(employee, 150)
        self.assertEqual(gross, 3600.00)  # 30 × 120 = 3600
    
    def test_contractor_gross_pay(self):
        """Contractors should receive daily rate × days worked."""
        employee = Employee(
            id="CT001", name="Test", employee_type=EmployeeType.CONTRACTOR,
            pay_rate=400.00
        )
        gross = self.processor.calculate_gross_pay(employee, 22)
        self.assertEqual(gross, 8800.00)


class TestTaxCalculation(unittest.TestCase):
    """Tests for tax bracket calculation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PayrollProcessor()
    
    def test_zero_tax_bracket(self):
        """Income up to $1000 should have 0% tax."""
        tax = self.processor.calculate_tax(1000)
        self.assertEqual(tax, 0.00)
    
    def test_ten_percent_bracket(self):
        """Income $1001-$3000 should be taxed at 10%."""
        # $2000 gross: first $1000 at 0%, next $1000 at 10%
        tax = self.processor.calculate_tax(2000)
        self.assertEqual(tax, 100.00)
    
    def test_twenty_percent_bracket(self):
        """Income $3001-$5000 should be taxed at 20%."""
        # $4000 gross: $1000 at 0%, $2000 at 10%, $1000 at 20%
        tax = self.processor.calculate_tax(4000)
        self.assertEqual(tax, 400.00)  # 0 + 200 + 200 = 400
    
    def test_thirty_percent_bracket(self):
        """Income above $5000 should be taxed at 30%."""
        # $6000 gross: $1000 at 0%, $2000 at 10%, $2000 at 20%, $1000 at 30%
        tax = self.processor.calculate_tax(6000)
        self.assertEqual(tax, 900.00)  # 0 + 200 + 400 + 300 = 900
    
    def test_zero_income(self):
        """Zero income should result in zero tax."""
        tax = self.processor.calculate_tax(0)
        self.assertEqual(tax, 0.00)
    
    def test_high_income(self):
        """Test tax calculation for high income."""
        # $10000 gross: $1000 at 0%, $2000 at 10%, $2000 at 20%, $5000 at 30%
        tax = self.processor.calculate_tax(10000)
        self.assertEqual(tax, 2100.00)  # 0 + 200 + 400 + 1500 = 2100


class TestDeductions(unittest.TestCase):
    """Tests for deduction calculations."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PayrollProcessor()
    
    def test_full_time_health_insurance(self):
        """Full-time employees should have health insurance deduction."""
        employee = Employee(
            id="FT001", name="Test", employee_type=EmployeeType.FULL_TIME,
            pay_rate=5000.00
        )
        deductions = self.processor.calculate_deductions(employee, 5000)
        self.assertIn("Health Insurance", deductions)
        self.assertEqual(deductions["Health Insurance"], 150.00)
    
    def test_part_time_no_health_insurance(self):
        """Part-time employees should not have health insurance deduction."""
        employee = Employee(
            id="PT001", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=25.00
        )
        deductions = self.processor.calculate_deductions(employee, 2000)
        self.assertNotIn("Health Insurance", deductions)
    
    def test_contractor_no_health_insurance(self):
        """Contractors should not have health insurance deduction."""
        employee = Employee(
            id="CT001", name="Test", employee_type=EmployeeType.CONTRACTOR,
            pay_rate=400.00
        )
        deductions = self.processor.calculate_deductions(employee, 8000)
        self.assertNotIn("Health Insurance", deductions)
    
    def test_retirement_contribution(self):
        """Employees with retirement flag should have 5% contribution."""
        employee = Employee(
            id="PT001", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=25.00, has_retirement=True
        )
        deductions = self.processor.calculate_deductions(employee, 2000)
        self.assertIn("Retirement Contribution", deductions)
        self.assertEqual(deductions["Retirement Contribution"], 100.00)  # 5% of 2000
    
    def test_no_retirement_contribution(self):
        """Employees without retirement flag should have no retirement deduction."""
        employee = Employee(
            id="PT001", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=25.00, has_retirement=False
        )
        deductions = self.processor.calculate_deductions(employee, 2000)
        self.assertNotIn("Retirement Contribution", deductions)
    
    def test_union_dues(self):
        """Union members should have $50 union dues deduction."""
        employee = Employee(
            id="CT001", name="Test", employee_type=EmployeeType.CONTRACTOR,
            pay_rate=400.00, is_union_member=True
        )
        deductions = self.processor.calculate_deductions(employee, 8000)
        self.assertIn("Union Dues", deductions)
        self.assertEqual(deductions["Union Dues"], 50.00)
    
    def test_no_union_dues(self):
        """Non-union members should have no union dues deduction."""
        employee = Employee(
            id="CT001", name="Test", employee_type=EmployeeType.CONTRACTOR,
            pay_rate=400.00, is_union_member=False
        )
        deductions = self.processor.calculate_deductions(employee, 8000)
        self.assertNotIn("Union Dues", deductions)


class TestPaySlipGeneration(unittest.TestCase):
    """Tests for pay slip generation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PayrollProcessor()
    
    def test_full_time_payslip(self):
        """Test complete pay slip generation for full-time employee."""
        employee = Employee(
            id="FT001", name="Alice", employee_type=EmployeeType.FULL_TIME,
            pay_rate=6000.00, is_union_member=True, has_retirement=True
        )
        pay_slip = self.processor.generate_pay_slip(employee, 0)
        
        # Verify gross pay
        self.assertEqual(pay_slip.gross_pay, 6000.00)
        
        # Verify tax: 0 + 200 + 400 + 300 = 900
        self.assertEqual(pay_slip.tax_amount, 900.00)
        
        # Verify deductions
        self.assertEqual(pay_slip.deductions["Health Insurance"], 150.00)
        self.assertEqual(pay_slip.deductions["Retirement Contribution"], 300.00)
        self.assertEqual(pay_slip.deductions["Union Dues"], 50.00)
        
        # Verify net pay: 6000 - 900 - 150 - 300 - 50 = 4600
        self.assertEqual(pay_slip.net_pay, 4600.00)
    
    def test_payslip_rounding(self):
        """Test that all values are rounded to 2 decimal places."""
        employee = Employee(
            id="PT001", name="Test", employee_type=EmployeeType.PART_TIME,
            pay_rate=33.33, has_retirement=True
        )
        pay_slip = self.processor.generate_pay_slip(employee, 67)
        
        # All values should be rounded to 2 decimal places
        self.assertEqual(pay_slip.gross_pay, round(pay_slip.gross_pay, 2))
        self.assertEqual(pay_slip.tax_amount, round(pay_slip.tax_amount, 2))
        self.assertEqual(pay_slip.net_pay, round(pay_slip.net_pay, 2))


class TestMonthlyPayroll(unittest.TestCase):
    """Tests for batch payroll processing."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.processor = PayrollProcessor()
    
    def test_process_multiple_employees(self):
        """Test processing payroll for multiple employees."""
        employees = [
            (Employee(id="1", name="A", employee_type=EmployeeType.FULL_TIME, pay_rate=3000), 0),
            (Employee(id="2", name="B", employee_type=EmployeeType.PART_TIME, pay_rate=20), 100),
            (Employee(id="3", name="C", employee_type=EmployeeType.CONTRACTOR, pay_rate=200), 15),
        ]
        
        pay_slips = self.processor.process_monthly_payroll(employees)
        
        self.assertEqual(len(pay_slips), 3)
        self.assertEqual(pay_slips[0].gross_pay, 3000.00)
        self.assertEqual(pay_slips[1].gross_pay, 2000.00)
        self.assertEqual(pay_slips[2].gross_pay, 3000.00)


if __name__ == "__main__":
    unittest.main()
