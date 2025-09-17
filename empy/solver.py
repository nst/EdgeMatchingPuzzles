from typing import Callable, Dict, List, Optional, Tuple

from .puzzle import Piece, Puzzle, Topology, Neighbor

class Solver:
    
    def __init__(self, puzzle: Puzzle, callback: Optional[Callable[[Puzzle], None]] = None):

        self.puzzle = puzzle
        self.size = puzzle.size()
        self.shape = puzzle.shape
        self.topology: Topology = puzzle.generate_topology(puzzle.size())
        self.number_of_trials = 0
        self.callback = callback
        
    def _piece_fits(self, piece: Piece, position: int, pieces, rotations, r: int) -> bool:

        for connection in self.topology.get(position, []):
            n = pieces[connection.neighbor_pos]
            if not n:
                continue

            n_rot = rotations[connection.neighbor_pos]

            my_char = piece.sides[(connection.my_side + r) % self.shape]
            neighbor_char = n.sides[(connection.neighbor_side + n_rot) % self.shape]

            if my_char.swapcase() != neighbor_char:
                return False

        return True
            
    def _solve_recursive(self,
                         board_idx: int,
                         pieces: List[Piece],
                         rotations: List[int],
                         used: List[bool],
                         solutions: List[Puzzle],
                         max_solutions: int) -> None:

        if len(solutions) >= max_solutions:
            return
                
        if board_idx == len(self.puzzle.pieces):
            sol = type(self.puzzle)(pieces[:], rotations[:])
            solutions.append(sol)
            return
        
        position = board_idx
        
        for i in range(len(self.puzzle.pieces)):
            if used[i]:
                continue
            
            current_piece = self.puzzle.pieces[i]
            
            for r in range(len(current_piece.sides)):
                    
                self.number_of_trials += 1
                                
                if self._piece_fits(current_piece, position, pieces, rotations, r):
                    pieces[position] = current_piece
                    rotations[position] = r
                    used[i] = True
                    
                    if self.callback is not None:
                        new_puzzle = type(self.puzzle)(pieces[:], rotations[:])
                        self.callback(new_puzzle)
                        
                    self._solve_recursive(board_idx + 1, pieces, rotations, used, solutions, max_solutions)
                    
                    pieces[position] = None
                    rotations[position] = None
                    used[i] = False
            
            if len(solutions) >= max_solutions:
                break
    
    def solve(self, max_solutions: int = 1) -> List[Puzzle]:

        solutions: List[Puzzle] = []
        pieces    = [None ] * len(self.puzzle.pieces)
        rotations = [None ] * len(self.puzzle.pieces)
        used      = [False] * len(self.puzzle.pieces)
        self.number_of_trials = 0
        
        self._solve_recursive(0, pieces, rotations, used, solutions, max_solutions)

        return solutions
