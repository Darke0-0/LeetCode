# 1686. Stone Game VI

**Difficulty:** Medium

## Problem

Alice and Bob take turns playing a game, with Alice starting first.

Initially, there are `n` stones, and each stone has an associated value. You are given two integer arrays `aliceValues` and `bobValues` of the same length `n`, where `aliceValues[i]` and `bobValues[i]` represent the values of the `i`-th stone for Alice and Bob, respectively.

In each turn, the current player chooses any stone that has not been chosen yet and takes it. The game ends when all stones have been taken.

Both players want to maximize their total score. The score of a player is the sum of the values of the stones they have taken.

Return `1` if Alice wins, `-1` if Bob wins, or `0` if they draw.

## Examples

### Example 1

```
Input:  aliceValues = [1,3], bobValues = [2,1]
Output: 1
```

**Explanation:**
If Alice takes stone 1 (0-indexed) first, Alice will receive 3 points.
Bob can only choose stone 0, and will only receive 2 points.
Alice wins.

### Example 2

```
Input:  aliceValues = [1,2], bobValues = [3,1]
Output: 0
```

**Explanation:**
If Alice takes stone 0, and Bob takes stone 1, they will both have 1 point.
Draw.

### Example 3

```
Input:  aliceValues = [2,4,3], bobValues = [1,6,7]
Output: -1
```

**Explanation:**
Regardless of how Alice plays, Bob will be able to have more points than Alice.
For example, if Alice takes stone 1, Bob can take stone 2, and Alice takes stone 0, Alice will have 6 points to Bob's 7.
Bob wins.

## Constraints

- `n == aliceValues.length == bobValues.length`
- `1 <= n <= 10⁵`
- `1 <= aliceValues[i], bobValues[i] <= 100`
