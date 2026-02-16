"""
PaySlip module representing an employee's pay statement.
"""
from dataclasses import dataclass, field
from typing import Dict
from .employee import Employee


@dataclass
class PaySlip:
    """
    Represents a pay slip for an employee.
    
    Attributes:
        employee: The employee this pay slip belongs to
        gross_pay: Total earnings before deductions
        tax_amount: Total tax calculated based on tax brackets
        deductions: Dictionary mapping deduction type to amount
        net_pay: Final amount after all deductions (gross - tax - deductions)
    """
    employee: Employee
    gross_pay: float
    tax_amount: float
    deductions: Dict[str, float] = field(default_factory=dict)
    net_pay: float = 0.0
    
    def __str__(self) -> str:
        """Generate a formatted tabular representation of the pay slip."""
        width = 50
        
        lines = [
            "+" + "=" * (width - 2) + "+",
            "|" + "PAY SLIP".center(width - 2) + "|",
            "+" + "=" * (width - 2) + "+",
            self._format_row("Employee ID", self.employee.id, width),
            self._format_row("Employee Name", self.employee.name, width),
            self._format_row("Employee Type", self.employee.employee_type.value, width),
            "+" + "-" * (width - 2) + "+",
            self._format_row("Gross Pay", f"${self.gross_pay:,.2f}", width),
            self._format_row("Tax Amount", f"${self.tax_amount:,.2f}", width),
        ]
        
        if self.deductions:
            lines.append("+" + "-" * (width - 2) + "+")
            lines.append("|" + " DEDUCTIONS".ljust(width - 2) + "|")
            for deduction_type, amount in self.deductions.items():
                lines.append(self._format_row(f"  {deduction_type}", f"${amount:,.2f}", width))
            lines.append("+" + "-" * (width - 2) + "+")
            lines.append(self._format_row("Total Deductions", f"${sum(self.deductions.values()):,.2f}", width))
        
        lines.extend([
            "+" + "=" * (width - 2) + "+",
            self._format_row("NET PAY", f"${self.net_pay:,.2f}", width),
            "+" + "=" * (width - 2) + "+",
        ])
        
        return "\n".join(lines)
    
    def _format_row(self, label: str, value: str, width: int) -> str:
        """Format a single row with label and value."""
        inner_width = width - 4  # Account for "| " and " |"
        value_width = 15
        label_width = inner_width - value_width
        return f"| {label:<{label_width}}{value:>{value_width}} |"
