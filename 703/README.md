# 703. Kth Largest Element in a Stream

**Difficulty:** Easy

## Problem

Design a class to find the **k**th largest element in a stream. Note that it is the **k**th largest element in the sorted order, not the **k**th distinct element.

Implement `KthLargest` class:

- `KthLargest(int k, int[] nums)` Initializes the object with the integer `k` and the stream of integers `nums`.
- `int add(int val)` Appends the integer `val` to the stream and returns the element representing the **k**th largest element in the stream.

## Examples

### Example 1

```
Input:  k = 3, nums = [4,5,8,2]
Output: [null, 4, 5, 5, 8, 8]
```

**Explanation:**
```
KthLargest kthLargest = new KthLargest(3, [4,5,8,2]);
kthLargest.add(3);   // return 4
kthLargest.add(5);   // return 5
kthLargest.add(10);  // return 5
kthLargest.add(9);   // return 8
kthLargest.add(4);   // return 8
```

### Example 2

```
Input:  k = 1, nums = []
Output: [null, -3, -2, -2, 0, 0]
```

**Explanation:**
```
KthLargest kthLargest = new KthLargest(1, []);
kthLargest.add(-3);   // return -3
kthLargest.add(-2);   // return -2
kthLargest.add(-4);   // return -2
kthLargest.add(0);    // return 0
kthLargest.add(4);    // return 0
```

## Constraints

- `1 <= k <= 10⁴`
- `0 <= nums.length <= 10⁴`
- `-10⁴ <= nums[i] <= 10⁴`
- `-10⁴ <= val <= 10⁴`
- At most `2 * 10⁴` calls will be made to `add`.
- It is guaranteed that there will be at least `k` elements in the array when you search for the **k**th element.
