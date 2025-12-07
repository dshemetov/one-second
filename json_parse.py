import json

with open("message.json") as f:
    message = f.read()


def f(NUMBER):
    for _ in range(NUMBER):
        json.loads(message)


import sys

f(int(sys.argv[1]))
