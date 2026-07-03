import math

from heuristics.base import Heuristic


class  EuclideanHeuristic(Heuristic):
    def calculate(self,board):
        distance=0
        for i in range(board.k):
            for j in range(board.k):
                val =board.tiles[i][j]

                if val ==0:
                    continue

                goal_row=(val-1)//board.k
                goal_col=(val-1)%board.k

                distance+=math.sqrt((i-goal_row)**2 + (j-goal_col)**2)
        return distance  