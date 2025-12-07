# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "msgpack>=1.1.2",
# ]
# ///

# Number to guess: How many times can we parse
# 46K of msgpack data in a second?

import msgpack

with open("message.msgpack", "rb") as f:
    message = f.read()


def f(NUMBER):
    for _ in range(NUMBER):
        msgpack.unpackb(message)


import sys

f(int(sys.argv[1]))
