import random
from board.board import Board
from heuristics.manhattan import ManhattanHeuristic
from solver import AStarSolver
from utils.solvability import is_solvable


def generate_solvable_puzzle(k):
    # Start from the goal and make random moves to create a solvable puzzle
    tiles = []
    count = 1
    for i in range(k):
        row = []
        for j in range(k):
            if i == k - 1 and j == k - 1:
                row.append(0)
            else:
                row.append(count)
                count += 1
        tiles.append(row)

    board = Board(tiles, k)

    # Make 100 random moves from the goal
    for step in range(100):
        neighbors = board.get_neighbors()
        board = random.choice(neighbors)

    return board


def main():
    k = 4
    num_puzzles = 10
    weights = [1.0, 1.2, 2.0, 5.0]
    heuristic = ManhattanHeuristic()

    # Generate puzzles
    puzzles = []
    while len(puzzles) < num_puzzles:
        puzzle = generate_solvable_puzzle(k)
        if is_solvable(puzzle):
            puzzles.append(puzzle)

    # Print header
    print("Test Case | W     | Nodes Explored | Solution Cost")
    print("----------|-------|----------------|---------------")

    for i in range(len(puzzles)):
        for w in weights:
            solver = AStarSolver(heuristic, weight=w)
            result, nodes_explored = solver.solve(puzzles[i])

            if result is not None:
                cost = len(result) - 1
            else:
                cost = -1

            print("    " + str(i + 1) + "     | " + str(w) + " |     " + str(nodes_explored) + "      |     " + str(cost))
        print("----------|-------|----------------|---------------")


main()
