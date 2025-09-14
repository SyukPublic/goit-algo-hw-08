# -*- coding: utf-8 -*-

"""
HomeWork Task 3
"""

from __future__ import annotations

import heapq
import random
from typing import Iterable


def min_join_cost(lengths: Iterable[int | float]) -> tuple[float, list[tuple[float, float, float]]]:
    """
    Compute the minimum total cost and the order of connections for the cables.
    Uses a min-heap (heapq): at each step, take the two shortest cables, connect them (cost = sum of their lengths),
    and push the result back into the heap.

    :param lengths: Cable lengths (non-negative numbers) (Iterable of Integers or Float, mandatory):
    :return:
        total_cost: Minimum total cost (Float)
        merges: The sequence of connections as (a, b, cost = a + b) in the actual order (List of Tuple)
    """
    heap: list[float] = []
    for x in lengths:
        if x < 0:
            raise ValueError("The lengths must be non-negative")
        heap.append(float(x))
    heap_length = len(heap)
    if heap_length <= 1:
        return 0.0, []

    heapq.heapify(heap)

    total_cost = 0.0
    merges: list[tuple[float, float, float]] = []

    while len(heap) > 1:
        cable_1_length = heapq.heappop(heap)
        cable_2_length = heapq.heappop(heap)
        cost = cable_1_length + cable_2_length
        total_cost += cost
        merges.append((cable_1_length, cable_2_length, cost))
        heapq.heappush(heap, cost)

    return total_cost, merges


def test_min_join_cost() -> None:
    cables: list[int] = [random.randint(1, 20) for _ in range(10)]
    print(f"Cable lengths: {cables}")

    cost, steps = min_join_cost(cables)
    print(f"Minimum costs: {cost}")
    print("Order of connections:")
    for i, (a, b, c) in enumerate(steps, 1):
        print(f"{i:>2}: {a} + {b} -> {c}")
