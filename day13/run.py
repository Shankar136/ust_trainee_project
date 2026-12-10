"""Demonstrate the gradebook package and import forms."""

import gradebook.grading
from gradebook import parse_line, grade, passing
from gradebook.grading import grade as get_grade

# Import module: useful when accessing multiple module members.
# From import: useful for directly accessing specific functions.
# Alias import: useful for shorter names or avoiding conflicts.

records = [parse_line("alice:92"), parse_line("bob:55")]

for name, score in records:
    print(f"{name}: {score} ({grade(score)})")

print("Passing:", passing(records))

print("Module import:", gradebook.grading.grade(92))
print("Direct import:", grade(78))
print("Alias import:", get_grade(55))

# Main guard:
# python -m gradebook.parsing displays ('Demo', 75).
# import gradebook.parsing produces no output.

# Module shadowing:
# A local json.py can shadow the standard library json module
# because the script directory appears early in sys.path.

# Reflection:
# __init__.py should remain lightweight because it executes
# when the package is first imported.
# Heavy operations can slow imports and cause unwanted side effects.