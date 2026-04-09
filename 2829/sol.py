#  Brute

class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        if n == 1:
            return 1

        if k == 1:
            summ = 0
            for i in range(1,n+1):
                summ += i
            return summ
        
        ans = [1]
        curr = 2
        mini = 1
        maxi = 1

        while len(ans) < n:
            if curr +  mini > k or curr + maxi < k:
                ans.append(curr)
                maxi = ans[-1]
            else:
                diff = k - curr
                i = 0
                while ans[i] < diff:
                    i += 1
                if ans[i] != diff:
                    ans.append(curr)
            curr += 1

        summ = 0
        for i in ans:
            summ += i

        return summ

# Greedy

class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        used = set()
        total = 0
        curr = 1

        while len(used) < n:
            if (k - curr) not in used:
                used.add(curr)
                total += curr
            curr += 1

        return total

# O(1)

class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        m = k // 2

        if n <= m:
            return n * (n + 1) // 2

        first = m * (m + 1) // 2
        rem = n - m
        second = rem * (2 * k + rem - 1) // 2

        return first + second