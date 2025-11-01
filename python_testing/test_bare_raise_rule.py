import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from python_scanner_fixed import scan_file_with_rule

RULE_ID = "bare_raise_statements_should_only_be_used_in_except_blocks"

TEST_CODE_COMPLIANT = '''
try:
    risky_operation()
except ValueError as e:
    raise
'''

TEST_CODE_NONCOMPLIANT = '''
def process_data():
    if error_condition:
        raise
'''

def run_test():
    print(f"Testing rule: {RULE_ID}")
    compliant_result = scan_file_with_rule(TEST_CODE_COMPLIANT, RULE_ID)
    noncompliant_result = scan_file_with_rule(TEST_CODE_NONCOMPLIANT, RULE_ID)
    print("Compliant test result:", compliant_result)
    print("Noncompliant test result:", noncompliant_result)

if __name__ == "__main__":
    run_test()
