# Two Sum

- Problem: #1
- Difficulty: Easy
- LeetCode: https://leetcode.com/problems/two-sum/

## Solutions

| Language | File | Runtime | Memory |
|----------|------|---------|--------|
| Python3 | [solution.py](solution.py) | 1 ms | 20.2 MB |

## Topics

- Array
- Hash Table
Approach:

 for i in range(len(nums)):
     diff = target - nums[i]
        if diff in d :
            return i,d[diff]
         else :
            d[nums[i]] = i

