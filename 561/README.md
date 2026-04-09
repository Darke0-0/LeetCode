# 561. Array Partition

**Difficulty:** Easy

## Problem

You are given an array of `2n` integers, `nums`.

All the integers of `nums` are present **exactly twice**. You need to partition the `2n` integers into `n` pairs `(a₁, b₁), (a₂, b₂), ..., (aₙ, bₙ)` such that the sum of `min(aᵢ, bᵢ)` for all `i` is maximized. Return the maximum sum.

## Examples

### Example 1

```
Input:  nums = [1,4,3,2]
Output: 4
```

**Explanation:**
We can pair the elements in the following ways:
1. (1, 4) and (2, 3). Sum = min(1, 4) + min(2, 3) = 1 + 2 = 3.
2. (1, 3) and (2, 4). Sum = min(1, 3) + min(2, 4) = 1 + 2 = 3.
3. (1, 2) and (3, 4). Sum = min(1, 2) + min(3, 4) = 1 + 3 = 4.

The maximum sum is 4.

### Example 2

```
Input:  nums = [6,2,6,5,1,2]
Output: 9
```

**Explanation:**
We can pair the elements in the following ways:
1. (1, 2), (2, 5), (6, 6). Sum = min(1, 2) + min(2, 5) + min(6, 6) = 1 + 2 + 6 = 9.

The maximum sum is 9.

## Constraints

- `1 <= n <= 10⁴`
- `nums.length == 2 * n`
- `-10⁴ <= nums[i] <= 10⁴`
