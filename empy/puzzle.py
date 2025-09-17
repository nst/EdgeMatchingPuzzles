import math
import re
from abc import ABC, abstractmethod
from collections import namedtuple
from typing import Dict, List

Piece = namedtuple('Piece', ['name', 'sides'])
Neighbor = namedtuple('Neighbor', ['my_side', 'neighbor_pos', 'neighbor_side'])
Topology = Dict[int, List[Neighbor]]

MOTIF_COLOR_MAP = {
    'R': (0.9, 0.3, 0.3), 'G': (0.3, 0.9, 0.3), 'B': (0.3, 0.3, 0.8),
    'Y': (0.9, 0.9, 0.3), 'P': (0.8, 0.3, 0.8), 'K': (0.1, 0.1, 0.1), 
    '1': (0.3, 0.9, 0.3), '2': (0.3, 0.3, 0.9), '3': (0.9, 0.9, 0.3),
    '4': (0.5, 0.2, 0.8), '5': (0.9, 0.5, 0.1), '6': (0.9, 0.3, 0.3),
}

TRIANGLE_PUZZLE_9 = "A-Ryk,B-yRr,C-KyY,D-ryK,E-rrK,F-KrK,G-kKr,H-YRr,I-rYk"
SQUARE_PUZZLE_9   = "A-grBP,B-pBPg,C-bgBR,D-pGRb,E-RpgP,F-brGP,G-rGRb,H-gbPR,I-pgRP"
SQUARE_PUZZLE_16  = "A-RYYg,B-rbgy,C-brRB,D-RBGR,E-ybgy,F-GByB,G-rYgb,H-gbRy,I-GRRY,J-YyGr,K-GbYY,L-rBgB,M-rbby,N-gGrB,O-yRgg,P-GByr"
HEXAGON_PUZZLE_OK = "A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241"

class Puzzle(ABC):

    shape: int
    
    def __init__(self, pieces: List[Piece], rotations: List[int]):
        self.pieces = pieces
        self.rotations = rotations
    
    @abstractmethod
    def size(self) -> int:
        pass

    @abstractmethod
    def generate_topology(self) -> Topology:
        pass

    @classmethod
    def from_strings(cls, puzzle_string: str, solution_string: str = None):

        if not puzzle_string:
            raise ValueError("Puzzle string cannot be empty.")
            
        base_pieces_list = [Piece(*(s.split('-'))) for s in puzzle_string.split(',')]
        
        num_sides = len(base_pieces_list[0].sides)
        
        puzzle_class = {
            3: PuzzleTriangle,
            4: PuzzleSquare,
            6: PuzzleHex,
        }.get(num_sides)


        if puzzle_class is None:
            raise ValueError(f"Unsupported puzzle shape with {num_sides} sides.")

        if not solution_string:
            return puzzle_class(base_pieces_list, [0] * len(base_pieces_list))
        
        # if solution_string, reorder and rotate pieces accordingly
        
        pieces_in_solution_order = []
        rotations_in_solution_order = []
        base_pieces_map = {p.name: p for p in base_pieces_list}
        
        for part in solution_string.split(','):
            match = re.match(r'^([A-Z]+)(\d+)$', part)
            if not match:
                raise ValueError(f"Invalid solution part format: '{part}'")
            
            base_name, rotation_str = match.groups()
            piece = base_pieces_map.get(base_name)
            if not piece:
                raise ValueError(f"Piece '{base_name}' from solution not found in puzzle.")
            
            pieces_in_solution_order.append(piece)
            rotations_in_solution_order.append(int(rotation_str))

        return puzzle_class(pieces_in_solution_order, rotations_in_solution_order)
    
    def solution_string(self) -> str:
        return ",".join(f"{p.name}{self.rotations[i]}" for i, p in enumerate(self.pieces))

    def puzzle_string(self) -> str:
        return ",".join(f"{p.name}-{p.sides}" for p in self.pieces)

class PuzzleSquare(Puzzle):
    
    shape = 4

    def size(self) -> int:
        return int(math.sqrt(len(self.pieces)))

    @staticmethod
    def generate_topology(size: int) -> Topology:
        topology: Topology = {}
        s = size
        for row in range(s):
            for col in range(s):
                piece_id = row * s + col
                if row > 0: # top neighbor
                    neighbor_id = (row - 1) * s + col
                    topology.setdefault(piece_id, []).append(Neighbor(0, neighbor_id, 2))
                    topology.setdefault(neighbor_id, []).append(Neighbor(2, piece_id, 0))
                if col < s - 1: # right neighbor
                    neighbor_id = row * s + (col + 1)
                    topology.setdefault(piece_id, []).append(Neighbor(1, neighbor_id, 3))
                    topology.setdefault(neighbor_id, []).append(Neighbor(3, piece_id, 1))
        return topology

class PuzzleTriangle(Puzzle):

    shape = 3

    def size(self) -> int:
        return int(math.sqrt(len(self.pieces)))

    @staticmethod
    def generate_topology(size: int) -> Topology:
        s = size
        if s <= 0: return {}
        
        coord_to_id = {coord: i for i, coord in enumerate((r, c) for r in range(s) for c in range(2 * r + 1))}
        topology: Topology = {}
        
        for r in range(s):
            for c in range(2 * r + 1):
                current_id = coord_to_id[(r, c)]
                is_pointing_up = (c % 2) == 0
                
                # right neighbor
                if (r, c + 1) in coord_to_id:
                    neighbor_id = coord_to_id[(r, c + 1)]
                    connector = 0 if is_pointing_up else 2
                    topology.setdefault(current_id,  []).append(Neighbor(connector, neighbor_id, connector))
                    topology.setdefault(neighbor_id, []).append(Neighbor(connector, current_id,  connector))

                # vertical neighbor
                if is_pointing_up and (r + 1, c + 1) in coord_to_id:
                    neighbor_id = coord_to_id[(r + 1, c + 1)]
                    topology.setdefault(current_id,  []).append(Neighbor(1, neighbor_id, 1))
                    topology.setdefault(neighbor_id, []).append(Neighbor(1, current_id,  1))
        return topology

class PuzzleHex(Puzzle):

    shape = 6

    def size(self) -> int:
        return 0 # not applicable

    @staticmethod
    def generate_topology(size: int) -> Topology:
        topology: Topology = {}
        center_id = 0

        # connections between center (0) and outer pieces (1-6)
        for i in range(6):
            outer_id = i + 1
            center_side, outer_side = i, (i + 3) % 6
            topology.setdefault(center_id, []).append(Neighbor(center_side, outer_id, outer_side))
            topology.setdefault(outer_id,  []).append(Neighbor(outer_side, center_id, center_side))

        # connections between adjacent outer pieces
        for i in range(6):
            p1_id = i + 1
            p2_id = (i + 1) % 6 + 1
            p1_side, p2_side = (i + 2) % 6, (i + 5) % 6
            topology.setdefault(p1_id, []).append(Neighbor(p1_side, p2_id, p2_side))
            topology.setdefault(p2_id, []).append(Neighbor(p2_side, p1_id, p1_side))
        
        return topology
