import heapq

class SearchNode:

    def __init__(self,board,g,h,parent):

        self.board = board
        self.g =g
        self.h =h
        self.parent=parent

    def __lt__(self,other):

        return (self.g+self.h)<(other.g+other.h)    

class AStarSolver:

    def __init__(self,heuristic,weight=1.0):

        self.heuristic=heuristic
        self.weight=weight

    def solve(self, initial_board):

        h=self.weight*self.heuristic.calculate(initial_board)

        start_node=SearchNode(initial_board, 0,h,None)


        open_list=[]
        heapq.heappush(open_list,start_node)
        closed_set=set()

        nodes_explored=0

        while open_list:

            current=heapq.heappop(open_list)

            if current.board in closed_set:
                continue

            closed_set.add(current.board)
            nodes_explored += 1

            if current.board.is_goal():
                 path=[]
                 node=current
                 while node is not None:

                    path.append(node.board)
                    node= node.parent
                 path.reverse()

                 return path,nodes_explored

            for neighbor_board in current.board.get_neighbors():
                if neighbor_board not in closed_set:
                    new_g = current.g + 1
                    new_h = self.weight * self.heuristic.calculate(neighbor_board)
                    new_node = SearchNode(neighbor_board, new_g, new_h, current)
                    heapq.heappush(open_list, new_node)
        
        return None, nodes_explored
