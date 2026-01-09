class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
        n = len(matrix)
        expected = set(range(1, n + 1))
        
        # Check rows
        for row in matrix:
            if set(row) != expected:
                return False
        
        # Check columns
        for col in range(n):
            column = set(matrix[row][col] for row in range(n))
            if column != expected:
                return False
        
        return True