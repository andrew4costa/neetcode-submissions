class Solution:
    def isValidSudoku(self, board):
        """
        for i in range(9):
            rows = set()
            cols = set()
            box = set()
            for j in range(9):
                # Check row
                if board[i][j] != '.':
                    if board[i][j] in rows:
                        return False
                    rows.add(board[i][j])

                # Check column
                if board[j][i] != '.':
                    if board[j][i] in cols:
                        return False
                    cols.add(board[j][i])

                # Check 3x3 box
                r = (i // 3) * 3 + j // 3
                c = (i % 3) * 3 + j % 3
                if board[r][c] != '.':
                    if board[r][c] in box:
                        return False
                    box.add(board[r][c])

        return True
        """
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        boxes = collections.defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board)):
                if board[r][c] == '.':
                    continue
                if (board[r][c] in rows[r] or
                    board[r][c] in cols[c] or
                    board[r][c] in boxes[(r//3, c//3)]):
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                boxes[(r//3, c//3)].add(board[r][c])
        return True 

