"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    series = pd.Series([10, 20, np.nan, 40, 50])
    result = clean_column(series)
    
    # No NaNs should remain
    assert result.isna().sum() == 0, "NaN values were not filled"

    # Check that NaN was filled with the median
    expected_median = series.median()
    # The original NaN was at index 2
    assert result[2] == expected_median, f"Expected median {expected_median}, got {result[2]}"

def test_compute_revenue():
    quantity = pd.Series([2, 5, 3])
    price = pd.Series([10, 4, 7])
    result = compute_revenue(quantity, price)
    
    expected = pd.Series([20, 20, 21])
    pd.testing.assert_series_equal(result, expected) 
    