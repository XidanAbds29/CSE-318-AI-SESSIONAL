from heuristics.linear_conflict import LinearConflictHeuristic


class CustomHeuristic(LinearConflictHeuristic):

    def calculate(self, board):
        # Start with linear conflict (which already includes manhattan)
        distance = LinearConflictHeuristic.calculate(self, board)

        # Add corner tile penalty
        # If a corner tile is wrong AND the tiles that should be next to it
        # in the goal are also wrong, it needs at least 2 extra moves
        k = board.k
        corners = [
            (0, 0, [(0, 1), (1, 0)]),
            (0, k - 1, [(0, k - 2), (1, k - 1)]),
            (k - 1, 0, [(k - 2, 0), (k - 1, 1)]),
            (k - 1, k - 1, [(k - 2, k - 1), (k - 1, k - 2)])
        ]

        for row, col, neighbors in corners:
            val = board.tiles[row][col]
            if val == 0:
                continue
            goal_row = (val - 1) // k
            goal_col = (val - 1) % k
            # If corner tile is not in goal position
            if goal_row != row or goal_col != col:
                # Check if any neighbor is also misplaced
                for nr, nc in neighbors:
                    nval = board.tiles[nr][nc]
                    if nval == 0:
                        continue
                    n_goal_row = (nval - 1) // k
                    n_goal_col = (nval - 1) % k
                    if n_goal_row != nr or n_goal_col != nc:
                        distance += 2
                        break

        return distance
