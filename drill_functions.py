"""
Module 2 — Drill 2: Pipeline Basics

Write the two functions below from memory.
Remove the TODO: comments and pass statements as you implement each function.
Do not change the function signatures.
"""


# drill_functions.py
import pandas as pd

def clean_column(series):
    """Fill NaN values with the series median. Returns the cleaned Series."""
    median_value = series.median()        # Step 1: calculate median
    cleaned_series = series.fillna(median_value)  # Step 2: fill NaNs
    return cleaned_series                 # Step 3: return result

def compute_revenue(quantity, price):
    """Multiply quantity and price element-wise. Returns a revenue Series."""
    revenue = quantity * price
    return revenue 