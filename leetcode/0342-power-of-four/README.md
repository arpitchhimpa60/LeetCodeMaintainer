# 342. Power of Four

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Topic](https://img.shields.io/badge/Topic-Math-blue) ![Topic](https://img.shields.io/badge/Topic-Bit_Manipulation-blue) ![Topic](https://img.shields.io/badge/Topic-Recursion-blue) ![Language](https://img.shields.io/badge/Language-python3-orange)

## Metadata

| Field | Value |
| --- | --- |
| Runtime | 2 ms |
| Memory | 19.1 MB |
| Submission Date | 2026-12-03T18:25:03.162Z |
| Platform | leetcode |

## Problem Statement

<p>Given an integer <code>n</code>, return <em><code>true</code> if it is a power of four. Otherwise, return <code>false</code></em>.</p>

<p>An integer <code>n</code> is a power of four, if there exists an integer <code>x</code> such that <code>n == 4<sup>x</sup></code>.</p>

<p>&nbsp;</p>
<p>

## Examples

**Example 1:**

```
</p>
<pre><strong>Input:</strong> n = 16
<strong>Output:</strong> true
</pre><p>
```

**Example 2:**

```
</p>
<pre><strong>Input:</strong> n = 5
<strong>Output:</strong> false
</pre><p>
```

**Example 3:**

```
</p>
<pre><strong>Input:</strong> n = 1
<strong>Output:</strong> true
</pre>
<p>&nbsp;</p>
```

## Constraints

- <code>-2<sup>31</sup> &lt;= n &lt;= 2<sup>31</sup> - 1</code>

## Solution

```py
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n <= 0:
            return False
        if n == 1:
            return True
        if n % 4 != 0:
            return False
        return self.isPowerOfFour(n // 4)
        
```

[View on LeetCode](https://leetcode.com/problems/power-of-four/)
