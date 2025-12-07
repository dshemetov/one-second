# One Second (2025 Edition)

[Computers Are Fast](https://computers-are-fast.github.io) is a classic little
intuition builder for computer performance. This repo makes that code easily
reproducible and updates the Python to 2025 syntax.

## Usage

Depends on hyperfine (for benchmarking), a C compiler (gcc), and uv (for Python
management). The makefile runs all the scripts with a parameter that makes them
take about a second to run on my machine. I mostly saw ~2-4x speedups, but a few
cases had barely any speedups.

```sh
# Run all benchmarks and save results to results.txt
make all
```

References:

- https://computers-are-fast.github.io
- https://github.com/kamalmarhubi/one-second