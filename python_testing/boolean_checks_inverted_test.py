#!/usr/bin/env python3
"""
Test script for boolean_checks_should_not_be_inverted rule

This script contains various examples of inverted boolean checks that should trigger the rule.
"""

def test_inverted_equality_comparisons():
    """Test cases for not x == y patterns"""
    x = 5
    y = 10
    
    # VIOLATION: Should use x != y instead
    if not x == y:
        print("x is not equal to y")
    
    # VIOLATION: Should use x != y instead  
    if not (x == y):
        print("x is definitely not equal to y")
    
    # VIOLATION: Should use x < y instead
    if not x >= y:
        print("x is less than y")
    
    # VIOLATION: Should use x > y instead
    if not x <= y:
        print("x is greater than y")
    
    # VIOLATION: Should use x is not None instead
    if not x is None:
        print("x is not None")
    
    # VIOLATION: Should use x not in y instead
    items = [1, 2, 3]
    if not x in items:
        print("x is not in items")


def test_explicit_false_comparisons():
    """Test cases for x == False patterns"""
    flag = False
    is_valid = lambda: False
    
    # VIOLATION: Should use not flag instead
    if flag == False:
        print("Flag is false")
    
    # VIOLATION: Should use not is_valid() instead
    if is_valid() == False:
        print("Function returned false")
    
    # VIOLATION: Should use not condition instead
    condition = False
    if condition == False:
        print("Condition is false")


def test_complex_inverted_conditions():
    """Test cases for complex inverted conditions"""
    x = 5
    y = 10
    z = 15
    
    # VIOLATION: Complex inverted condition - should restructure
    if not (x > 0 and y < 20):
        print("Complex condition failed")
    
    # VIOLATION: Should use x not in allowed_values
    allowed_values = [1, 2, 3, 4]
    if not (x in allowed_values):
        print("x not in allowed values")
    
    # VIOLATION: Multiple comparisons that could be simplified
    if not (x == y and y == z):
        print("Values are not all equal")


def test_nested_inverted_conditions():
    """Test cases for nested inverted conditions"""
    data = {"status": "active", "count": 0}
    
    # VIOLATION: Should use data["count"] != 0
    if not data["count"] == 0:
        print("Count is not zero")
    
    # VIOLATION: Should use data["status"] != "inactive"
    if not data["status"] == "inactive":
        print("Status is not inactive")


def test_loop_conditions():
    """Test cases for inverted conditions in loops"""
    items = [1, 2, 3, 4, 5]
    
    # VIOLATION: Should use i != len(items)
    i = 0
    while not i == len(items):
        print(f"Processing item {i}")
        i += 1
    
    # VIOLATION: Should use len(items) > 0
    if not len(items) == 0:
        print("Items list is not empty")


def test_function_returns():
    """Test cases for inverted boolean returns"""
    def is_empty(data):
        # VIOLATION: Should use len(data) == 0
        return not len(data) != 0
    
    def is_not_valid(value):
        # VIOLATION: Should use value is None
        return not value is not None
    
    # Test the functions
    test_data = []
    result1 = is_empty(test_data)
    result2 = is_not_valid(None)


def test_class_methods():
    """Test cases for inverted conditions in class methods"""
    class DataProcessor:
        def __init__(self):
            self.enabled = False
            self.data = []
        
        def should_process(self):
            # VIOLATION: Should use self.enabled instead
            return not self.enabled == False
        
        def has_data(self):
            # VIOLATION: Should use len(self.data) > 0
            return not len(self.data) == 0
        
        def process(self):
            # VIOLATION: Should use self.enabled instead
            if not self.enabled == True:
                return
            
            # VIOLATION: Should use len(self.data) != 0
            if not len(self.data) == 0:
                print("Processing data...")


def main():
    """Main function to run all test cases"""
    print("Running boolean checks inverted test cases...")
    
    test_inverted_equality_comparisons()
    test_explicit_false_comparisons()
    test_complex_inverted_conditions()
    test_nested_inverted_conditions()
    test_loop_conditions()
    test_function_returns()
    
    processor = DataProcessor()
    processor.should_process()
    processor.has_data()
    processor.process()
    
    print("Test cases completed.")


if __name__ == "__main__":
    main()