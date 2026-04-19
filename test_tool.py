# test_tool.py
import pytest
from tool import amortize_loan

def test_happy_path():
    result = amortize_loan(10000, 5, 12)
    assert result["result"] > 800  # expected around 856
    assert result["unit"] == "USD/month"

def test_edge_case_zero_interest():
    result = amortize_loan(1200, 0, 12)
    assert result["result"] == 100.0  # exact division
    assert result["unit"] == "USD/month"

def test_invalid_input_raises():
    with pytest.raises(ValueError):
        amortize_loan(-5000, 5, 12)