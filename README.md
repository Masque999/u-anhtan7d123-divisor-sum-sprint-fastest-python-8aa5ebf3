# Divisor Sum Sprint

Fast Python 3.13 program that prints sigma(X), the sum of all positive
divisors of X, for up to 128 integers X below 2^62.

Method: strip small prime factors by trial division, decide primality
with a deterministic Miller-Rabin test for 64-bit integers (with smaller
base sets below their proven bounds), split composites with Pollard's
rho in Brent's form (batched gcd, retrying with the next polynomial
constant when a cycle closes without a factor), take perfect squares
through their integer square root, and combine prime powers with the
multiplicative sigma formula. Repeated inputs are answered from a cache.

The program reads the single `.in` file in `MAKEFUN_INPUT_DIR`
(default `/input`) and writes the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`), one answer per line.
