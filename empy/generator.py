import random
from collections import Counter
from typing import List, Optional, Tuple

from .puzzle import MOTIF_COLOR_MAP, Piece, Puzzle, Neighbor, PuzzleSquare, PuzzleTriangle, PuzzleHex
from .solver import Solver

class Generator:
    
    def __init__(self, size: int, shape: int, num_colors: int, seed: int = 0):
        random.seed(seed)
        self.shape = shape
        self.size = size

        self.puzzle_class = {
            3: PuzzleTriangle,
            4: PuzzleSquare,
            6: PuzzleHex,
        }.get(shape)
        
        if not self.puzzle_class:
            raise ValueError(f"Unsupported puzzle shape for generator: {self.shape}")
        
        self.topology = self.puzzle_class.generate_topology(size)

        if self.shape == 6:
            self.num_pieces = 7
        else:
            self.num_pieces = size * size
        
        self.color_chars = list(MOTIF_COLOR_MAP.keys())
        
        if num_colors > len(self.color_chars):
            raise ValueError(f"Requested {num_colors} colors, but only {len(self.color_chars)} are defined in MOTIF_COLOR_MAP.")

        self.num_colors = num_colors
        
    def _generate_solved_pieces(self) -> Puzzle:
        
        colors_to_use = self.color_chars[:self.num_colors]
        pieces_in_solution_order: List[Piece] = []
        
        puzzle_class = {
            3: PuzzleTriangle,
            4: PuzzleSquare,
            6: PuzzleHex,
        }.get(self.shape)
        
        if not puzzle_class:
            raise ValueError(f"Cannot generate pieces for shape: {self.shape}")

        for i in range(self.num_pieces):
            side_chars = [''] * self.shape
            
            for t in self.topology.get(i, []):
                if t.neighbor_pos < i:
                    n = pieces_in_solution_order[t.neighbor_pos]
                    if n:
                        side_chars[t.my_side] = n.sides[t.neighbor_side].swapcase()

            # fill remaining unmatched sides randomly
            for j in range(self.shape):
                if side_chars[j] == '':
                    char = random.choice(colors_to_use)
                    side_chars[j] = random.choice([char.upper(), char.lower()])
            
            name = f"{chr(ord('A')+i)}"
            sides = "".join(side_chars)
            piece = Piece(name, sides)
            pieces_in_solution_order.append(piece)
            
        return puzzle_class(pieces_in_solution_order, [0]*len(pieces_in_solution_order))
    
    def _is_promising_heuristic(self, puzzle: Puzzle) -> bool:
        
        pieces_only = [p for p in puzzle.pieces if p]
        counts = Counter(side.upper() for p in pieces_only for side in p.sides)
        threshold = self.num_pieces * self.shape // self.num_colors
        
        if any(count > threshold for count in counts.values()):
            return False
            
        return True

    def generate_puzzle(
        self,
        max_solutions: int = 1,
        max_attempts: int = 1000,
        verbose: bool = True
    ) -> Tuple[Optional[Puzzle], int]:
        """
        Generates a puzzle that has at most `max_solutions` solutions.
        max_solutions=-1 returns the 1st puzzle found.
        """
        if verbose:
            print(f"    searching for a puzzle with 1 to {max_solutions} solution(s)...")
        
        if max_attempts == -1:
            print("-- max_attempts == -1 -> keep 1 puzzle")
            puzzle = self._generate_solved_pieces()
            return puzzle, -1
        
        for attempt in range(max_attempts):
            puzzle = self._generate_solved_pieces()

            if not self._is_promising_heuristic(puzzle):
                continue
            
            solver = Solver(puzzle)
            solution_count = len(solver.solve(max_solutions=max_solutions + 1))
            
            if 1 <= solution_count <= max_solutions:
                if verbose:
                    print(f"    found valid puzzle, attempt {attempt + 1}.")
                return puzzle, solution_count

            if verbose and (attempt + 1) % 500 == 0:
                print(f"    attempt {attempt + 1}/{max_attempts}...")
        
        if verbose:
            print(f"    failed to find puzzle with max_solutions count {max_solutions} in {max_attempts} attempts.")
        return None, 0

def shuffle_and_rotate_pieces(puzzle: Puzzle, seed: int = 0) -> Puzzle:
    """
    Prepare a puzzle for a human player.
    """
    random.seed(seed)
    random.shuffle(puzzle.pieces)

    final_pieces: List[Piece] = []
    for i,piece in enumerate(puzzle.pieces):
        new_name = chr(ord('A') + i)
        rotation = random.randint(0, puzzle.shape - 1)
        rotated_sides = piece.sides[-rotation:] + piece.sides[:-rotation]
        final_piece = Piece(name=new_name, sides=rotated_sides)
        final_pieces.append(final_piece)
    
    return type(puzzle)(final_pieces, [0]*len(final_pieces))