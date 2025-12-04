import math
import random
import copy
from dataclasses import dataclass
from typing import Callable, Optional

# --- Game Logic Implementation: A simple 4-box game ---
# Rules: 2 players, A wins by marking 2 adjacent boxes (0,1 or 1,2 or 2,3) first.

class SimplePairGame:
    def __init__(self, board=None, current_player=1):
        # Guarantee a new list is always used, making the class immutable
        if board is None:
            self.board = (0, 0, 0, 0) # 0: empty, 1: Player 1, 2: Player 2
        else:
            self.board = tuple(board)
        self.current_player = current_player
        self.winning_pairs = [(0, 1), (1, 2), (2, 3)]

    def get_available_moves(self):
        return [i for i, x in enumerate(self.board) if x == 0]

    def make_move(self, move):
        new_board = list(self.board)
        new_board[move] = self.current_player
        next_player = 1 if self.current_player == 2 else 2
        return SimplePairGame(new_board, next_player)

    def is_terminal(self):
        for p1, p2 in self.winning_pairs:
            if self.board[p1] == self.board[p2] and self.board[p2] != 0:
                return True
        if not self.get_available_moves():
            return True
        return False

    def get_winner(self):
        for p1, p2 in self.winning_pairs:
            if self.board[p1] == self.board[p2] != 0:
                return self.board[p1]
        return None

    def __str__(self):
        return f"{self.board}"

# --- MCTS Node Implementation with Tracing features ---

