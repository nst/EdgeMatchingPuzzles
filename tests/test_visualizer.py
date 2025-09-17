import sys
import os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

import hashlib
import tempfile
import shutil
import unittest

from empy.puzzle import Puzzle, PuzzleSquare, PuzzleTriangle, PuzzleHex
from empy.visualizer import Visualizer, VisualizerSquare, VisualizerTriangle, VisualizerHex
from empy.puzzle import SQUARE_PUZZLE_9

def get_file_hash(filepath):
    """Calculates the SHA256 hash of a file."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

class TestVisualizerRendering(unittest.TestCase):
    """Integration tests that verify the visual output."""

    def setUp(self):
        """Create a temporary directory for test outputs."""
        pass
        #self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        """Remove the temporary directory after the test."""
        pass
        #shutil.rmtree(self.test_dir)

    def test_square_puzzle_render(self):
        """Tests the rendered output of a 3x3 square puzzle via hashing."""

        puzzle = Puzzle.from_strings(SQUARE_PUZZLE_9, "A0,H0,B2,G3,E1,F3,C1,D0,I2")
        
        filename = "test_square_render.png"
        visualizer = Visualizer.create(puzzle)
        visualizer.save(filename)

        filepath = f"assets/{filename}"
        rendered_hash = get_file_hash(filepath)

        golden_hash = "19c074cffa552db31936b6284c0e840929f55755260a3ed52af13903b6904f81"
        
        self.assertEqual(rendered_hash, golden_hash)
