# tool.py
# -------------------------------------------------------
# Tool Name  : amortize_loan
# Domain     : Financial / Insurance
# Author     : Your Name
# Description: Computes monthly loan payment and total repayment
#              based on principal, interest rate, and duration.
# Usage      : See README.md for a sample call.
# -------------------------------------------------------

from typing import Dict

def amortize_loan(principal: float, annual_rate: float, months: int) -> Dict:
    """
    Calculates monthly payment and total repayment for a loan.

    Args:
        principal (float): Total loan amount (must be > 0).
        annual_rate (float): Annual interest rate as percentage (>= 0).
        months (int): Loan duration in months (must be > 0).

    Returns:
        dict: {
            "result": monthly payment,
            "unit": "USD/month",
            "detail": summary of total payment and interest
        }

    Raises:
        ValueError: if inputs are invalid.
    """

    # --- Input Validation ---
    if principal <= 0:
        raise ValueError("Principal must be greater than 0.")
    if annual_rate < 0:
        raise ValueError("Interest rate cannot be negative.")
    if months <= 0:
        raise ValueError("Months must be greater than 0.")

    # --- Core Logic ---
    monthly_rate = annual_rate / 100 / 12

    # Handle zero interest case
    if monthly_rate == 0:
        monthly_payment = principal / months
    else:
        monthly_payment = principal * (
            monthly_rate * (1 + monthly_rate) ** months
        ) / ((1 + monthly_rate) ** months - 1)

    total_payment = monthly_payment * months
    total_interest = total_payment - principal

    return {
        "result": round(monthly_payment, 2),
        "unit": "USD/month",
        "detail": f"Total paid: {round(total_payment, 2)} USD, Interest: {round(total_interest, 2)} USD"
    }