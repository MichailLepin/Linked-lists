# Bug Report: `remove_from_end` function

## Bug Description

The `remove_from_end` function in `kdz.py` has a critical bug that causes a `TypeError` when called with a linked list containing only one element.

## Cause of the Bug

Inside the `while` loop, the code accesses `value[NEXT]` *after* `value` might have been updated to `None`. For a single-element list, `value` becomes `None` after the first iteration, and the subsequent access `value[NEXT]` results in the error: `TypeError: 'NoneType' object is not subscriptable`.

## How to Reproduce

1.  Create a linked list with a single node (e.g., `head, tail = add_to_back_2(10, None, None)`).
2.  Call `remove_from_end(head)`.

## Expected Behavior

The function should return `None`, representing an empty list.

## Actual Behavior

The script crashes with a `TypeError`.
