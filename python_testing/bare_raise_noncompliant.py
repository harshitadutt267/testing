# Noncompliant test for bare raise statement outside except block

def test_bare_raise():
    if True:
        raise  # This should trigger the rule
