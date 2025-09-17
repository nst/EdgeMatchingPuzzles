import sys
import os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

import unittest
from empy.puzzle import Puzzle, PuzzleSquare, PuzzleTriangle, PuzzleHex
from empy.puzzle import TRIANGLE_PUZZLE_9, SQUARE_PUZZLE_9, SQUARE_PUZZLE_16, HEXAGON_PUZZLE_OK
from empy.solver import Solver

class TestPuzzleSolver(unittest.TestCase):
    """Unit tests for puzzle creation and solving logic."""

    def test_triangle_puzzle_9(self):
        """Tests the 9-piece triangle puzzle."""
        puzzle = Puzzle.from_strings(TRIANGLE_PUZZLE_9)
        self.assertIsInstance(puzzle, PuzzleTriangle)
        self.assertEqual(puzzle.size(), 3)
        self.assertEqual(puzzle.shape, 3)
        
        solutions = Solver(puzzle).solve(max_solutions=999)
        self.assertEqual(len(solutions), 12)
        
        # Check the first solution found
        solution_str = solutions[0].solution_string()
        self.assertEqual(solution_str, "D0,H0,C1,I0,G0,E2,B2,A0,F0")

    def test_square_puzzle_9(self):
        """Tests the 9-piece square puzzle."""
        puzzle = Puzzle.from_strings(SQUARE_PUZZLE_9)
        self.assertIsInstance(puzzle, PuzzleSquare)
        self.assertEqual(puzzle.size(), 3)
        
        solutions = Solver(puzzle).solve(max_solutions=999)
        self.assertEqual(len(solutions), 8)
        
        solution_str = solutions[0].solution_string()
        self.assertEqual(solution_str, "A0,H0,B2,G3,E1,F3,C1,D0,I2")

    def test_square_puzzle_16(self):
        """Tests the 16-piece square puzzle."""
        puzzle = Puzzle.from_strings(SQUARE_PUZZLE_16)
        self.assertIsInstance(puzzle, PuzzleSquare)
        self.assertEqual(puzzle.size(), 4)

        solutions = Solver(puzzle).solve(max_solutions=1)
        self.assertEqual(len(solutions), 1)
        
        solution_str = solutions[0].solution_string()
        self.assertEqual(solution_str, "A0,B0,C0,D0,E0,F0,G0,H0,I0,J0,K0,L0,M0,N0,O0,P0")

    def test_hex_puzzle_7(self):
        """Tests the 7-piece hexagonal puzzle."""
        puzzle = Puzzle.from_strings(HEXAGON_PUZZLE_OK)
        self.assertIsInstance(puzzle, PuzzleHex)
        
        solutions = Solver(puzzle).solve(max_solutions=999)
        self.assertGreater(len(solutions), 0, "Hexagonal puzzle should have solutions.")
        
        known_solution_str = "E3,D1,C2,B3,A0,F0,G4"
        solution_strings = [s.solution_string() for s in solutions]
        self.assertIn(known_solution_str, solution_strings)

    def test_puzzle_reconstruction_from_solution(self):
        """Tests that a puzzle can be reconstructed from its solution string."""
        solution_str = "D0,H0,C1,I0,G0,E2,B2,A0,F0"
        puzzle = Puzzle.from_strings(TRIANGLE_PUZZLE_9, solution_str)
        
        # The reconstructed puzzle's pieces should be in the specified order.
        self.assertEqual(puzzle.pieces[0].name, "D")
        self.assertEqual(puzzle.rotations[0], 0)
        self.assertEqual(puzzle.pieces[8].name, "F")
        self.assertEqual(puzzle.rotations[8], 0)
        
        # The puzzle's own solution string should match the input.
        self.assertEqual(puzzle.solution_string(), solution_str)
