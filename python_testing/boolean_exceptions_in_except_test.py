#!/usr/bin/env python3
"""
Test script for boolean_expressions_of_exceptions_should_not_be_used_in_except_statements rule

This script contains various examples of boolean expressions used in except statements
that should trigger the rule.
"""

def test_boolean_and_in_except():
    """Test cases for boolean AND operations in except statements"""
    try:
        risky_operation()
    except ValueError and TypeError:  # VIOLATION: Boolean AND in except
        print("Caught boolean AND exception")
    
    try:
        file_operation()
    except (OSError and IOError):  # VIOLATION: Boolean AND in except tuple
        print("Caught file error with boolean AND")


def test_boolean_or_in_except():
    """Test cases for boolean OR operations in except statements"""
    try:
        network_call()
    except ConnectionError or TimeoutError:  # VIOLATION: Boolean OR in except
        print("Caught boolean OR exception")
    
    try:
        data_processing()
    except (ValueError or TypeError or KeyError):  # VIOLATION: Boolean OR in except tuple
        print("Caught data processing error with boolean OR")


def test_complex_boolean_expressions():
    """Test cases for complex boolean expressions in except statements"""
    try:
        complex_operation()
    except (ValueError and TypeError) or AttributeError:  # VIOLATION: Complex boolean expression
        print("Caught complex boolean exception")
    
    try:
        api_call()
    except (ConnectionError or TimeoutError) and (ValueError or TypeError):  # VIOLATION: Nested boolean expressions
        print("Caught nested boolean exception")


def test_boolean_with_conditions():
    """Test cases for boolean expressions with additional conditions"""
    some_condition = True
    
    try:
        conditional_operation()
    except ValueError and some_condition:  # VIOLATION: Boolean with variable condition
        print("Caught conditional boolean exception")
    
    try:
        another_operation()
    except (TypeError or AttributeError) and some_condition:  # VIOLATION: Boolean OR with condition
        print("Caught conditional OR exception")


def test_nested_try_except_boolean():
    """Test cases for nested try-except blocks with boolean expressions"""
    try:
        outer_operation()
        try:
            inner_operation()
        except ValueError and TypeError:  # VIOLATION: Boolean AND in nested except
            print("Inner boolean exception")
    except (OSError and IOError):  # VIOLATION: Boolean AND in outer except
        print("Outer boolean exception")


def test_boolean_in_function_except():
    """Test cases for boolean expressions in function-level exception handling"""
    def risky_function():
        try:
            return dangerous_operation()
        except ValueError or TypeError:  # VIOLATION: Boolean OR in function except
            return None
    
    def another_function():
        try:
            return another_operation()
        except (ConnectionError and TimeoutError):  # VIOLATION: Boolean AND in function except
            return "Error occurred"


def test_class_method_except_boolean():
    """Test cases for boolean expressions in class method exception handling"""
    class DataProcessor:
        def process_data(self):
            try:
                return self.validate_and_process()
            except ValueError and TypeError:  # VIOLATION: Boolean AND in class method except
                return None
        
        def handle_file(self):
            try:
                return self.read_file()
            except (OSError or IOError):  # VIOLATION: Boolean OR in class method except
                return "File error"
        
        def complex_operation(self):
            try:
                return self.perform_complex_task()
            except (ValueError or TypeError) and (AttributeError or KeyError):  # VIOLATION: Complex nested boolean
                return "Complex error"


def test_boolean_with_custom_exceptions():
    """Test cases for boolean expressions with custom exception classes"""
    class CustomError(Exception):
        pass
    
    class AnotherCustomError(Exception):
        pass
    
    try:
        custom_operation()
    except CustomError and AnotherCustomError:  # VIOLATION: Boolean AND with custom exceptions
        print("Caught custom boolean exception")
    
    try:
        another_custom_operation()
    except (CustomError or AnotherCustomError):  # VIOLATION: Boolean OR with custom exceptions
        print("Caught custom OR exception")


def test_boolean_with_builtin_exceptions():
    """Test cases for boolean expressions with built-in exception combinations"""
    try:
        math_operation()
    except (ZeroDivisionError and ValueError):  # VIOLATION: Boolean AND with built-in exceptions
        print("Caught math boolean exception")
    
    try:
        string_operation()
    except (AttributeError or TypeError or ValueError):  # VIOLATION: Boolean OR with multiple built-ins
        print("Caught string boolean exception")


def test_boolean_with_imported_exceptions():
    """Test cases for boolean expressions with imported exceptions"""
    import json
    import requests
    
    try:
        json_operation()
    except (json.JSONDecodeError and ValueError):  # VIOLATION: Boolean AND with imported exception
        print("Caught JSON boolean exception")
    
    try:
        requests_operation()
    except (requests.ConnectionError or requests.Timeout):  # VIOLATION: Boolean OR with imported exceptions
        print("Caught requests boolean exception")


def test_edge_cases():
    """Test edge cases for boolean expressions in except statements"""
    # Edge case: Boolean expression with parentheses
    try:
        edge_case_operation()
    except (ValueError and (TypeError or AttributeError)):  # VIOLATION: Nested parentheses with boolean
        print("Caught edge case boolean exception")
    
    # Edge case: Boolean with None check
    try:
        none_check_operation()
    except (ValueError or None):  # VIOLATION: Boolean OR with None
        print("Caught None boolean exception")


def main():
    """Main function to run all test cases"""
    print("Running boolean expressions in except statements test cases...")
    
    test_boolean_and_in_except()
    test_boolean_or_in_except()
    test_complex_boolean_expressions()
    test_boolean_with_conditions()
    test_nested_try_except_boolean()
    test_boolean_in_function_except()
    
    processor = DataProcessor()
    processor.process_data()
    processor.handle_file()
    processor.complex_operation()
    
    test_boolean_with_custom_exceptions()
    test_boolean_with_builtin_exceptions()
    test_boolean_with_imported_exceptions()
    test_edge_cases()
    
    print("Test cases completed.")


if __name__ == "__main__":
    main()


