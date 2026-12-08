
''' Fibonacci testing suite
Chris Coggins
Dec 7 2026
Test_Fibonacci_series_iterable.py

this file contains all the Pytest testing functions to implement Test Driven Design
'''
from Fibonacci_iterable import Fibonacci
import pytest

def test_valid_numeric_passed():
    with pytest.raises(TypeError):
        Fibonacci('10')