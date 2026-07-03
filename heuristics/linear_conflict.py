from heuristics.manhattan import ManhattanHeuristic

class LinearConflictHeuristic(ManhattanHeuristic):
    def calculate(self, board):

        distance=ManhattanHeuristic.calculate(self,board)
        conflicts=0

        for row in range(board.k):
            for j in range(board.k):

                val_j= board.tiles[row][j]
                
                if val_j==0:
                    continue
                goal_row_j=(val_j -1)// board.k

                if goal_row_j!= row:
                    continue

                for k in range(j+1,board.k):

                    val_k=board.tiles[row][k]

                    if val_k == 0:
                        continue
                    goal_row_k=(val_k-1)//board.k
                    if goal_row_k != row:
                        continue
                    goal_col_j=(val_j-1)%board.k
                    goal_col_k=(val_k-1)%board.k

                    if goal_col_j > goal_col_k:
                        conflicts+=1
        
        for col in range(board.k):
            for i in range(board.k):
                val_i=board.tiles[i][col]
                if val_i ==0:
                    continue
                goal_col_i=(val_i -1)%board.k
                if goal_col_i != col:
                    continue
                
                for k in range(i+1,board.k):
                    val_k=board.tiles[k][col]

                    if val_k==0:
                        continue

                    goal_col_k=(val_k -1)%board.k

                    if goal_col_k != col:
                        continue
                    goal_row_i= (val_i -1)//board.k
                    goal_row_k = (val_k -1)//board.k

                    if goal_row_i > goal_row_k:
                        conflicts +=1

        distance+=2*conflicts
        return distance                


