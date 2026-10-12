"""AVL-balanced binary search tree storing unique keys."""

from __future__ import annotations


from collections.abc import Iterator
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class _Node(Generic[T]):
    key: T
    left: "_Node[T] | None" = None
    right: "_Node[T] | None" = None
    height: int = 1


def _height(node: _Node[T] | None) -> int:
    return node.height if node is not None else 0


def _refresh_height(node: _Node[T]) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))


def _rotate_right(root: _Node[T]) -> _Node[T]:
    """Rotate a left-heavy subtree clockwise."""
    pivot = root.left
    assert pivot is not None
    root.left = pivot.right
    pivot.right = root
    _refresh_height(root)
    _refresh_height(pivot)
    return pivot


def _rotate_left(root: _Node[T]) -> _Node[T]:
    """Rotate a right-heavy subtree counterclockwise."""
    pivot = root.right
    assert pivot is not None
    root.right = pivot.left
    pivot.left = root
    _refresh_height(root)
    _refresh_height(pivot)
    return pivot


def _balance(node: _Node[T]) -> _Node[T]:
    """Restore the AVL height invariant for ``node`` and its children."""
    _refresh_height(node)
    balance_factor = _height(node.left) - _height(node.right)

    if balance_factor > 1:
        assert node.left is not None
        if _height(node.left.left) < _height(node.left.right):
            node.left = _rotate_left(node.left)
        return _rotate_right(node)

    if balance_factor < -1:
        assert node.right is not None
        if _height(node.right.right) < _height(node.right.left):
            node.right = _rotate_right(node.right)
        return _rotate_left(node)

    return node


class AVLTree(Generic[T]):
    """A set-like collection that keeps comparable values in sorted order."""

    def __init__(self) -> None:
        self._root: _Node[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        """Yield values in ascending order without recursive traversal."""
        stack: list[_Node[T]] = []
        node = self._root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key
            node = node.right

    def __contains__(self, key: object) -> bool:
        node = self._root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right  # type: ignore[operator]
        return False

    def add(self, key: T) -> bool:
        """Add ``key`` and return whether the tree changed."""

        def insert(node: _Node[T] | None) -> tuple[_Node[T], bool]:
            if node is None:
                return _Node(key), True
            if key < node.key:
                node.left, added = insert(node.left)
            elif key > node.key:
                node.right, added = insert(node.right)
            else:
                return node, False
            return _balance(node), added

        self._root, added = insert(self._root)
        if added:
            self._size += 1
        return added

    def discard(self, key: T) -> bool:
        """Remove ``key`` and return whether the tree changed."""

        def remove(node: _Node[T] | None, target: T) -> tuple[_Node[T] | None, bool]:
            if node is None:
                return None, False
            if target < node.key:
                node.left, removed = remove(node.left, target)
            elif target > node.key:
                node.right, removed = remove(node.right, target)
            else:
                if node.left is None:
                    return node.right, True
                if node.right is None:
                    return node.left, True

                successor = node.right
                while successor.left is not None:
                    successor = successor.left
                node.key = successor.key
                node.right, _ = remove(node.right, successor.key)
                removed = True

            return _balance(node), removed

        self._root, removed = remove(self._root, key)
        if removed:
            self._size -= 1
        return removed
