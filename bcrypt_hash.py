# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "bcrypt",
# ]
# ///

# Number to guess: How many passwords
# can we bcrypt in a second?

import bcrypt

password = b"a" * 50


def f(NUMBER):
    for _ in range(NUMBER):
        bcrypt.hashpw(password, bcrypt.gensalt())


import sys

f(int(sys.argv[1]))
