"""Quick sort implementation."""

from __future__ import annotations

from typing import Callable, List, MutableSequence, Sequence, TypeVar

T = TypeVar("T")


def quicksort(values: Sequence[T], *, key: Callable[[T], object] | None = None) -> List[T]:
    """Return a new list containing the items from values sorted.

    This implementation chooses the middle element as the pivot, partitions
    into three buckets, and recursively sorts the partitions.
    """
    if len(values) <= 1:
        return list(values)

    pivot_index = len(values) // 2
    pivot = values[pivot_index]
    key_fn = key or (lambda item: item)
    pivot_key = key_fn(pivot)
    less: List[T] = []
    equal: List[T] = []
    greater: List[T] = []

    for item in values:
        item_key = key_fn(item)
        if item_key < pivot_key:
            less.append(item)
        elif item_key > pivot_key:
            greater.append(item)
        else:
            equal.append(item)

    return quicksort(less, key=key_fn) + equal + quicksort(greater, key=key_fn)


def quicksort_in_place(items: MutableSequence[T], *, key: Callable[[T], object] | None = None) -> None:
    """Sort items in place using quicksort."""
    key_fn = key or (lambda item: item)

    def partition(low: int, high: int) -> int:
        pivot_value = items[high]
        pivot_key = key_fn(pivot_value)
        i = low - 1
        for j in range(low, high):
            if key_fn(items[j]) <= pivot_key:
                i += 1
                items[i], items[j] = items[j], items[i]
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1

    def quicksort_range(low: int, high: int) -> None:
        if low < high:
            pivot_index = partition(low, high)
            quicksort_range(low, pivot_index - 1)
            quicksort_range(pivot_index + 1, high)

    quicksort_range(0, len(items) - 1)


if __name__ == "__main__":
    sample = [3, 6, 1, 8, 4, 5, 2, 7]
    print(quicksort(sample))
    quicksort_in_place(sample)
    print(sample)
