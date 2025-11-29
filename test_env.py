import sys

def in_virtualenv():
    return sys.prefix != sys.base_prefix

if in_virtualenv():
    print("You are inside a virtual environment.")
else:
    print("You are not inside a virtual environment.")