class Solution(object):
    def countNegatives(self, grid):
        n = len(grid[0])
        count = 0

        for row in grid:
            left = 0
            right = n

            while left < right:
                mid = (left + right)//2

                if row[mid]<0:
                    right=mid
                else:
                    left=mid+1

            count += n-left

        return count