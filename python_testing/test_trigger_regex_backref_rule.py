import re

# This pattern triggers the rule: back-reference to an optional group
pattern = re.compile(r'(a)?\1')  # \1 refers to group 1 which may not have matched

# Test matching
result = pattern.match('b')
print('Match:', result)
