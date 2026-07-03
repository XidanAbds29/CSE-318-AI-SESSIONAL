from heuristics.base import Heuristic


class HammingHeuristic(Heuristic):

    def calculate(self, board):
        
        count=0
        expected =1
        for i in range(board.k):
            for j in range(board.k):

                if i==board.k-1 and j ==board.k-1:
                    break
                
                if board.tiles[i][j] != expected:
                    count +=1

                expected +=1
        
        return count
