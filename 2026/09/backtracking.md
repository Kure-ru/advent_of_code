# --- Day 9: Peaceful Parlor ---

## Problem

- Grid of tiles: `#` (obstruction), `.` (damaged trace), `|` `-` `F` `7` `L` `J` (known traces)
- Every trace connects to exactly two neighbours
- Part 1: deduce the damaged traces that are forced, add up the print time
- Part 2: fill **every** `.` so all traces form **one single closed loop**

Brute force: try every shape for every dot (6 shapes each)

> 10 dots → 6¹⁰ = 60,466,176\
> 20 dots → 6²⁰ ≈ 3.66 × 10¹⁵

→ **WAY too slow**

## Observations

1. Most dots are decided by their neighbours alone
2. Each neighbour is one of three things:
   - **forced**: a trace that points at me
   - **forbidden**: edge, `#`, or a trace that doesn't point at me
   - **unknown**: another `.`
3. When nothing is forced anymore, a guess has to be made
4. A guess can be killed early: it closes a loop shorter than the total number of traces
5. Local rules are checked tile by tile: each trace has two connections and the neighbours agree.

→ This is a **constraint propagation + backtracking problem**

## How it works

### Candidates from neighbours

A tile fits a dot if it contains every forced side and none of the forbidden ones:

```python
[t for t, sides in TILES.items() if forced <= sides and not sides & forbidden]
```

- 0 candidates → contradiction
- 1 candidate → fill it
- 2+ → undecided

Repeat passes until a pass changes nothing.

> Stop on "no progress", **not** on "no dots left"\
> Stuck board = dots left but nothing changes = infinite loop

### `frozenset` (looking up a tile from a combination of directions)

- `TILES` maps a tile to its sides: `'F' → {'down', 'right'}`
- I wanted the reverse: sides → tile, order must not matter
- Dict keys must be hashable and a normal `set` isn't:

```python
{ {'down', 'right'}: 'F' }               # TypeError: unhashable type: 'set'
{ frozenset({'down', 'right'}): 'F' }    # ✅
```

- `frozenset` = immutable set, same operations (`in`, `==`, `<=`, `&`, `-`)

```python
CONNECTIONS = {frozenset(sides): tile for tile, sides in TILES.items()}
CONNECTIONS[frozenset({'right', 'down'})]   # 'F', order doesn't matter
```

> Build with a normal `set()`, freeze at the end\
> `frozenset('up')` → `{'u', 'p'}` (splits the string, wrap it: `frozenset({'up'})`)

Better than a tuple (needs sorting) or `'down+right'` (breaks as soon as the order changes).

### Backtracking

Propagation is stuck here:

```
   0 1 2 3 4 5
0  F - 7 # F 7
1  L . . . . .
2  F . . J F .
3  L . . 7 . .
4  F . . . . .
5  L - J # L J
```

`(1,1)`: left neighbour `L` points at it (forced left), the `-` above doesn't point down (forbidden up) → candidates `-` or `7`.

**Guess `-`:**

1. `(1,2)` is now forced left, and the `7` above points down → `J`
2. Top-left corner: `F - 7` over `L - J`
3. `F → - → 7 → J → - → L → F` is a closed loop of **6** tiles, the board needs **34**
4. Dead → undo everything the guess placed, try the next candidate

**Guess `7`:** `(2,1)` is forced up, the fills continue from there. This is the one the puzzle solution uses.

The shape:

1. Pick a dot
2. Place a candidate
3. Propagate what it forces
4. Dead end, or loop shorter than the total → undo, next candidate
5. Otherwise go to the next dot
6. All candidates failed → back up one level

> The early check is the whole point\
> Without it `-` above is only noticed at the end of the board

### Cost

**Copying vs undoing**

- Copying the grid per guess touches every cell, a guess changes maybe a dozen
- Illustrative, not measured: 1,000 × 1,000 board → 1,000,000 cells per copy, 10,000 guesses → 10 billion
- Instead: write in place, keep a **trail** of the cells filled, undo resets only those

```python
trail = []
place(grid, r, c, tile, trail)   # also appends (r, c)
...
undo(grid, trail)
```

**Walking a path to check a loop**

- Follow the pipe from the guessed cell until it returns to the start or hits a `.`
- Costs time proportional to the **length of the path**
- Long segments → every check walks thousands of tiles
- Fix: store the two ends of each open segment, "same segment?" then costs the same whatever the length
- More bookkeeping, only worth it if the timing says so

> Measure first\
> Print the time and the number of dots left after each stage

### How to shortcut

For a dot with at least one connected neighbour:

1. Try each candidate for real and let the forced fills cascade
2. Dead end, or loop shorter than the total? → drop the candidate
3. Undo everything
4. Exactly one candidate left → commit it
5. Repeat over the board until a round commits nothing

`(1,1)` above is exactly this: `-` closes 6 tiles and is dropped, `7` is the only survivor.

- Only one level deep, never combines two guesses
- If a board needs "this one **and** that one", it gets stuck → keep full backtracking as a fallback

## When to use backtracking?

### ✅ Pros

- Finds a solution (or all of them) when nothing simpler works
- A good cutoff throws away whole branches at once
- Little memory: just the current partial solution and the undo trail

### ❌ Cons

- Worst case is exponential
- Only as good as its cutoffs
- Per-node cost matters, a slow check multiplies by the number of nodes

> Knuth, 8 queens: 2,057 nodes instead of 8⁸ = 16,777,216 sequences\
> Extra cutoffs can cost more per node and still win by shrinking the tree

## Recap

- Backtracking = try, check, undo
- Undo should cost what the guess changed, not the size of the board
- Check before guessing: propagate what's forced, then guess
- Satisfying every local rule doesn't mean the global one holds (one loop)
- Fix the slow part after measuring it

#### Sources:

- Knuth, D. E. _The Art of Computer Programming, Volume 4, Fascicle 5: Mathematical Preliminaries Redux; Introduction to Backtracking; Dancing Links_, section 7.2.2 (Backtrack programming)
- [Python docs: `frozenset`](https://docs.python.org/3/library/stdtypes.html#frozenset)