class MCTSNode:
    def __init__(self, state: tuple, parent=None, action=None, root_player=None):
        self.state = state
        self.parent = parent
        self.action = action
        self.children = []
        self._number_of_visits = 0
        self._results = 0
        self._unvisited_moves = state.get_available_moves()
        self.trace_info = "" # Used for temporary tracing storage

        # Store the perspective player (the player we're optimizing for)
        if root_player is not None:
            self.root_player = root_player
        elif parent is not None:
            self.root_player = parent.root_player
        else:
            self.root_player = state.current_player

    def expand(self):
        move = self._unvisited_moves.pop()
        next_state = self.state.make_move(move)
        child_node = MCTSNode(next_state, parent=self, action=move, root_player=self.root_player)
        self.children.append(child_node)
        print(f"child node: {child_node}")
        return child_node

    def rollout(self):
        current_rollout_state = copy.deepcopy(self.state)
        depth = 0
        move_by_player = []

        while not current_rollout_state.is_terminal():
            possible_moves = current_rollout_state.get_available_moves()
            player = current_rollout_state.current_player
            move = random.choice(possible_moves)
            move_by_player.append((f"P{player}", f"Idx {move}"))
            current_rollout_state = current_rollout_state.make_move(move)
            depth += 1

        winner = current_rollout_state.get_winner()
        # Always evaluate from the root player's perspective
        result = 1.0 if winner == self.root_player else (0.5 if winner is None else 0.0)
        self.trace_info = f"Rolled out {depth} moves ({move_by_player})."  \
            f"Result: {current_rollout_state} => {result} for root player "  \
            f"{self.root_player}\n\t->Backprop:"
        return result


    def heuristic_rollout(self):
        """Use heuristic perfect play for this specific game"""

        def find_winning_move(state):
            """Find a move that wins immediately"""
            player = state.current_player
            for move in state.get_available_moves():
                # Check if this move completes a winning pair
                for pair in state.winning_pairs:
                    if move in pair:
                        other_pos = pair[0] if pair[1] == move else pair[1]
                        if state.board[other_pos] == player:
                            return move
            return None

        def find_blocking_move(state):
            """Find a move that blocks opponent from winning next turn"""
            opponent = 3 - state.current_player  # 1->2, 2->1
            for move in state.get_available_moves():
                # Check if this move blocks an opponent winning pair
                for pair in state.winning_pairs:
                    if move in pair:
                        other_pos = pair[0] if pair[1] == move else pair[1]
                        if state.board[other_pos] == opponent:
                            return move
            return None

        def find_double_threat_move(state):
            """Find moves that create 2 winning threats (moves 1 or 2 in empty board)"""
            player = state.current_player
            for move in state.get_available_moves():
                # Simulate making this move
                new_board = list(state.board)
                new_board[move] = player
                # Count how many winning pairs this move creates
                threats = 0
                for pair in state.winning_pairs:
                    if move in pair:
                        other_pos = pair[0] if pair[1] == move else pair[1]
                    if new_board[other_pos] == 0:  # Other spot is empty
                        # Check if we would complete this pair if we had another turn
                        threats += 1
                if threats >= 2:
                    return move
            return None

        current_rollout_state = copy.deepcopy(self.state)
        depth = 0
        move_by_player = []


        while not current_rollout_state.is_terminal():
            possible_moves = current_rollout_state.get_available_moves()
            player = current_rollout_state.current_player

            # 1. Winning move check
            winning_move = find_winning_move(current_rollout_state)
            if winning_move is not None:
                move_by_player.append((f"P{player}", f"Idx {winning_move}"))
                current_rollout_state = current_rollout_state.make_move(winning_move)
                depth += 1
                continue

            # 2. Block opponent win check
            blocking_move = find_blocking_move(current_rollout_state)
            if blocking_move is not None:
                move_by_player.append((f"P{player}", f"Idx {blocking_move}"))
                current_rollout_state = current_rollout_state.make_move(blocking_move)
                depth += 1
                continue

            # 3. Create double threat (the key insight!)
            double_threat_move = find_double_threat_move(current_rollout_state)
            if double_threat_move is not None:
                move_by_player.append((f"P{player}", f"Idx {double_threat_move}"))
                current_rollout_state = current_rollout_state.make_move(double_threat_move)
                depth += 1
                continue

            # 4. Default to random
            move = random.choice(moves)
            move_by_player.append((f"P{player}", f"Idx {move}"))
            current_rollout_state = current_rollout_state.make_move(move)
            depth += 1

        winner = current_rollout_state.get_winner()
        result = 1.0 if winner == self.root_player else (0.5 if winner is None else 0.0)
        self.trace_info = f"Rolled out {depth} moves ({move_by_player})."  \
            f"Result: {current_rollout_state} => {result} for root player "  \
            f"{self.root_player}\n\t->Backprop:"
        return result


    def backpropagate(self, result, up=0):
        if self.parent:
            up += 1
            v = self._number_of_visits
            r = self._results
            print("\t"+ '-'*up +">" + f"N(A:{self.action}, B:{self.state.board},  "
                  f"Next_P:{self.state.current_player}) "
                  f"visits={v}->{v + 1}, "
                  f"wins_P1={r:.1f}->{r + result:.1f}")
            self._number_of_visits += 1
            self._results += result
            # Go up
            self.parent.backpropagate(1.0 - result, up)
        else:
            # Root of the tree: only increase the number of iterations
            N = self._number_of_visits
            self._number_of_visits += 1
            print(f"Total number of visits: {N} -> {N+1}")

    def is_fully_expanded(self):
        return not self._unvisited_moves

    def is_terminal(self):
        return self.state.is_terminal()

    def best_child(self, c_param=1.4):
        # Handle unvisited children to avoid division by zero
        choices_weights = []
        for child in self.children:
            if child._number_of_visits == 0:
                # Give unvisited nodes a high weight to encourage exploration
                choices_weights.append(float('inf'))
            else:
                exploitation = child._results / child._number_of_visits
                exploration = c_param * math.sqrt((2 * math.log(self._number_of_visits) /
                                                   child._number_of_visits))
                choices_weights.append(exploitation + exploration)

        return self.children[choices_weights.index(max(choices_weights))]

    def __repr__(self):
        # Print action, visits, wins, player, and root perspective
        return f"Node(S: {self.state}, A: {self.action}, V: {self._number_of_visits}, "\
            f"W: {self._results:.1f}, Next_P: {self.state.current_player}, Root: "\
            f"P{self.root_player})"


