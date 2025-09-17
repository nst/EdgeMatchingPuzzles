import os
import math
from abc import ABC, abstractmethod
from typing import List

import cairo
import imageio
import numpy as np

from .puzzle import Piece, Puzzle, PuzzleSquare, PuzzleTriangle, PuzzleHex, MOTIF_COLOR_MAP
from .solver import Solver

TILES_BKG_COLOR = (1, 1, 222 / 255.)

class Visualizer(ABC):
    """An abstract base class for puzzle visualization."""

    def __init__(self, puzzle: Puzzle, output_dir: str = 'assets'):
        self.puzzle = puzzle
        self.output_dir = output_dir
        self.width, self.height = self._get_canvas_size()
        self.layout_info = self._calculate_layout()
        self.default_color = (0.5, 0.5, 0.5)
        
        if self.output_dir:
            os.makedirs(self.output_dir, exist_ok=True)
    
    @staticmethod
    def create(puzzle: Puzzle, output_dir: str = 'assets') -> 'Visualizer':

        if isinstance(puzzle, PuzzleSquare):
            return VisualizerSquare(puzzle, output_dir=output_dir)
        if isinstance(puzzle, PuzzleTriangle):
            return VisualizerTriangle(puzzle, output_dir=output_dir)
        if isinstance(puzzle, PuzzleHex):
            return VisualizerHex(puzzle, output_dir=output_dir)
        raise TypeError(f"No visualizer available for puzzle type: {type(puzzle).__name__}")

    @abstractmethod
    def _get_canvas_size(self) -> (int, int):
        pass

    @abstractmethod
    def _calculate_layout(self) -> list:
        pass

    @abstractmethod
    def _draw_piece(self, c: cairo.Context, piece: Piece, rot: int, info: dict):
        pass

    def render_board(self, board: Puzzle, **kwargs) -> np.ndarray:

        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.width, self.height)
        c = cairo.Context(surface)
        c.set_source_rgb(1, 1, 1)
        c.paint()

        for i, (piece, rot) in enumerate(zip(board.pieces, board.rotations)):
            if not piece: continue
            info = self.layout_info[i]
            c.save()
            c.translate(info['cx'], info['cy'])
            self._draw_piece(c, piece, rot, info)
            c.restore()

        self._draw_info_overlay(c, **kwargs)

        buf = surface.get_data()
        image_array = np.ndarray(shape=(self.height, self.width, 4), dtype=np.uint8, buffer=buf)
        return image_array[:, :, [2, 1, 0, 3]]

    def save(self, filename: str):
        filepath = os.path.join(self.output_dir, filename)
        
        image_array = self.render_board(self.puzzle)
        imageio.imwrite(filepath, image_array)
        print(f"    -> {filepath}")
        
    def create_search_animation(self, output_filename: str) -> List[Puzzle]:

        filepath = os.path.join(self.output_dir, output_filename)
        
        frame_arrays: List[np.ndarray] = []
        solver = Solver(self.puzzle)
        total_pieces = len(self.puzzle.pieces)

        def capture_frame(board: Puzzle):
            image_array = self.render_board(
                board,
                frame_num=len(frame_arrays) + 1,
                current_depth=sum(1 for p in board.pieces if p is not None),
                total_pieces=total_pieces,
                total_trials=solver.number_of_trials
            )
            #if solver.number_of_trials > 8000:
            #    frame_arrays.append(image_array)

        solver.callback = capture_frame
        solutions = solver.solve(max_solutions=1)

        if solutions:
            final_frame = self.render_board(solutions[0], total_trials=solver.number_of_trials)
            frame_arrays.append(final_frame)

        if frame_arrays:
            if filepath.lower().endswith('.gif'):
                imageio.mimsave(filepath, frame_arrays, format='GIF', fps=10)
            else:
                imageio.mimsave(filepath, frame_arrays, fps=10, quality=8)
            print(f"    -> {filepath}")
        
        return solutions

    def _get_motif_color(self, char_value: str):
        if char_value.upper() not in MOTIF_COLOR_MAP:
            print("*** missing color for char:", char_value.upper())
        return MOTIF_COLOR_MAP.get(char_value.upper(), self.default_color)

    def _draw_label(self, c, text):
        c.set_source_rgb(0, 0, 0)
        c.select_font_face("Arial", cairo.FONT_SLANT_NORMAL)
        c.set_font_size(18)
        extents = c.text_extents(text)
        c.move_to(-extents.width / 2, extents.height / 2)
        c.show_text(text)

    def _draw_info_overlay(self, c: cairo.Context, frame_num=None, current_depth=None, total_pieces=None, total_trials=None, **kwargs):
        if all(arg is None for arg in [frame_num, current_depth, total_pieces, total_trials]):
            return
        
        text_margin_x, text_margin_y, line_height = 20, self.height - 20, 28
        c.set_source_rgb(0.2, 0.2, 0.2)
        c.select_font_face("Arial", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(24)
        
        current_y = text_margin_y
        if total_trials is not None:
            c.move_to(text_margin_x, current_y)
            c.show_text(f"Trials: {total_trials:,}")
            current_y -= line_height
        if frame_num is not None:
            c.move_to(text_margin_x, current_y)
            c.show_text(f"Frame: {frame_num}")
            current_y -= line_height

class VisualizerSquare(Visualizer):
    def _get_canvas_size(self) -> (int, int):
        size = self.puzzle.size()
        return 200 * (size + 1), 200 * (size + 1)

    def _calculate_layout(self) -> list:
        layout = []
        size = self.puzzle.size()
        width, margin = 200, 100
        for i in range(len(self.puzzle.pieces)):
            row, col = divmod(i, size)
            cx = col * width + width / 2 + margin
            cy = row * width + width / 2 + margin
            layout.append({'cx': cx, 'cy': cy, 'size': width})
        return layout

    def _draw_piece(self, c: cairo.Context, piece: Piece, rot: int, info: dict):
        size = info['size']
        half = size / 2
        c.save()
        c.set_source_rgb(*TILES_BKG_COLOR); c.rectangle(-half, -half, size, size); c.fill_preserve()
        c.set_source_rgb(0, 0, 0); c.set_line_width(2); c.stroke()
        c.rotate(-rot * math.pi / 2)
        for r_side in range(4):
            c.save()
            c.rotate(r_side * math.pi / 2)
            c.translate(0, -68)
            self._draw_motif(c, piece.sides[r_side], size * 0.16)
            c.restore()
        c.restore()
        self._draw_label(c, f"{piece.name}{rot}")

    def _draw_motif(self, c, char, size):
        c.set_source_rgb(*self._get_motif_color(char.upper()))
        if char.islower():
            c.rectangle(-size, -size, size * 2, size * 2)
        else:
            c.move_to(0, size)
            c.line_to(size, -size)
            c.line_to(-size, -size)
            c.close_path()
        c.fill_preserve()
        c.set_source_rgb(0, 0, 0)
        c.set_line_width(1)
        c.stroke()

class VisualizerTriangle(Visualizer):
    def _get_canvas_size(self) -> (int, int):
        size = self.puzzle.size()
        return 200 * (size + 1), 200 * (size + 1)

    def _calculate_layout(self) -> list:
        layout = []
        size = self.puzzle.size()
        positions_map = {i: (r, c, c % 2 != 0) for i, (r, c) in enumerate((r, c) for r in range(size) for c in range(2 * r + 1))}
        draw_size, half_width, row_height = 120, 120 * math.sqrt(3) / 2, 180
        base_x, base_y = self.width / 2, 180
        for i in range(len(self.puzzle.pieces)):
            r, c, pointing_down = positions_map[i]
            cx, cy = base_x + (c - r) * half_width, base_y + r * row_height
            if pointing_down: cy -= draw_size - base_y / 3
            layout.append({'cx': cx, 'cy': cy, 'size': draw_size, 'pointing_down': pointing_down})
        return layout

    def _draw_piece(self, c: cairo.Context, piece: Piece, rot: int, info: dict):
        size, pointing_down = info['size'], info['pointing_down']
        c.save()
        if pointing_down:
            c.rotate(math.pi)
        angles = [-math.pi / 2 + i * 2 * math.pi / 3 for i in range(3)]
        vertices = [(size * math.cos(a), size * math.sin(a)) for a in angles]
        c.set_source_rgb(*TILES_BKG_COLOR)
        c.move_to(*vertices[0])
        for v in vertices[1:]:
            c.line_to(*v)
        c.close_path()
        c.fill_preserve()
        c.set_source_rgb(0, 0, 0)
        c.set_line_width(2)
        c.stroke()
        c.rotate(-rot * 2 * math.pi / 3)
        for r_side in range(3):
            c.save()
            c.rotate((-1 + r_side) * 2 * math.pi / 3)
            c.translate(0, 45)
            self._draw_triangle_motif(c, piece.sides[r_side], size * 0.25)
            c.restore()
        c.restore()
        self._draw_label(c, f"{piece.name}{rot}")

    def _draw_triangle_motif(self, c: cairo.Context, char, size: int):
        c.save()
        c.set_source_rgb(*self._get_motif_color(char))
        if char.islower():
            c.rectangle(-size / 2, -size / 2, size, size)
        else:
            c.move_to(-size / 2, size / 2)
            c.line_to(size / 2, size / 2)
            c.line_to(0, -size / 2)
            c.close_path()
        c.fill_preserve()
        c.set_source_rgb(0, 0, 0)
        c.set_line_width(1)
        c.stroke()
        c.restore()

class VisualizerHex(Visualizer):
    def _get_canvas_size(self) -> (int, int):
        return 800, 800

    def _calculate_layout(self) -> list:
        layout = []
        center_x, center_y = self.width / 2, self.height / 2
        hex_outer_radius = 80
        distance = hex_outer_radius * math.sqrt(3)
        layout.append({'cx': center_x, 'cy': center_y, 'size': hex_outer_radius})
        for i in range(6):
            angle = -math.pi / 2 + i * (math.pi / 3)
            cx = center_x + distance * math.cos(angle)
            cy = center_y + distance * math.sin(angle)
            layout.append({'cx': cx, 'cy': cy, 'size': hex_outer_radius})
        return layout

    def _draw_piece(self, c: cairo.Context, piece: Piece, rot: int, info: dict):
        size = info['size']
        apothem = size * math.sqrt(3) / 2.0
        c.save()
        c.set_source_rgb(*TILES_BKG_COLOR)
        
        start_angle = math.radians(60 * 0)
        c.move_to(size * math.cos(start_angle), size * math.sin(start_angle))
        for i in range(1, 6):
            angle = math.radians(60 * i)
            c.line_to(size * math.cos(angle), size * math.sin(angle))
        
        c.close_path()
        c.fill_preserve()
        c.set_source_rgb(0, 0, 0)
        c.set_line_width(2)
        c.stroke()
        
        c.rotate(math.pi/2 -rot * math.pi / 3)
        for s_idx in range(6):
            c.save()
            angle = -math.pi / 2 + s_idx * (math.pi / 3)
            c.rotate(angle)
            c.translate(0, -apothem * 0.75)
            side_char = piece.sides[s_idx]
            c.set_source_rgb(*self._get_motif_color(side_char))
            c.select_font_face("Arial", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(24)
            extents = c.text_extents(side_char.upper())
            c.move_to(-extents.width / 2, extents.height / 2)
            c.show_text(side_char.upper())
            c.restore()
        c.restore()
        self._draw_label(c, f"{piece.name}{rot}")