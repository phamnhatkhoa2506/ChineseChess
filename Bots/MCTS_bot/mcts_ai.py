from Bots.engine.engine import Engine
from Bots.MCTS_bot.msts_state import MCTSState

from commons import copy_board

class MCTSEngine(Engine):
    def __init__(self, N: int) -> None:
        super(MCTSEngine, self).__init__()

        self.N_SIMULATION = N

    def move(self, board: any) -> None:
        root = MCTSState(board, None)
        
        i_simulation = 1
        while i_simulation <= self.N_SIMULATION:
            i_simulation += 1
            selected_state = self.select(root)
            simulated_state = self.simulate(root, selected_state)
            if simulated_state: self.back_propagate(simulated_state)

        child_selected = self.pick_max_ucb_child(root)
        move = child_selected.parent_move

        root.board.execute_move(*move)
    
    def select(self, mcts_state: MCTSState) -> MCTSState:
        if mcts_state.parent and mcts_state.visits == 0:
            mcts_state.visits = 1
            return mcts_state
        
        if not mcts_state.children: mcts_state.generate_children()

        unvisited = [child for child in mcts_state.children if child.visits == 0]
        if unvisited: return unvisited[0]

        selected = self.pick_max_ucb_child(mcts_state)
        if selected: return self.select(selected)

        return mcts_state

    def pick_max_ucb_child(self, mcts_state: MCTSState) -> MCTSState:
        selected = None
        max_value = float("-inf")
        for child in mcts_state.children:
            val = child.ucb_value
            if val > max_value:
                max_value = val
                selected = child

        return selected

    def simulate(self, root_state: MCTSState, selected: MCTSState) -> MCTSState:
        piece, move = self._greedy_move(selected.board)
        new_board = copy_board(selected.board)
        new_board.cur_piece = piece
        new_board.execute_move(*move)
        mcts_new_state = MCTSState(new_board, move)
        mcts_new_state.visits += 1
        mcts_new_state.set_parent(selected)
        mcts_new_state.sum_score += self._get_value_of_the_state(mcts_new_state.board) * root_state.board.turn

        return mcts_new_state

    def back_propagate(self, simulated_state: MCTSState) -> None:
        temp = simulated_state
        added_score = simulated_state.sum_score
        while temp.parent:
            temp.parent.visits += 1
            temp.parent.sum_score += added_score
            temp = temp.parent
        