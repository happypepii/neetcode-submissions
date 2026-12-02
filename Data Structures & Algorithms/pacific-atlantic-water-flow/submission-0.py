class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(r, c, prev, ocean):
            if (r, c) in ocean:
                return

            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            if heights[r][c] < prev:
                return

            ocean.add((r, c))

            dfs(r - 1, c, heights[r][c], ocean)
            dfs(r + 1, c, heights[r][c], ocean)
            dfs(r, c - 1, heights[r][c], ocean)
            dfs(r, c + 1, heights[r][c], ocean)

        # Pacific: top and left
        for c in range(cols):
            dfs(0, c, heights[0][c], pacific)

        for r in range(rows):
            dfs(r, 0, heights[r][0], pacific)

        # Atlantic: bottom and right
        for c in range(cols):
            dfs(rows - 1, c, heights[rows - 1][c], atlantic)

        for r in range(rows):
            dfs(r, cols - 1, heights[r][cols - 1], atlantic)

        return list(pacific & atlantic)