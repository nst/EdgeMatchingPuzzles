Edge Matching Puzzles
=====================

_Generate, solve and visualize [edge matching puzzles](https://en.wikipedia.org/wiki/Edge-matching_puzzle)._

I started this project after trying to find an algorithmic solution to this puzzle, found at my parent's place.

<img src="assets/cats_box.jpg" width="400" /> <img src="assets/cats.jpg" width="400" />

I stumbled upon this [Scramble Puzzle Solver in Python](https://liorsinai.github.io/coding/2020/06/26/scramble-puzzle.html) blog post from Lior Sinai, who explains how to solve a 3x3 square puzzle, using a [backtracking algorithm](https://en.wikipedia.org/wiki/Backtracking).

I kept the core algorithm plus some graphical conventions from Sinai, and built this on top:

  * a **generalized solver** for triangles and hexagons (and other shapes), via a neighbor-topology graph
  * a **puzzle generator** for reproducible, seeded instances, that can enforce solution count limits
  * a **string-based puzzle format**, compact and human readable
  * a **visualizer** (Cairo + ImageIO) to render puzzles as PNG, GIF or MOV files

**Code Overview**

    empy/__init__.py    - package init
    empy/puzzle.py      - data structures, compact string format, topologies
    empy/solver.py      - backtracking algorithm
    empy/generator.py   - seeded puzzle generation and solution-count control
    empy/visualizer.py  - rendering and animations
                        
    tests/*.py          - unit tests
                        
    playground.py       - playground filled with examples

**Conventions**

  * CCW rotations
  * square and hex edges are enumerated clockwise, starting from the top
  * triangle edges start from right edge if pointing up, or left edge if pointing down
  * edge letters correspond to colors, see MOTIF_COLOR_MAP in puzzle.py

**Installation**

    pip install -r requirements.txt

**Example 1: Solve a 3×3 puzzle**

```python
p = Puzzle.from_strings("A-grBP,B-pBPg,C-bgBR,D-pGRb,E-RpgP,F-brGP,G-rGRb,H-gbPR,I-pgRP")
Visualizer.create(p).save("ex1.png")

s = Solver(p).solve(max_solutions=1)[0]
Visualizer.create(s).save("ex1_solved.png")
````

Puzzle from the Lior Sinai blog post. Read `A-grBP` as "tile A, green-red-BLUE-PINK", from top and clockwise.

<img src="assets/ex1.png" width="400" /> <img src="assets/ex1_solved.png" width="400" />

`Puzzle: A-grBP,B-pBPg,C-bgBR,D-pGRb,E-RpgP,F-brGP,G-rGRb,H-gbPR,I-pgRP`

`Solution: A0,H0,B2,G3,E1,F3,C1,D0,I2`

**Example 2: Solve a square 4x4 puzzle**

```python
p = Puzzle.from_strings("A-RYYu,B-rbuy,C-brRB,D-RBUR,E-ybuy,F-UByB,G-rYub,H-ubRy,I-URRY,J-YyUr,K-UbYY,L-rBuB,M-rbby,N-uUrB,O-yRuu,P-UByr")
p = shuffle_and_rotate_pieces(p)
Visualizer.create(p).save("ex2.png")

s = Solver(p).solve(max_solutions=1)[0]
Visualizer.create(s).save("ex2_solved.png")
```
<img src="assets/ex2.png" width="400" /> <img src="assets/ex2_solved.png" width="400" />

`Puzzle: A-YUbY,B-YYuR,C-Ruuy,D-yrbb,E-rUBy,F-rBuU,G-BUBy,H-uyrb,I-RBUR,J-YURR,K-UrYy,L-brYu,M-yubR,N-rRBb,O-rBuB,P-uyyb`

`Solution: A0,C3,L1,M2,N0,F2,G1,D1,B2,E0,O0,H3,I3,K3,J0,P0`

**Example 3: Generate a square 3x3 puzzle with 4 colors**

```python
p, n = Generator(size=3, shape=4, num_colors=4, seed=42).generate_puzzle(max_solutions=4, max_attempts=1000)
p = shuffle_and_rotate_pieces(p)
Visualizer.create(p).save("ex3.png")
```

`Puzzle: A-gyRR,B-bBYr,C-rgyg,D-ygBg,E-rbGb,F-YYyy,G-bRGB,H-BGBR,I-YGrr`
    
```python
solutions = Solver(p).solve(max_solutions=4)
for i,s in enumerate(solutions):
    Visualizer.create(s).save(f"ex3_solved_{i}.png")
```

<img src="assets/ex3.png" width="400" />

<img src="assets/ex3_solved_0.png" width="200" /> <img src="assets/ex3_solved_1.png" width="200" /> <img src="assets/ex3_solved_2.png" width="200" /> <img src="assets/ex3_solved_3.png" width="200" />

`Solution 0: F2,B3,H3,C2,E3,A0,G1,D2,I2`

`Solution 1: G0,C1,F1,D1,E2,B2,I1,A3,H2`

`Solution 2: H0,A1,I3,B0,E0,D3,F3,C3,G2`

`Solution 3: I0,D0,G3,A2,E1,C0,H1,B1,F0`

**Example 4: Visualize a known solution to a 3x3 triangle puzzle**

```python
p = Puzzle.from_strings("A-Ryb,B-yRr,C-ByY,D-ryB,E-rrB,F-BrB,G-bBr,H-YRr,I-rYb")
Visualizer.create(p).save("ex4.png")
```

<img src="assets/cats.jpg" width="400" />
    
```python
p = Puzzle.from_strings("A-Ryb,B-yRr,C-ByY,D-ryB,E-rrB,F-BrB,G-bBr,H-YRr,I-rYb", \
                        "D0,H0,C1,I0,G0,E2,B2,A0,F0")
Visualizer.create(p).save("ex4_solved.png")
```

<img src="assets/ex4.png" width="400" /> <img src="assets/ex4_solved.png" width="400" />

**Example 5: Solve a 6 pieces hexagonal puzzle**

Hexagon puzzle from [amagicclassroom.com](https://www.amagicclassroom.com/uploads/3/4/5/2/34528828/hexagon_puzzle.pdf).

```python
p = Puzzle.from_strings("A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241")
Visualizer.create(p).save("ex5.png")

s = Solver(p).solve(max_solutions=1)[0]
Visualizer.create(s).save("ex5_solved.png")
```

<img src="assets/ex5.png" width="400" /> <img src="assets/ex5_solved.png" width="400" />

`Puzzle: A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241`

`Solution: E0,A3,F3,G1,D4,C5,B0`

**Example 6: Visualize the animated solving of a hex puzzle**

```python
p = Puzzle.from_strings("A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241")

s = Visualizer.create(p).create_search_animation("hex.gif")[0]
print(f"Solution: {s.solution_string()}")
```

<img src="assets/ex6.gif" width="400" />

`Puzzle: A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241`

`Solution: E0,A3,F3,G1,D4,C5,B0`

**License**

MIT

**Acknowledgement**

[Lior Sinai](http://liorsinai.github.io/)
