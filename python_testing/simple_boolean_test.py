#!/usr/bin/env python3
"""
Simple test for boolean_checks_should_not_be_inverted rule
"""

def test_simple_inversion():
    x = 5
    y = 10
    
    # This should trigger the rule: not x == y
    if not x == y:
        print("x is not equal to y")

if __name__ == "__main__":
    test_simple_inversion()

