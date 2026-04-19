# Loan Amortization Tool

## Tool Name and Purpose
The amortize_loan tool calculates the monthly payment required to repay a loan based on the principal amount, annual interest rate, and loan duration in months. This is useful in financial planning, lending systems, and insurance applications where accurate and deterministic payment calculations are required.

## Installation
No special dependencies are required. Uses standard Python only.

## Usage Example
```python
from tool import amortize_loan

result = amortize_loan(10000, 5, 12)
print(result)