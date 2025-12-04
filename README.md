# MCTS Algorithm Visualizer

An interactive visualization tool for understanding **Monte Carlo Tree Search (MCTS)** in two-player games.

🎮 **[Try the Live Demo](https://CL-BZH.github.io/MCTS-Visualizer/)** 

---

## What is Monte Carlo Tree Search (MCTS)?

Monte Carlo Tree Search is a powerful algorithm used in artificial intelligence for decision-making in games and other domains. It's particularly famous for its use in AlphaGo, the AI that defeated world champions in the game of Go.

### How MCTS Works

MCTS builds a search tree by simulating many random game playouts. It balances two key concepts:

1. **Exploitation**: Choosing moves that have performed well in past simulations
2. **Exploration**: Trying less-explored moves that might be better

The algorithm repeats four phases in each iteration:

#### 1. 🔍 Selection
Starting from the root (current game state), traverse the tree by selecting child nodes using the **UCB1 formula** (Upper Confidence Bound):

```
UCB1 = (wins / visits) + c × √(ln(parent_visits) / visits)
```

Where:
- `wins / visits` = exploitation term (average reward)
- `c × √(ln(parent_visits) / visits)` = exploration term (encourages trying less-visited nodes)
- `c` = exploration constant (typically √2 ≈ 1.414)

This continues until we reach a node that hasn't been fully explored.

#### 2. ✨ Expansion
When we reach a node with unexplored moves, we expand it by adding a new child node for one of those moves.

#### 3. 🎲 Simulation (Rollout)
From the newly expanded node, simulate a complete game by making random moves (or heuristic-guided moves) until the game ends. This gives us a result: win, loss, or draw.

#### 4. ⬆️ Backpropagation
Propagate the simulation result back up the tree, updating the statistics (visits and wins) of all nodes along the path from the expanded node to the root.

### Why MCTS is Powerful

- **No evaluation function needed**: Unlike traditional game AI, MCTS doesn't require handcrafted evaluation functions
- **Anytime algorithm**: Can be stopped at any time and will return the best move found so far
- **Asymmetric tree growth**: Automatically focuses computational resources on promising branches
- **Handles large state spaces**: Effective even when the game tree is too large to fully explore

### Applications

MCTS has been successfully applied to:
- Board games (Go, Chess, Shogi, Hex)
- Video games (real-time strategy, general game playing)
- Planning and scheduling problems
- Robot navigation
- Resource allocation

---

## About This Visualizer

This tool provides a **step-by-step visualization** of the MCTS algorithm applied to a simple 4-position pair game. You can:

- ⏯️ Watch MCTS iterations in real-time or step through them manually
- 🔍 See the tree grow as the algorithm explores the game space
- 📊 Observe visit counts, win rates, and UCB values for each node
- 🎨 Track which nodes are selected, expanded, simulated, and backpropagated
- ⚙️ Adjust iteration count, speed, and rollout strategy
- 🤖 Play against MCTS or watch it play against random moves

**[Learn how the visualization works →](docs/how-it-works.md)**

---

## Quick Start

### Option 1: Use Online (Easiest)

Simply visit: **[GitHub](https://CL-BZH.github.io/MCTS-Visualizer/)**

### Option 2: Run Locally (Web Visualizer)

1. Download `mcts_visualizer.html`
2. Open it in any modern web browser (Firefox, Safari, ...)
3. No installation or build process required!

### Option 3: Run the Python Implementation

Want to see the code and run MCTS from the command line?

```bash
cd python
python pairgame.py
```

See detailed console traces of every MCTS iteration. Perfect for:
- Understanding the implementation
- Experimenting with parameters
- Running many iterations quickly
- Learning by reading code

**[Read the Python README →](python/README.md)**

### Option 4: Clone from GitHub

```bash
git clone https://github.com/CL-BZH/MCTS-Visualizer.git
cd MCTS-Visualizer
# Open mcts_visualizer.html in your browser OR run python/pairgame.py
```

---

## How to Use

1. **Start MCTS**: Click the "Start" button to begin running MCTS iterations
2. **Adjust Settings**:
   - **Iterations**: Number of MCTS iterations to run (10-100)
   - **Speed**: Animation speed in milliseconds
   - **Step-by-Step Mode**: Manually control each phase of each iteration
   - **Heuristic Rollout**: Use smarter simulations instead of random
3. **Make a Move**: After iterations complete, click "Make Best Move" to apply the best move found
4. **Explore the Tree**: Click on any node to see its statistics and board state
5. **Reset**: Start over with a fresh game at any time

---

## The Game: Simple Pair

The visualizer uses a simple 4-position game to demonstrate MCTS:

- **Board**: 4 positions `[0, 1, 2, 3]`
- **Goal**: Create a matching pair in adjacent positions
- **Winning pairs**: `[0,1]`, `[1,2]`, or `[2,3]`
- **Players**: Player 1 (Red) and Player 2 (Blue) alternate turns
- **End**: First player to form a pair wins; if the board fills without a pair, it's a draw

This simple game makes it easy to understand the MCTS tree structure while being complex enough to demonstrate the algorithm's decision-making process.

---

## Tree Visualization Legend

- **Gray node**: Root (current game state)
- **Red node**: Player 1's turn
- **Blue node**: Player 2's turn
- **Green highlight**: Backpropagation path
- **Orange highlight**: Selection path
- **Purple highlight**: Simulation path

### Node Information

Each node displays:
- **Action**: `[0]`, `[1]`, `[2]`, or `[3]` - the move that led to this state
- **V**: Visit count
- **W**: Total wins (from the root player's perspective)
- **Win Rate %**: Percentage of simulations won
- **Board state**: `[0,0,0,0]` format showing player positions
- **Next player**: P1 or P2 in color

---

## Technical Details

### Web Visualizer
- **Pure HTML/JavaScript**: No server or build tools required
- **React**: For UI components
- **Canvas API**: For tree rendering
- **Responsive**: Automatically scales tree to fit viewport
- **No dependencies**: All libraries loaded from CDN

### Python Implementation
- **Pure Python 3.7+**: No external dependencies
- **Console-based**: Detailed tracing output
- **Configurable**: Easy to modify and experiment
- **Educational**: Clean, readable code with comments

**See [python/README.md](python/README.md) for Python usage**

---

## Learning Resources

### MCTS Papers and Articles
- [Browne et al. (2012) - A Survey of Monte Carlo Tree Search Methods](https://ieeexplore.ieee.org/document/6145622) - Comprehensive survey paper
- [Silver & Veness (2010) - Monte-Carlo Planning in Large POMDPs](https://proceedings.neurips.cc/paper/2010/file/edfbe1afcf9246bb0d40eb4d8027d90f-Paper.pdf)
- [Wikipedia: Monte Carlo tree search](https://en.wikipedia.org/wiki/Monte_Carlo_tree_search)

### AlphaGo and Beyond
- [Mastering the game of Go with deep neural networks and tree search (Nature 2016)](https://www.nature.com/articles/nature16961)
- [AlphaZero: Mastering Chess and Shogi by Self-Play (arXiv 2017)](https://arxiv.org/abs/1712.01815)

### Tutorials
- [Jeff Bradberry's Introduction to MCTS](https://jeffbradberry.com/posts/2015/09/intro-to-monte-carlo-tree-search/)

---

## Contributing

Contributions are welcome! Here are some ideas:

- Add more game examples (Tic-Tac-Toe, Connect Four, etc.)
- Improve the visualization (animations, better layout)
- Add more statistics and analysis tools
- Implement advanced MCTS variants (RAVE, UCT, etc.)
- Add educational tooltips and guided tours

Please open an issue or pull request on GitHub.

---

## License

MIT License - feel free to use this for learning, teaching, or any other purpose.

---

## Acknowledgments

- Inspired by the groundbreaking work on AlphaGo and AlphaZero
- Built with modern web technologies for maximum accessibility
- Designed for education and understanding of AI algorithms

---

## Contact

Questions? Ideas? Found a bug? 

- Open an [issue on GitHub](https://github.com/CL-BZH/MCTS-Visualizer/issues)

---

**Happy learning! 🎓🤖**
