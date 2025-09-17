import sys
import os
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, project_root)

import unittest
from empy.puzzle import PuzzleSquare

class TestPuzzle(unittest.TestCase):
    def test_square_topology(self):
        # The topology is a static method, so we can call it directly
        topology = PuzzleSquare.generate_topology(size=3)
        
        # Test a corner piece (pos 0) - should have 2 neighbors
        self.assertEqual(len(topology[0]), 2)
        neighbors_of_0 = {n.neighbor_pos for n in topology[0]}
        self.assertEqual(neighbors_of_0, {1, 3}) # Neighbor right is 1, neighbor below is 3

        # Test a center piece (pos 4) - should have 4 neighbors
        self.assertEqual(len(topology[4]), 4)
        neighbors_of_4 = {n.neighbor_pos for n in topology[4]}
        self.assertEqual(neighbors_of_4, {1, 3, 5, 7}) # Neighbors are above, left, right, below

    def test_square_topology(self):
        # TODO:
        pass

    def test_square_topology(self):
        # TODO:
        pass

