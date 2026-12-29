class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # for i in range(len(board)):
        #     num_set = set()
        #     for length in board[i]:
        #         if length != "." and length in num_set:
        #             return False
        #         num_set.add(length)
            
        # for i in range(9):
        #     num_set = set()
        #     j = 0
        #     while (j < 9):
        #         if board[i][j] != "." and board[i][j] in num_set:
        #              return False
        #         num_set.add(board[i][j])
        #     j += 1

        # for 3*3 matrics
        from collections import defaultdict
        boxes = defaultdict(set)
        rows = defaultdict(set)
        cols = defaultdict(set)
        for row in range(9):
            for col in range(9):
                #for 3*3 matrix
                box = (row//3, col//3)
                value = board[row][col]
                if value != "." and value in boxes[box]:
                    return False
                boxes[box].add(value)

                # for row duplicates
                if value != "." and value in rows[row]:
                    return False
                rows[row].add(value)

                # for col duplicates
                if value != "." and value in cols[col]:
                    return False
                cols[col].add(value)
        return True