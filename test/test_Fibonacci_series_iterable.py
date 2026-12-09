
''' Fibonacci testing suite
Chris Coggins
Dec 7 2026
Test_Fibonacci_series_iterable.py

this file contains all the Pytest testing functions to implement Test Driven Design
'''
from Fibonacci_iterable import Fibonacci
import pytest

def test_valid_numeric_passed():            #test for type error
    with pytest.raises(TypeError):
        Fibonacci('10')                     # pass in a string

def test_0_passed():                     # test for pass in '0'
    assert list(Fibonacci(0)) == [0]        # assert returned list is [0]

def test_1_passed():                     # test for pass in '1'
    assert list(Fibonacci(1)) == [0,1]        # assert returned list is [0,1]

def test_2_passed():                     # test for pass in '2'
    assert list(Fibonacci(2)) == [0,1,1]        # assert returned list is [0,1,1]

def test_4_passed():                     # test for pass in '4'
    assert list(Fibonacci(4)) == [0,1,1,2,3]        # assert returned list is [0,1,1,2,3]

def test_10_passed():                   # test for pass in '10'
    assert list(Fibonacci(10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]  # assert returned list is [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]

def test_neg_passed():                     # test for pass in 'negative'
    assert list(Fibonacci(-2)) == []        # assert returned list is empty[]