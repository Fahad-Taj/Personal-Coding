# Leetcode 54
# Given an m x n matrix, return all elements of the matrix in spiral order.

from typing import List
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        n = len(matrix)
        m = len(matrix[0])

        directions = [(0,1), (1,0), (0,-1), (-1, 0)]
        dir_ptr = 0
        visited = set()
        res = []
        i, j = 0, 0
        while len(res) < n * m:
            dir_i = directions[dir_ptr][0]
            dir_j = directions[dir_ptr][1]

            if (i,j) not in visited:
                res.append(matrix[i][j])
                visited.add((i,j))

                if (i+dir_i, j+dir_j) not in visited and i+dir_i > -1 and i+dir_i < n and j+dir_j > -1 and j+dir_j < m:
                    i += dir_i
                    j += dir_j

                else:
                    dir_ptr = (dir_ptr + 1) % 4
                    i += directions[dir_ptr][0]
                    j += directions[dir_ptr][1]

        return res
    
sol = Solution()
matrix = [[1,2,3],[4,5,6],[7,8,9]]
matrix2 = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
print(sol.spiralOrder(matrix))
print(sol.spiralOrder(matrix2))
