# Convex domain selection

Choose one integer at each position from its finite set of allowed
values. Find the **coordinatewise greatest** sequence whose successive
differences strictly increase, or discover that no such sequence
exists. Set `strict=False` to allow equal successive differences.

```python
>>> from convex_selection import greatest_convex
>>> domains = [[0], [1, 2, 4], [4, 10], [7]]
>>> greatest_convex(domains) is None
True
>>> greatest_convex(domains, strict=False)
(0, 2, 4, 7)

```

Start with the largest value at each position. If an interior value
violates convexity, no feasible sequence can use that value: its
neighbors can only be smaller than the current neighbors. Lower this
value to the greatest still-possible candidate and recheck just the
affected neighbors. Every feasible sequence stays below the current
one throughout. The algorithm returns the greatest feasible sequence,
or `None` if a domain is exhausted.

Sorting and deduplicating the domains takes at most `O(K log K)`
time, where `K` is the input size. After sorting, the propagation
visits only a linear number of queued positions and discarded
values, using `O(K)` storage.

Python 3.10+, no third-party dependencies. Run
`python -m unittest -q` and `python -m doctest README.md`.
MIT license.
