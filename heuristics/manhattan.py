from heuristics.base import Heuristic

class ManhattanHeuristic(Heuristic):

    def calculate(self,board):
        distance =0
        for i in range(board.k):
            for j in range(board.k):
                val= board.tiles[i][j]

                if val==0:
                    continue
                goal_row=(val-1)//board.k
                goal_col=(val-1)%board.k

                distance +=abs(i-goal_row) +abs(j-goal_col)

        return distance        



