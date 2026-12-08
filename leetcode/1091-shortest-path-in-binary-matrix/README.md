# 1091. Shortest Path in Binary Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow) ![Topic](https://img.shields.io/badge/Topic-Array-blue) ![Topic](https://img.shields.io/badge/Topic-Breadth--First_Search-blue) ![Topic](https://img.shields.io/badge/Topic-Matrix-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 143 ms |
| Memory | 19.5 MB |
| Submission Date | 2026-12-08T06:27:37.966Z |
| Platform | leetcode |

## Problem Statement

<p>Given an <code>n x n</code> binary matrix <code>grid</code>, return <em>the length of the shortest <strong>clear path</strong> in the matrix</em>. If there is no clear path, return <code>-1</code>.</p>

<p>A <strong>clear path</strong> in a binary matrix is a path from the <strong>top-left</strong> cell (i.e., <code>(0, 0)</code>) to the <strong>bottom-right</strong> cell (i.e., <code>(n - 1, n - 1)</code>) such that:</p>

<ul>
	<li>All the visited cells of the path are <code>0</code>.</li>
	<li>All the adjacent cells of the path are <strong>8-directionally</strong> connected (i.e., they are different and they share an edge or a corner).</li>
</ul>

<p>The <strong>length of a clear path</strong> is the number of visited cells of this path.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/example1_1.png" style="width: 500px; height: 234px;" />
<pre>
<strong>Input:</strong> grid = [[0,1],[1,0]]
<strong>Output:</strong> 2
</pre>

<p>
```

**Example 2:**

```
</p>
<img alt="" src="https://assets.leetcode.com/uploads/2021/02/18/example2_1.png" style="height: 216px; width: 500px;" />
<pre>
<strong>Input:</strong> grid = [[0,0,0],[1,1,0],[1,1,0]]
<strong>Output:</strong> 4
</pre>

<p>
```

**Example 3:**

```
</p>

<pre>
<strong>Input:</strong> grid = [[1,0,0],[1,1,0],[1,1,0]]
<strong>Output:</strong> -1
</pre>

<p>&nbsp;</p>
```

## Constraints

- <code>n == grid.length</code>
- <code>n == grid[i].length</code>
- <code>1 &lt;= n &lt;= 100</code>
- <code>grid[i][j] is 0 or 1</code>

## Solution

```py
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        from collections import deque
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        q = deque()
        q.append([0,0,1])
        grid[0][0] = 1
        directions = [(-1,1) , (0,1) , (1,1) , (-1,0) , (1,0) , (-1,-1) ,(0,-1) , (1,-1)]
        while q:
            r,c,dist = q.popleft()
            if r==n-1 and c == n-1:
                return dist
            for dr,dc in directions:
                nr = dr + r
                nc = dc + c
                if 0<=nr < n and 0<=nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append([nr,nc,dist+1])
        return -1

        
```

[View on LeetCode](https://leetcode.com/problems/shortest-path-in-binary-matrix/)
