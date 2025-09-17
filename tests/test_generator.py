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
        expected_puzzle = "A-BBrg,B-RBGb,C-bRgb,D-Rbgg,E-gGrB,F-GRRg,G-GRgg,H-RBRr,I-rBbb"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_square_puzzle_generation_3x3_4_colors(self):
        """Tests deterministic generation for a 3x3 square puzzle, 4 colors."""

        generator = Generator(size=3, shape=4, num_colors=4, seed=0)
        puzzle, n = generator.generate_puzzle(max_solutions=10, max_attempts=10000)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle with seed=0.")
        expected_puzzle = "A-BbYR,B-yGRB,C-YgYg,D-yGRg,E-rgbg,F-yBBG,G-rRRy,H-Bygr,I-bBRY"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_triangle_puzzle_generation_3x3(self):
        """Tests deterministic generation for a 3x3 triangle puzzle."""

        puzzle, n = Generator(size=3, shape=3, num_colors=3, seed=42).generate_puzzle(max_solutions=250, max_attempts=10000)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle")
        expected_puzzle = "A-BBg,B-rrR,C-Rbb,D-RgB,E-rgB,F-RRG,G-GBg,H-gGb,I-RgB"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

    def test_square_puzzle_generation_4x4(self):
        """Tests deterministic generation for a 4x4 square puzzle."""

        generator = Generator(size=4, shape=4, num_colors=3, seed=0)
        puzzle, n = generator.generate_puzzle(max_solutions=50, max_attempts=-1)
        self.assertIsNotNone(puzzle, "Generator failed to create a puzzle")
        expected_puzzle = "A-grbg,B-gBBR,C-GrBb,D-GBbR,E-BGgG,F-bbgg,G-bRrB,H-BBbr,I-GGbB,J-GRRg,K-RbRr,L-BgrB,M-BbBb,N-rBbB,O-rGbb,P-RGGg"
        self.assertEqual(expected_puzzle, puzzle.puzzle_string())

if __name__ == '__main__':
    unittest.main()
