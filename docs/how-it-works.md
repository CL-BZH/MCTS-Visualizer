# How the Visualization Works

This guide explains the inner workings of the MCTS Visualizer and how to interpret what you see on screen.

**[← Back to Main Page](../README.md)**

---

## Table of Contents

1. [User Interface Overview](#user-interface-overview)
2. [Tree Visualization](#tree-visualization)
3. [Color Coding](#color-coding)
4. [Understanding Node Statistics](#understanding-node-statistics)
5. [MCTS Phases in Detail](#mcts-phases-in-detail)
6. [Step-by-Step Mode](#step-by-step-mode)
7. [Interpreting the Tree Growth](#interpreting-the-tree-growth)
8. [Advanced Features](#advanced-features)

---

## User Interface Overview

The visualizer is divided into three main sections:

### Left Panel: Controls and Information
- **Game State**: Shows the current board and whose turn it is
- **Controls**: Adjust iterations, speed, and algorithm settings
- **Selected Node**: Details about the node you clicked on

### Center Panel: Search Tree
- Visual representation of the MCTS tree
- Each node represents a game state
- Edges show possible moves
- Auto-scales to fit the entire tree

### Bottom Panel: Activity Log
- Real-time log of MCTS operations
- Shows which iteration is running
- Reports final move selections

---

## Tree Visualization

### Tree Layout

The tree grows from top to bottom:
- **Root node** (top): Current game state
- **Children**: Possible next states after one move
- **Grandchildren**: States two moves ahead
- And so on...

### Automatic Scaling

As the tree grows wider and deeper, the visualization automatically:
1. Calculates the space needed for all nodes
2. Scales down if necessary to fit the canvas
3. Centers the tree for optimal viewing
4. Maintains a minimum size (50% of original) for readability

### Node Spacing

The algorithm uses a **smart spacing system**:
- Calculates required width for each subtree
- Allocates space proportionally
- Tighter spacing at deeper levels
- Prevents overlapping while minimizing empty space

---

## Color Coding

### Node Colors

| Color | Meaning | Description |
|-------|---------|-------------|
| 🔴 **Red** | Player 1 node | It's Player 2's turn at this state (Player 1 just played) |
| 🔵 **Blue** | Player 2 node | It's Player 1's turn at this state (Player 2 just played) |
| ⚪ **Gray** | Root node | The current game state where MCTS starts |
| 🟢 **Green** | Backpropagation | Node currently being updated with simulation results |
| 🟠 **Orange** | Selection/Expansion | Node in the selection path or being expanded |
| 🟣 **Purple** | Selected | Node you clicked on for detailed view |

### Edge (Connection) Colors

| Color | Meaning |
|-------|---------|
| Gray | Normal connection between parent and child |
| Orange | Part of current selection path (thick line) |
| Green | Part of backpropagation path (thick line) |

---

## Understanding Node Statistics

Each node displays several pieces of information:

### Top Section: Action Label
```
[2]
```
The number in brackets shows which position was played to reach this state (0-3).
Root node has no action label.

### Inside the Node (After Visits)

For **non-root nodes**:
```
V:15    ← Visit count: how many times MCTS passed through this node
W:8.5   ← Win count: total wins from this node's perspective
57%     ← Win rate: (W/V) × 100
```

For the **root node**:
```
N:100   ← Total number of iterations completed
```

### Below the Node
```
[0,1,0,0]  ← Board state: which positions are occupied
P2         ← Next player's turn (in their color)
```

### Interpreting Statistics

- **High visit count**: MCTS thinks this branch is important
- **High win rate**: This move has performed well in simulations
- **Low visits, high win rate**: Promising but under-explored (will likely get more visits)
- **High visits, low win rate**: Thoroughly explored but not performing well
- **Balanced visits across siblings**: MCTS is uncertain about the best move

---

## MCTS Phases in Detail

### Phase 1: 🔍 Selection

**What happens**: 
- Start at the root
- Use UCB1 formula to select the most promising child
- Repeat until reaching a node that isn't fully expanded

**Visual cues**:
- Selected nodes turn **orange**
- Path is highlighted with thick orange lines
- Selection box appears showing the path taken
- UCB values displayed for each node selected

**When it stops**:
- Found a node with unexplored moves, OR
- Reached a terminal (game over) state

### Phase 2: ✨ Expansion

**What happens**:
- Take the node reached in selection
- Add a new child for one unexplored move

**Visual cues**:
- New node appears in the tree with initial statistics (V:0)
- Marked with a green checkmark ✨ in the selection path
- This new node becomes the starting point for simulation

**Note**: 
- If the node is terminal (game over), no expansion occurs
- The algorithm moves directly to simulation from the selected node

### Phase 3: 🎲 Simulation (Rollout)

**What happens**:
- From the expanded (or selected) node, simulate a complete game
- Make random moves (or heuristic-guided moves if enabled)
- Continue until the game ends

**Visual cues**:
- Simulation box appears showing:
  - Starting board state
  - Each move made during the rollout
  - Final board state
  - Game result (who won)
- Moves are shown as they're played (in step-by-step mode)

**Heuristic vs Random**:
- **Random**: Purely random moves, unbiased exploration
- **Heuristic**: Smarter moves (win if possible, block opponent, create threats)

### Phase 4: ⬆️ Backpropagation

**What happens**:
- Take the simulation result (1.0 for win, 0.5 for draw, 0.0 for loss)
- Update all nodes from the expanded node back to root
- Increment visit count for each node
- Add to win count based on result (from root player's perspective)

**Visual cues**:
- Nodes turn **green** as they're updated
- Path highlighted with thick green lines
- Backpropagation box shows which nodes are being updated
- You can see statistics change in real-time

**Important**: 
- For a given node, the win count is always from the **node owner's perspective**:\
  &rarr; if a node represent the state of the board after Player 1 (respectively Player 2) move,\
  then only if the game is won by Player 1 (respectively Player 2) then
  the win count in the node is increased by 1
- For a draw, the win count for all nodes in the backpropagation path is
  increased by 0.5
- This stays consistent even as you alternate moves in a game

---

## Step-by-Step Mode

Enable this mode for maximum educational value!

### How It Works

1. Each MCTS iteration pauses at the start of each phase
2. You manually click through each step
3. Perfect for understanding exactly what the algorithm does

### Controls in Step-by-Step Mode

**During Selection**:
- **Next Select**: Show the next node in the selection path
- **Finish Selection**: Skip to the end of selection phase

**During Simulation**:
- **Next Sim Step**: Reveal the next move in the rollout
- **Finish Simulation**: Skip to the simulation result

**During Backpropagation**:
- **Next Backprop**: Update the next node in the path
- **Finish Backprop**: Complete all remaining updates

**Between Iterations**:
- **Step** (►): Start the next MCTS iteration

### Learning Tips

- Watch how UCB values change and influence selection
- See how win rates converge with more visits
- Observe which branches get pruned (never visited again)
- Notice how the tree becomes asymmetric (more growth in promising areas)

---

## Interpreting the Tree Growth

### Early Iterations (1-20)

- Tree is shallow and wide
- Many first-level nodes get explored
- Win rates are unstable (based on few simulations)
- Algorithm is exploring all options

### Middle Iterations (20-60)

- Tree starts growing deeper
- Some branches get more visits than others
- Win rates stabilize
- Clear favorites emerge at the first level

### Late Iterations (60-100)

- Most effort on 1-2 promising branches
- Deep exploration of best lines
- Other branches mostly ignored
- Win rates are reliable

### Asymmetric Growth

MCTS naturally creates asymmetric trees:
- Good moves get deeper subtrees (more exploration)
- Bad moves stay shallow (minimal exploration)
- This is **efficient**: computation focused where it matters

---

## Advanced Features

### Selected Node Details

As MCTS runs, the "Selected Node" panel on the left shows details for the currently processing node. You can see the exact board state, visit count, win rate, and statistics for each node as it's selected, expanded, or backpropagated.

### Player 2 Engine

Choose between:
- **Random**: Player 2 makes random legal moves
- **MCTS**: Player 2 also uses MCTS (watch AI vs AI!)

### Heuristic Rollout

Enable for smarter simulations:
1. **Win if possible**: Take winning moves immediately
2. **Block opponent**: Prevent opponent from winning
3. **Create double threats**: Set up multiple winning opportunities
4. **Random otherwise**: Fall back to random for other situations

This can help MCTS converge faster to better moves.

### Tree Navigation

- Tree auto-scrolls to fit the canvas
- Zoom is automatic based on tree size
- Minimum scale ensures nodes stay readable
- If the tree is very large, you may need to scroll

---

## Common Questions

### Why does MCTS visit bad moves?

MCTS must balance exploration and exploitation. Even moves that look bad need some visits to confirm they're actually bad. The UCB1 formula ensures rarely-visited moves get occasional attention.

### Why do win rates change?

Early win rates are based on few simulations and are unreliable. As visits increase, win rates converge to their true values. This is the "law of large numbers" in action.

### Why does the tree look unbalanced?

This is intentional! MCTS allocates more resources to promising branches. An asymmetric tree means MCTS is working efficiently.

### What's a "good" win rate?

- **50%**: Probably a draw or equal position
- **60-70%**: Slight advantage
- **80%+**: Strong advantage
- **90%+**: Nearly winning position
- **100%**: Forced win (if visits are high enough)

### How many iterations do I need?

- **10-20**: Get a rough idea of best moves
- **40-60**: Reasonable confidence in the best move
- **80-100**: High confidence, suitable for strong play

---

## Technical Implementation

### Canvas Rendering

The tree uses HTML5 Canvas API:
- Efficient rendering of large trees
- Smooth scaling and positioning
- Dynamic text sizing based on scale

### React State Management

All visualization state is managed with React hooks:
- Real-time updates as MCTS progresses
- Efficient re-rendering only when needed
- Smooth animations between states

### Tree Layout Algorithm

The spacing algorithm works recursively:
1. Calculate width needed for each leaf node (minimum 50px)
2. For each parent, sum children widths plus spacing
3. Position children proportionally based on their subtree widths
4. This ensures optimal space usage without overlap

### Scaling Algorithm

To fit the tree in the viewport:
1. Calculate full tree bounds (min/max X and Y)
2. Compare to available canvas space (with padding)
3. Scale down if needed (minimum 50% scale)
4. Center the tree in the canvas

---

## Tips for Teaching with This Tool

### For Beginners

1. Start with step-by-step mode
2. Run just 5-10 iterations to keep it simple
3. Focus on one phase at a time
4. Use a projector or large screen
5. Pause to discuss what's happening

### For Advanced Users

1. Run 60-100 iterations to see convergence
2. Compare heuristic vs random rollouts
3. Try different exploration constants (would require code modification)
4. Analyze how tree structure relates to game strategy
5. Experiment with AI vs AI using MCTS for both players

### Discussion Points

- Why does MCTS need randomness?
- How does the UCB formula balance exploration and exploitation?
- What would happen with too much exploration? Too little?
- How would MCTS perform on more complex games?
- What are the limitations of MCTS?

---

## Extending the Visualizer

Want to modify the code? Here are the main components:

### Game Logic (`SimplePairGame` class)
- Implements the 4-position pair game
- Easy to replace with your own game (e.g., Tic-Tac-Toe)
- Must implement: `getAvailableMoves()`, `makeMove()`, `isTerminal()`, `getWinner()`

### MCTS Logic (`MCTSNode` class)
- Implements the four MCTS phases
- `bestChild()`: Uses UCB1 for selection
- `expand()`: Adds new child nodes
- `rollout()`: Runs simulations
- Backpropagation is in the main loop

### Visualization (`drawTree` function)
- Recursive tree drawing
- Modify colors, sizes, or layout here
- Add new visual indicators

### UI (React components)
- Controls panel
- Information displays
- Activity log

---

## Troubleshooting

### Tree is too small
- The minimum scale is set to 50%
- Very large trees will shrink but stay readable
- Consider reducing iterations for better visibility

### Nodes overlap
- This shouldn't happen with the current algorithm
- If it does, try adjusting the spacing constants in the code
- Check that `calculateTreeBounds` matches `drawTree`

### Animation is too fast/slow
- Use the Speed slider (100-2000ms)
- In step-by-step mode, you control the pace
- Consider screen recording for presentations

---

**[← Back to Main Page](../README.md)**

---

Questions or suggestions? Please [open an issue](https://github.com/CL-BZH/MCTS-Visualizer/issues) on GitHub!
