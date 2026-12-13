# Assignment 6 — Documentation and test cases

## 6.1 Game search algorithms
Run:
```bash
python part1_game_search.py
python part1_game_search.py --test
```
Test cases:
- Empty Tic-Tac-Toe board: Minimax and Alpha-Beta should return game value 0 (with optimal play).
- The heuristic Alpha-Beta function should return a legal move from an empty board.
- MCTS should return one of the nine legal cells.
- Try a board with an immediate winning move by calling `alpha_beta` with that board; the selected move should complete the three-in-a-row.

Algorithms:
- Minimax explores possible moves assuming both players play optimally.
- Alpha-Beta gives the same decision while pruning branches that cannot affect the result.
- Heuristic Alpha-Beta stops at a depth limit and estimates board quality.
- Monte-Carlo Tree Search demonstration uses repeated random playouts from each possible first move. This is a simplified rollout-based version, rather than a full tree-selection/expansion MCTS implementation.

## 6.2 Travel planner
Run `python part2_travel_planner.py`. Try interests `history,nature` and `food,places` and `tourist.attractions`.


