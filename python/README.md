# Python MCTS Implementation

This is the original Python implementation that inspired the web-based visualizer. It provides a command-line interface with detailed tracing of the MCTS algorithm.

## Features

- **Complete MCTS implementation** with the four phases (Selection, Expansion, Simulation, Backpropagation)
- **Detailed console tracing** showing every step of the algorithm
- **Two rollout strategies**: Random and Heuristic
- **Game statistics** after each iteration
- **Player vs Random AI** gameplay

## Requirements

- Python 3.7 or higher
- No external dependencies (uses only standard library)

## How to Run

```bash
python pairgame.py
```

This will start a game between:
- **Player 1**: MCTS agent (with console tracing)
- **Player 2**: Random agent

## Understanding the Output

The script prints detailed traces for each MCTS iteration:

### Example Output

```
Turn 1 | Board: (0, 0, 0, 0) | Player 1's move
-----------------------------------------------------------------------
Root: Node(S: (0, 0, 0, 0), A: None, V: 0, W: 0.0, Next_P: 1, Root: P1)
Expand from root
	=> child node: Node(S: (1, 0, 0, 0), A: 0, V: 0, W: 0.0, Next_P: 2, Root: P1)

Iteration 1:
Rolled out from state (1, 0, 0, 0)
	->Backprop:
	----->N(A:0, B:(1, 0, 0, 0), Next_P:2) visits=0->1, wins_P1=0.0->1.0
Total number of visits: 0 -> 1
```

### What the traces show:

- **Selection path**: Shows which nodes were traversed using UCB1
- **Expansion**: When new child nodes are added
- **Simulation**: The moves made during random rollout
- **Backpropagation**: How visit counts and win statistics are updated

## Configuration

You can modify the MCTS configuration at the bottom of the file:

```python
# Default configurations
RANDOM_ROLLOUT_CONFIG = MCTSConfig(
    iterations=30,           # Number of MCTS iterations
    rollout_function=None,   # Use random rollout
    c_param=1.4,             # UCB1 exploration parameter
    verbose=True             # Print detailed traces
)

HEURISTIC_ROLLOUT_CONFIG = MCTSConfig(
    iterations=30,
    rollout_function=MCTSNode.heuristic_rollout,  # Use smart rollout
    c_param=1.4,
    verbose=True
)
```

## Switching Between Rollout Strategies

In the `get_mcts_move_traced()` function, you can change the rollout strategy:

### Random Rollout (Default)
```python
move = get_mcts_move_traced(current_state, RANDOM_ROLLOUT_CONFIG)
```

### Heuristic Rollout (Smarter)
```python
move = get_mcts_move_traced(current_state, HEURISTIC_ROLLOUT_CONFIG)
```

## Making Both Players Use MCTS

In the `play_game_mcts_vs_random()` function, replace this line:

```python
# Player 2 uses Random Agent
move = get_random_move(current_state)
```

With:

```python
# Player 2 uses MCTS
move = get_mcts_move_traced(current_state)
```

## Code Structure

### Classes

- **`SimplePairGame`**: The game logic (4-position pair game)
  - `get_available_moves()`: Returns list of empty positions
  - `make_move(move)`: Returns new game state after move
  - `is_terminal()`: Checks if game is over
  - `get_winner()`: Returns winner (1, 2, or None)

- **`MCTSNode`**: Tree node for MCTS
  - `expand()`: Adds a new child node
  - `rollout()`: Random simulation to terminal state
  - `heuristic_rollout()`: Smart simulation with winning/blocking moves
  - `backpropagate(result)`: Updates statistics up the tree
  - `best_child(c_param)`: Selects best child using UCB1

- **`MCTSConfig`**: Configuration dataclass
  - `iterations`: Number of MCTS iterations
  - `rollout_function`: Which rollout strategy to use
  - `c_param`: UCB1 exploration constant
  - `verbose`: Enable/disable detailed tracing

### Functions

- **`get_mcts_move_traced()`**: Main MCTS search with console output
- **`get_random_move()`**: Simple random move selection
- **`play_game_mcts_vs_random()`**: Main game loop

## Heuristic Rollout Strategy

The heuristic rollout uses smart rules:

1. **Win immediately**: If there's a winning move, take it
2. **Block opponent**: If opponent can win next turn, block them
3. **Create double threat**: Make a move that creates two winning opportunities
4. **Random**: Fall back to random if none of the above apply

This makes MCTS converge faster to good moves.

## Comparing with the Web Visualizer

This Python implementation does the same thing as the web visualizer, but:

- ✅ **Pros**: 
  - Faster execution
  - Complete detailed traces in console
  - Easy to modify and experiment
  - Can run with more iterations
  
- ❌ **Cons**:
  - No visual tree representation
  - Harder to follow for beginners
  - Can't step through individual phases
  - Console output can be overwhelming

**Recommendation**: Use this Python script for:
- Understanding the code implementation
- Running experiments with different parameters
- Testing new rollout strategies
- Performance analysis with many iterations

Use the web visualizer for:
- Learning how MCTS works visually
- Teaching or presenting
- Step-by-step exploration
- Seeing the tree structure

## Example: Running a Quick Test

```python
# Modify the main section:
if __name__ == '__main__':
    # Test with heuristic rollout
    state = SimplePairGame()
    move = get_mcts_move_traced(state, HEURISTIC_ROLLOUT_CONFIG)
    print(f"\nBest move: {move}")
```

## Exercises

1. **Modify the exploration parameter**: Change `c_param` from 1.4 to 0.7 or 2.0 and observe how it affects move selection

2. **Increase iterations**: Try 50 or 100 iterations and see how confidence improves

3. **Implement a new rollout strategy**: Create your own `custom_rollout()` function

4. **Add new heuristics**: Extend the heuristic rollout with more smart rules

## Common Issues

**Issue**: Too much console output  
**Solution**: Set `verbose=False` in the config

**Issue**: Want to see final tree structure  
**Solution**: Use the web visualizer instead, or add a `print_tree()` function

**Issue**: Game takes too long  
**Solution**: Reduce the number of iterations in the config

## Further Reading

- See the main README.md for MCTS theory and applications
- Check docs/how-it-works.html for detailed algorithm explanation
- Try the web visualizer for interactive learning

---

This Python implementation is the foundation of the web-based visualizer!
