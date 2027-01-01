import sys
import random
from collections import deque

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def print_board(state):
    """Print the 3x3 puzzle state / طباعة اللوحة بشكل 3x3"""
    for i in range(0, 9, 3):
        print(f"{state[i]} {state[i+1]} {state[i+2]}")

def is_solvable(state):
    """Check solvability using inversion count / فحص قابلية الحل عبر عدد الانعكاسات"""
    arr = [x for x in state if x != 0]
    inversions = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inversions += 1
    return inversions % 2 == 0

def get_neighbors(state):
    """Generate all valid next states / توليد الحالات المجاورة المسموحة"""
    neighbors = []
    zero_idx = state.index(0)
    row, col = divmod(zero_idx, 3)

    # Possible moves: Up, Down, Left, Right / الحركات الممكنة
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in moves:
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            new_state = list(state)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            neighbors.append(tuple(new_state))
    return neighbors

def solve_bfs(start_state):
    """Find the first/shortest solution using BFS / إيجاد الحل باستخدام BFS"""
    if start_state == GOAL_STATE:
        return [start_state]

    queue = deque([(start_state, [start_state])])
    visited = {start_state}

    while queue:
        current, path = queue.popleft()
        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                new_path = path + [neighbor]
                if neighbor == GOAL_STATE:
                    return new_path
                visited.add(neighbor)
                queue.append((neighbor, new_path))
    return None

def parse_initial_state():
    """Parse initial state from CLI args, file, or generate randomly"""
    if len(sys.argv) == 1:
        # Random 3x3 puzzle / لغز عشوائي
        nums = list(range(9))
        random.shuffle(nums)
        return tuple(nums)
    elif len(sys.argv) == 2:
        # From file or comma/space-separated string / من ملف أو نص
        arg = sys.argv[1]
        try:
            with open(arg, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            content = arg
        nums = [int(x) for x in content.replace(',', ' ').split()]
    else:
        # Space-separated CLI numbers / أرقام مفصولة بمسافات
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

    path = solve_bfs(initial_state)
    steps = len(path) - 1

    if steps == 0:
        print("Puzzle is already solved! 0 steps needed.")
        return

    print(f"Solution found in {steps} steps.\n")
    for idx, state in enumerate(path[1:], start=1):
        print(f"Step {idx}:")
        print_board(state)
        print()

if __name__ == "__main__":
    main()
