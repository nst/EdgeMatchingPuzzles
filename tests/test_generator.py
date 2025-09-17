import sys
import os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

import unittest
from empy.generator import Generator
from empy.solver import Solver

class TestGenerator(unittest.TestCase):
    """Unit tests for the puzzle generator."""

    def test_square_puzzle_generation_3x3_3_colors(self):
        """Tests deterministic generation for a 3x3 square puzzle, 3 colors."""

        generator = Generator(size=3, shape=4, num_colors=3, seed=0)
        puzzle, n = generator.generate_puzzle(max_solutions=6, max_attempts=10000)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle with seed=0.")
        expected_puzzle = "A-YYbr,B-BYRy,C-yBry,D-Byrr,E-rRbY,F-RBBr,G-RBrr,H-BYBb,I-bYyy"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_square_puzzle_generation_3x3_4_colors(self):
        """Tests deterministic generation for a 3x3 square puzzle, 4 colors."""

        generator = Generator(size=3, shape=4, num_colors=4, seed=0)
        puzzle, n = generator.generate_puzzle(max_solutions=10, max_attempts=10000)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle with seed=0.")
        expected_puzzle = "A-YyUB,B-uRBY,C-UrUr,D-uRBr,E-bryr,F-uYYR,G-bBBu,H-Yurb,I-yYBU"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_triangle_puzzle_generation_3x3(self):
        """Tests deterministic generation for a 3x3 triangle puzzle."""

        puzzle, n = Generator(size=3, shape=3, num_colors=3, seed=42).generate_puzzle(max_solutions=250, max_attempts=10000)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle")
        expected_puzzle = "A-YYr,B-bbB,C-Byy,D-BrY,E-brY,F-BBR,G-RYr,H-rRy,I-BrY"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_square_puzzle_generation_4x4(self):
        """Tests deterministic generation for a 4x4 square puzzle."""

        generator = Generator(size=4, shape=4, num_colors=3, seed=0)
        puzzle, n = generator.generate_puzzle(max_solutions=50, max_attempts=-1)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle")
        expected_puzzle = "A-rbyr,B-rYYB,C-RbYy,D-RYyB,E-YRrR,F-yyrr,G-yBbY,H-YYyb,I-RRyY,J-RBBr,K-ByBb,L-YrbY,M-YyYy,N-bYyY,O-bRyy,P-BRRr"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

if __name__ == '__main__':
    unittest.main()
