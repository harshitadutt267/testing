# Compliant test for bare raise statement inside except block

def test_bare_raise_compliant():
    try:
        risky_operation()
    except Exception:
        raise  # This is compliant and should NOT trigger the rule
