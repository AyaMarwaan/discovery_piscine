import sys
import random
from collections import deque

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def print_board(state):
    """Print the 3x3 puzzle state / طباعة اللوحة بشكل 3x3"""
    for i in range(0, 9, 3):
        print(f"{state[i]} {state[i+1]} {state[i+2]}")

def is_solvable(state):
    """Check solvability using inversion count / فحص قابلية الحل"""
    arr = [x for x in state if x != 0]
    inversions = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inversions += 1
    return inversions % 2 == 0

def get_neighbors(state):
    """Generate all valid next states / توليد الحالات المجاورة"""
    neighbors = []
    zero_idx = state.index(0)
    row, col = divmod(zero_idx, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            new_state = list(state)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            neighbors.append(tuple(new_state))
    return neighbors

def find_multiple_solutions(start_state, max_solutions=5, max_depth=31):
    """
    Explore multiple paths using iterative DFS with a depth limit,
    and also guarantee the shortest path via BFS.
    """
    if start_state == GOAL_STATE:
        return [[start_state]]

    solutions = []

    # 1) Quick BFS to guarantee we always have the absolute shortest path
    queue = deque([(start_state, [start_state])])
    visited_bfs = {start_state}
    shortest_path = None

    while queue:
        current, path = queue.popleft()
        for neighbor in get_neighbors(current):
            if neighbor not in visited_bfs:
                new_path = path + [neighbor]
                if neighbor == GOAL_STATE:
                    shortest_path = new_path
                    break
                visited_bfs.add(neighbor)
                queue.append((neighbor, new_path))
        if shortest_path:
            break

    # 2) Depth-limited DFS to discover alternative longer paths
    # حد عمق مناسب حول طول أقصر مسار لضمان السرعة وعدم تعليق البرنامج
    depth_limit = min(max_depth, len(shortest_path) - 1 + 12)
    stack = [(start_state, [start_state], {start_state})]
    seen_lengths = set()

    while stack and len(solutions) < max_solutions:
        current, path, in_path = stack.pop()
        if len(path) - 1 >= depth_limit:
            continue

        for neighbor in get_neighbors(current):
            if neighbor in in_path:
                continue
            new_path = path + [neighbor]
            if neighbor == GOAL_STATE:
                moves = len(new_path) - 1
                if moves not in seen_lengths:
                    seen_lengths.add(moves)
                    solutions.append(new_path)
                    print(f"Solving in {moves} moves")
            else:
                stack.append((neighbor, new_path, in_path | {neighbor}))

    # Ensure shortest path is included and reported
    shortest_moves = len(shortest_path) - 1
    if shortest_moves not in seen_lengths:
        solutions.append(shortest_path)
        print(f"Solving in {shortest_moves} moves")

    return solutions

def parse_initial_state():
    """Parse initial state from CLI args, file, or generate randomly"""
    if len(sys.argv) == 1:
        nums = list(range(9))
        random.shuffle(nums)
        return tuple(nums)
    elif len(sys.argv) == 2:
        arg = sys.argv[1]
        try:
            with open(arg, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            content = arg
        nums = [int(x) for x in content.replace(',', ' ').split()]
    else:
        nums = [int(x) for x in sys.argv[1:]]

    if len(nums) != 9 or set(nums) != set(range(9)):
        print("Error: Invalid puzzle state. Provide unique digits 0-8.")
        sys.exit(1)
    return tuple(nums)

def main():
    initial_state = parse_initial_state()

    print("Initial state of the puzzle:")
    print_board(initial_state)
    print("\nSolving the puzzle...")

    if not is_solvable(initial_state):
        print("Puzzle is unsolvable!")
        return

    if initial_state == GOAL_STATE:
        print("Puzzle is already solved! 0 moves needed.")
        return

    solutions = find_multiple_solutions(initial_state)
    shortest_path = min(solutions, key=len)
    shortest_moves = len(shortest_path) - 1

    print(f"\nShortest path found: {shortest_moves} moves\n")
    for idx, state in enumerate(shortest_path[1:], start=1):
        print(f"Step {idx}:")
        print_board(state)
        print()

if __name__ == "__main__":
    main()
