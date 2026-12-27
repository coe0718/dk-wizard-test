"""Small helpers for lists of numbers."""


def mean(values):
    """The average of ``values``. Raises ``ValueError`` when there are none."""
    values = list(values)
    if not values:
        raise ValueError("mean of no values")
    return sum(values) / len(values)


def chunks(values, size):
    """``values`` in lists of ``size``; the last one may be shorter."""
    if size < 1:
        raise ValueError("size must be at least 1")
    values = list(values)
    return [values[start:start + size] for start in range(0, len(values), size)]


def spread(values):
    """The largest of ``values`` minus the smallest. Raises ``ValueError`` when there are none."""
    values = list(values)
    if not values:
        raise ValueError("spread of no values")
    return max(values) - min(values)
