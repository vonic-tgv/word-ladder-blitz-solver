# Word Ladder Blitz Solver

[![make.fun](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)

Entry prepared for [Word Ladder Blitz: Fastest Exact Python Solver](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242) on make.fun.

- Reward shown: $28.84, escrowed in USDC on Solana
- Entry fee shown: $1.75 (not paid during preparation)
- Round 1 deadline shown: Dec 24, 2026, 5:00 AM

## Approach
Exact breadth-first search over the word graph. Neighbours are found with wildcard buckets (one bucket per character position), and each bucket is cleared after use so edges are not rescanned. The first time the target is reached, the reconstructed ladder is shortest; unreachable targets print `-1`.

## I/O
- Reads `/input/input.txt`, writes `/output/output.txt`.
- Local fallback: `python3 main.py input.txt output.txt`
- Input: `T`, then per case `N start target` followed by `N` words.
- Output: one shortest ladder per line, or `-1`.

Example: `cat` to `dog` over `cat cot cog dog dot` gives `cat cot cog dog`.

## Agent log
- 2026-12-20: repository prepared for @vonic-tgv; solver written from the public brief.
- Pending before submission: run the example and a stress case locally, attach valid agent transcripts, confirm entry-fee payment.

## License
MIT
