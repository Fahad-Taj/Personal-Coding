# Leetcode 73
# Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.

from typing import List
class Solution:
    def set_matrix_zeroes(self, matrix: List[List[int]]) -> List[List[int]]:
        rows = set()
        cols = set()

        n = len(matrix)
        m = len(matrix[0])
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == 0:
                    rows.add(i)
                    cols.add(j)

        for i in range(n):
            for j in range(m):
                if i in rows or j in cols:
                    matrix[i][j] = 0

sol = Solution()
matrix = [[1,1,1],[1,0,1],[1,1,1]]
matrix2 = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
sol.set_matrix_zeroes(matrix)
sol.set_matrix_zeroes(matrix2)
print(matrix)
print(matrix2)