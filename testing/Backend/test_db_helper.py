from Backend import db_helper
import pytest
import os
import sys
from datetime import date

def test_fetch_expenses_bydate_aug15():
    expenses = db_helper.fetch_expenses_bydate(["2024-08-15"])
    assert len(expenses) == 1
    assert expenses[0]["expense_date"] == date(2024,8,15)

def test_fetch_expenses_bydate_invalid_date():
    expenses = db_helper.fetch_expenses_bydate(["2024-08-02"])
    assert len(expenses) == 1
