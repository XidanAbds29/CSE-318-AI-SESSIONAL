import sys
from board.board import Board
from heuristics.hamming import HammingHeuristic
from heuristics.manhattan import ManhattanHeuristic
from heuristics.euclidean import EuclideanHeuristic
from heuristics.linear_conflict import LinearConflictHeuristic
from solver import AStarSolver
from utils.solvability import is_solvable


def read_board_from_file(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    k = int(lines[0].strip())
    tiles = []
    for i in range(1, k + 1):
        row = list(map(int, lines[i].strip().split()))
        tiles.append(row)

    return Board(tiles, k)


def choose_heuristic():
    print("Choose a heuristic:")
    print("1. Hamming Distance")
    print("2. Manhattan Distance")
    print("3. Euclidean Distance")
    print("4. Linear Conflict")
    print("5. All (run all heuristics)")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        return [("Hamming", HammingHeuristic())]
    elif choice == "2":
        return [("Manhattan", ManhattanHeuristic())]
    elif choice == "3":
        return [("Euclidean", EuclideanHeuristic())]
    elif choice == "4":
        return [("Linear Conflict", LinearConflictHeuristic())]
    elif choice == "5":
        return [
            ("Hamming", HammingHeuristic()),
            ("Manhattan", ManhattanHeuristic()),
            ("Euclidean", EuclideanHeuristic()),
            ("Linear Conflict", LinearConflictHeuristic())
        ]
    else:
        print("Invalid choice, using Manhattan")
        return [("Manhattan", ManhattanHeuristic())]


def main():
    # Get the input file name
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = input("Enter input file name: ")

    board = read_board_from_file(filename)
    print("Initial Board:")
    print(board)
    print()

    # Check if solvable
    if not is_solvable(board):
        print("Unsolvable puzzle")
        return

    # Let user pick heuristic
    heuristics = choose_heuristic()

    for name, heuristic in heuristics:
        print("--- Solving with", name, "---")
        solver = AStarSolver(heuristic)
        result, nodes_explored = solver.solve(board)

        if result is not None:
            print("Minimum number of moves =", len(result) - 1)
            print("Nodes explored =", nodes_explored)
            print()
            for step in result:
                print(step)
                print()
        else:
            print("No solution found")
        print()


main()
