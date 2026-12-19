# Lights Out Blitz: Fastest Minimum-Press Solver (v2)

[![make.fun · u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![rank](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Past-Tang/algo-lights-out-v2/rank.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Past-Tang/algo-lights-out-v2/reward.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)

Exact minimum-press Python 3.13 solver for [Lights Out Blitz: Fastest Minimum-Press Solver](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0) (`1 <= H, W <= 12`, `T <= 32`) on [make.fun](https://make.fun).

## Architecture

1. **Lazy SWAR Lane-Parallel GF(2) RREF Basis** — Eliminates bulky precomputed string tables from the AST by chasing all `W` top-row unit vectors in parallel across `(W + 1)`-bit guarded SWAR lanes on demand per distinct `(H, W)` dimension, skipping basis synthesis completely on all-dark boards.
2. **O(1) Split-Half Syndrome Lookup (`t_lo ^ t_hi`)** — Expands the `W <= 12` GF(2) RREF pivot vectors into two 6-bit (`<= 64`-entry) lookup tables so every board's particular press mask and solvability check execute in a single branchless `t_lo[cur & 63] ^ t_hi[cur >> 6]` XOR with zero per-bit elimination loops.
3. **Single-Call Binary Grid Decode & C-Level Nullspace Sweep** — Decodes all `H` rows into one `(H*W)`-bit integer in a single `int(..., 2)` call (short-circuiting all-dark boards immediately), chases bottom-to-top, and sweeps the `2^k` GF(2) nullspace coset (`k <= 8`) in C via `min(map(int.bit_count, map(p0.__xor__, nulls)))`, paired with `gc.disable()`, raw POSIX/NT descriptors, and `_exit(0)`.

## Usage

```bash
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3.13 -P -s main.py
```

## License

[MIT](LICENSE)
