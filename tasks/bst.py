# -*- coding: utf-8 -*-

"""
Binary Search Tree implementation
"""

from __future__ import annotations

import uuid
from typing import Optional, Generator


class Node:

    def __init__(self, value: int):
        self.left = None
        self.right = None
        self.value = value
        self.key = uuid.uuid4()

    def __str__(self, level: int = 0, prefix: str = "Root: ") -> str:
        ret = "\t" * level + prefix + str(self.value) + "\n"
        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")
        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")
        return ret

    def min_value_node(self) -> Node:
        node = self
        while node.left:
            node = node.left
        return node

    def max_value_node(self) -> Node:
        node = self
        while node.right:
            node = node.right
        return node

    @staticmethod
    def insert(node: Optional[Node], value: int) -> Node:
        if node is None:
            return Node(value)
        else:
            if value < node.value:
                node.left = Node.insert(node.left, value)
            else:
                node.right = Node.insert(node.right, value)
        return node

    @staticmethod
    def search(node: Optional[Node], value: int) -> Optional[Node]:
        if node is None or node.value == value:
            return node
        if value < node.value:
            return Node.search(node.left, value)
        return Node.search(node.right, value)

    @staticmethod
    def delete(node: Optional[Node], value: int) -> Optional[Node]:
        if node is None:
            return node
        if value < node.value:
            node.left = Node.delete(node.left, value)
        elif value > node.value:
            node.right = Node.delete(node.right, value)
        else:
            if node.left is None:
                descendant = node.right
                node = None
                return descendant
            elif node.right is None:
                descendant = node.left
                node = None
                return descendant
            successor = node.right.min_value_node()
            node.value = successor.value
            node.right = Node.delete(node.right, successor.value)
        return node

    @staticmethod
    def inorder(node: Optional[Node]) -> Generator[Node, None, None]:
        if node is not None:
            yield from Node.inorder(node.left)
            yield node
            yield from Node.inorder(node.right)


class BinarySearchTree:

    def __init__(self, values: Optional[list[int]]):
        self.root: Optional[Node] = None
        for node in (values or []):
            self.insert(node)

    def __str__(self) -> str:
        return str(self.root) if self.root is not None else '---'

    def insert(self, value: int) -> BinarySearchTree:
        """
        Value insertion in a BST
        """
        self.root = Node.insert(self.root, value)
        return self

    def delete(self, value: int) -> BinarySearchTree:
        """
        Deletes a node with the specified value
        """
        self.root = Node.delete(self.root, value)
        return self

    def search(self, value: int) -> Node:
        """
        Returns the node that matches the value, if the value is in the tree
        """
        return Node.search(self.root, value)

    def min(self) -> Optional[int]:
        """
        The smallest value in the tree
        """
        node = self.root.min_value_node()
        return node.value if node is not None else Node

    def max(self) -> Optional[int]:
        """
        The largest value in the tree
        """
        node = self.root.max_value_node()
        return node.value if node is not None else Node

    def inorder(self) -> list[int]:
        """
        Inorder traversal (sorted keys)
        """
        return [node.value for node in Node.inorder(self.root)]

    def total(self) -> Optional[int]:
        """
        The sum of the values of all nodes
        """
        nodes = self.inorder()
        return sum(nodes) if nodes else None
