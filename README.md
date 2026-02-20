# Analyzing Financial Growth Trends      

## Overview
This project implements an efficient algorithm to analyze financial growth trends by transforming a sorted list of growth percentages into a sorted list of squared values. Squaring the values is useful when measuring volatility or magnitude of change, regardless of direction.
The input list is already sorted in non‑decreasing order. However, squaring negative values disrupts that order. The goal is to return a new list of squared values that is also sorted.

## Problem Summary
Given a sorted list of integers (which may include negative values), return a new list containing the squares of each number, sorted in non‑decreasing order.
Example:
Input:  [-8, -3, 2, 4, 10]
Output: [4, 9, 16, 64, 100]



## Clarifying Questions
Before implementing the solution, the following assumptions were confirmed:
- The input list may be empty.
- The input list is guaranteed to be sorted.
- All values are integers.
- The output must be a new list, not an in‑place modification.

## Approach
Why not square and sort?
A simple approach would be:
- Square every value.
- Sort the resulting list.

This works but takes O(n\log n) time.
Optimal Two‑Pointer Strategy (O(n))
Because the input is sorted, the largest squares will always come from the values with the largest absolute magnitude, which are located at the left and right ends of the list.

## Algorithm steps:
- Set a left pointer at the start and a right pointer at the end.
- Create a result list of the same length.
- Fill the result list from the end:
- Compare the absolute values at the left and right pointers.
- Place the larger square at the current end position.
- Move the pointer that produced the larger square.
- Continue until the pointers cross.
This produces a sorted squared list in linear time.

## Time and Space Complexity
Time Complexity:
Runs in O(n) time because each pointer moves inward at most once.
Space Complexity:
Uses O(n) space for the output list.
Auxiliary space is O(1).