@dataclass
class MCTSConfig:
    iterations: int = 50
    rollout_function: Callable = MCTSNode.rollout
    c_param: float = 1.4
    verbose: bool = True

# Default configurations
RANDOM_ROLLOUT_CONFIG = MCTSConfig(iterations=30, rollout_function=None)
HEURISTIC_ROLLOUT_CONFIG = MCTSConfig(iterations=30, rollout_function=MCTSNode.heuristic_rollout)


# --- MCTS Search Function  ---

def get_mcts_move_traced(root_state, config: MCTSConfig = None):

    if config is None:
        config = MCTSConfig()  # Default config

    root = MCTSNode(root_state)

    rollout_function = config.rollout_function

    if config.verbose:
        rollout_name = rollout_function.__name__ if hasattr(rollout_function, '__name__')\
        else "custom"
        print(f"\n--- MCTS Thinking for Player {root_state.current_player} (Iterations:"
              f"{config.iterations}, Rollout: {rollout_name}) ---")

    # Reset trace info
    def reset_trace_info(node):
        node.trace_info = ""
        for child in node.children:
            reset_trace_info(child)
            reset_trace_info(root)

    for i in range(1, config.iterations + 1):
        #reset_trace_info(root)
        node = root
        print(f"-----------------------------------------------------------------------")
        print(f"Root: {node}")

        offset = 1

        # 1. Selection
        while not node.is_terminal() and node.is_fully_expanded():
            print("|" + "_"*offset, end=' ')
            node = node.best_child()
            print(f"{node}", end="\n")
            offset += 1

        # 2. Expansion
        if not node.is_terminal():
            if node == root:
                print(f"Expand from root {node}\n\t=>\t", end="")
            else:
                print(f"Expand from node {node}\n\t=>\t", end="")
            node = node.expand()
            print(f"child node: {node}")

        else:
            print(f"Terminal node {node}")

        # 3. Simulation
        result = rollout_function(node)

        print(f"Iteration {i}:\nRolled out from state\t{node.state}\t"
              f"->{node.trace_info.strip()}")

        # 4. Backpropagation
        node.backpropagate(result)



    print("\n--- Final Root Children Statistics (Moves Available Now): ---")
    for child in root.children:
        win_rate = (child._results / child._number_of_visits) * 100 if child._number_of_visits > 0 else 0
        print(f"Move {child.action} | Visits: {child._number_of_visits} | Wins: {child._results:.1f} | Rate: {win_rate:.1f}%")

    best_move_node = root.best_child(c_param=0)
    return best_move_node.action

# --- Player 2: Random Agent Function ---

def get_random_move(state):
    available = state.get_available_moves()
    if available:
        return random.choice(available)
    return None

# --- Main Game Loop ---

def play_game_mcts_vs_random():
    #current_state = SimplePairGame(board=(0, 0, 0, 0), current_player=1)
    current_state = SimplePairGame()
    turn = 0
    print("--- Game Start: Player 1 (MCTS) vs Player 2 (Random) ---")

    while not current_state.is_terminal():
        turn += 1
        print(f"\n=====================================================")
        print(f"Turn {turn} | Board: {current_state} | Player {current_state.current_player}'s move")
        print(f"=====================================================")

        if current_state.current_player == 1:
            # Player 1 uses MCTS with tracing
            move = get_mcts_move_traced(current_state)
            print(f"\nPlayer 1 (MCTS) chose move: {move}")
        else:
            # Player 2 uses Random Agent
            move = get_random_move(current_state)
            #move = get_mcts_move_traced(current_state)  # Instead of random
            print(f"Player 2 (Random) chose move: {move}")
            #print(f"\nPlayer 2 (MCTS) chose move: {move}")

        if move is not None:
            current_state = current_state.make_move(move)
        else:
            break

    print(f"\n--- Game Over in {turn} turns ---")
    print(f"Final Board State: {current_state}")
    winner = current_state.get_winner()
    if winner:
        print(f"🎉 Player {winner} wins! 🎉")
    else:
        print("It's a Draw.")

if __name__ == '__main__':
    play_game_mcts_vs_random()
