# -*- coding: utf-8 -*-

"""
HomeWork Task 1
"""

import random

from .bst import BinarySearchTree


def test_bst_min_max_values() -> None:
    numbers: list[int] = [random.randint(1, 100) for _ in range(10)]
    print("Numbers:", numbers)

    bst = BinarySearchTree(values=numbers)
    print("Binary Search Tree:")
    print(bst)

    print("Minimal value:", bst.min())
    print("Maximal value:", bst.max())
