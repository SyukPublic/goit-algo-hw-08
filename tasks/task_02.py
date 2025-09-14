# -*- coding: utf-8 -*-

"""
HomeWork Task 2
"""

import random

from .bst import BinarySearchTree


def test_bst_total() -> None:
    numbers: list[int] = [random.randint(1, 100) for _ in range(20)]
    print("Numbers:", numbers)

    bst = BinarySearchTree(values=numbers)
    print("Binary Search Tree:")
    print(bst)

    print("Inorder traversal:", bst.inorder())
    print("BST total value (sum of the values of all nodes):", bst.total())
