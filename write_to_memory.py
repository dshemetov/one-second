import io

CHUNK_SIZE = 1000000
s = b"a" * CHUNK_SIZE


def f(NUMBER):
    output = io.BytesIO()
    bytes_written = 0
    while bytes_written < NUMBER:
        output.write(s)
        bytes_written += CHUNK_SIZE


import sys

f(int(sys.argv[1]))
