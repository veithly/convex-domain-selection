"""Greatest convex sequences with finite allowed values per position."""

from collections import deque
from collections.abc import Iterable


def greatest_convex(domains: Iterable[Iterable[int]], *,
                    strict: bool = True) -> tuple[int, ...] | None:
    """Select the coordinatewise greatest convex sequence, or return None.

    Convex means 2*x[i] <= x[i-1]+x[i+1] at all interior positions;
    strict=True uses <. Endpoints have no separate constraints.
    """
    if type(strict) is not bool:
        raise TypeError("strict must be a bool")
    allowed = []
    for domain in domains:
        values = set()
        for x in domain:
            if type(x) is not int:
                raise TypeError("domain values must be integers")
            values.add(x)
        allowed.append(sorted(values))
    if any(not d for d in allowed):
        return None
    n = len(allowed)
    at = [len(v)-1 for v in allowed]
    current = [v[-1] for v in allowed]
    queue = deque(range(1,n-1))
    pending = bytearray(n)
    for i in queue:
        pending[i] = 1
    while queue:
        i = queue.popleft()
        pending[i] = 0
        bound = (current[i-1] + current[i+1] - int(strict))//2
        if current[i] <= bound:
            continue
        j = at[i]
        options = allowed[i]
        while j >= 0 and options[j] > bound:
            j -= 1
        if j < 0:
            return None
        at[i] = j
        current[i] = options[j]
        for neighbor in (i-1,i+1):
            if 0 < neighbor < n-1 and not pending[neighbor]:
                pending[neighbor] = 1
                queue.append(neighbor)
    return tuple(current)
