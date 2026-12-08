# 1020. Number of Enclaves

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Depth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Union--Find-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 51 ms |
| Memory | 22 MB |
| Submission Date | 2026-12-08T06:41:52.583Z |
| Platform | leetcode |

## Problem Statement

<p>You are given an <code>m x n</code> binary matrix <code>grid</code>, where <code>0</code> represents a sea cell and <code>1</code> represents a land cell.</p>

<p>A <strong>move</strong> consists of walking from one land cell to another adjacent (<strong>4-directionally</strong>) land cell or walking off the boundary of the <code>grid</code>.</p>

<p>Return <em>the number of land cells in</em> <code>grid</code> <em>for which we cannot walk off the boundary of the grid in any number of <strong>moves</strong></em>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/enclaves1.jpg" style="width: 333px; height: 333px;" />
<pre>
<strong>Input:</strong> grid = [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]
<strong>Output:</strong> 3
<strong>Explanation:</strong> There are three 1s that are enclosed by 0s, and one 1 that is not enclosed because its on the boundary.
</pre>

<p>
```

**Example 2:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/enclaves2.jpg" style="width: 333px; height: 333px;" />
<pre>
<strong>Input:</strong> grid = [[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]]
<strong>Output:</strong> 0
<strong>Explanation:</strong> All 1s are either on the boundary or can reach the boundary.
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>m == grid.length</code>
- <code>n == grid[i].length</code>
- <code>1 &lt;= m, n &lt;= 500</code>
- <code>grid[i][j]</code> is either <code>0</code> or <code>1</code>.

## Solution

```py
class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        from collections import deque
        q = deque()
        for i in range(m):
            if grid[i][0] == 1:
                grid[i][0] = 0
                q.append([i,0])
            if grid[i][n-1] == 1:
                grid[i][n-1] = 0
                q.append([i,n-1])

        for i in range(n):
            if grid[0][i] == 1:
                grid[0][i] = 0
                q.append([0,i])
            if grid[m-1][i] == 1:
                grid[m-1][i] = 0
                q.append([m-1,i])
        
        directions = [(0,-1) , (-1,0) , (1,0) , (0,1)]
        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                nr = r + dr
                nc = c + dc
                if 0<=nr < m and 0<=nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 0
                    q.append([nr,nc])
        ans= 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    ans+=1
        return ans
        
```

[View on LeetCode](https://leetcode.com/problems/number-of-enclaves/)
