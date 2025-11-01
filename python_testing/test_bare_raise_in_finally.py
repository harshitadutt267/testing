# Test cases for bare raise statements in finally blocks
def test_bare_raise_in_finally_with_except():
    try:
        try:
            print("Doing something")
            raise ValueError("Original error")
        except ValueError as e:
            print("Handling ValueError")
            # The error is handled here, but will be re-raised by the finally block
        finally:
            # This should trigger the rule - bare raise in finally block
            raise
    except Exception as e:
        print(f"Outer catch: {e}")

def test_bare_raise_in_finally_without_except():
    try:
        try:
            print("Doing something else")
            # No exception raised here
        finally:
            # This should trigger the rule - bare raise without active exception
            raise
    except Exception as e:
        print(f"Outer catch: {e}")

# Additional test cases to ensure rule doesn't trigger on valid cases
def test_valid_explicit_raise_in_finally():
    try:
        print("Doing something")
    finally:
        # This should NOT trigger the rule - explicit exception
        raise RuntimeError("Explicit exception in finally")

def test_no_raise_in_finally():
    try:
        print("Doing something")
    finally:
        # This should NOT trigger the rule - no raise statement
        print("Cleanup without raise")

if __name__ == "__main__":
    # Run test cases that should trigger the rule
    print("Running test cases...")
    
    print("\nTest 1: Bare raise in finally with except block")
    try:
        test_bare_raise_in_finally_with_except()
    except Exception as e:
        print(f"Caught expected exception: {type(e).__name__}")

    print("\nTest 2: Bare raise in finally without except block")
    try:
        test_bare_raise_in_finally_without_except()
    except Exception as e:
        print(f"Caught expected exception: {type(e).__name__}")

    print("\nTest 3: Valid explicit raise in finally (should not trigger rule)")
    try:
        test_valid_explicit_raise_in_finally()
    except RuntimeError as e:
        print(f"Caught expected RuntimeError: {e}")

    print("\nTest 4: No raise in finally (should not trigger rule)")
    test_no_raise_in_finally()