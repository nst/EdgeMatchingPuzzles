from empy.puzzle import Puzzle, SQUARE_PUZZLE_9, HEXAGON_PUZZLE_OK
from empy.generator import Generator, shuffle_and_rotate_pieces
from empy.solver import Solver
from empy.visualizer import Visualizer

def ex1():

    print("-- Example 1: Solve a 3×3 puzzle")

    p = Puzzle.from_strings("A-grBP,B-pBPg,C-bgBR,D-pGRb,E-RpgP,F-brGP,G-rGRb,H-gbPR,I-pgRP")
    print(f"\n-- Example 1: Solve square 3x3 puzzle")
    print("Puzzle:", p.puzzle_string())
    Visualizer.create(p).save("ex1.png")
    
    s = Solver(p).solve(max_solutions=1)[0]
    print(f"Solution: {s.solution_string()}")
    Visualizer.create(s).save("ex1_solved.png")

def ex2():

    print(f"\n-- Example 2: Solve a square 4x4 puzzle")
    
    p = Puzzle.from_strings("A-RYYg,B-rbgy,C-brRB,D-RBGR,E-ybgy,F-GByB,G-rYgb,H-gbRy,I-GRRY,J-YyGr,K-GbYY,L-rBgB,M-rbby,N-gGrB,O-yRgg,P-GByr")
    p = shuffle_and_rotate_pieces(p)
    print("Puzzle:", p.puzzle_string())
    Visualizer.create(p).save("ex2.png")
    
    print(p.puzzle_string())
    s = Solver(p).solve(max_solutions=1)[0]
    print(f"Solution: {s.solution_string()}")
    Visualizer.create(s).save("ex2_solved.png")
    
def ex3():
    
    print(f"\n-- Example 3: Generate a square 3x3 puzzle with 4 colors")
    p, n = Generator(size=3, shape=4, num_colors=4, seed=42).generate_puzzle(max_solutions=4, max_attempts=1000)
    print(f"Found puzzle with {n} solutions")
    p = shuffle_and_rotate_pieces(p)
    print("Puzzle:", p.puzzle_string())
    Visualizer.create(p).save("ex3.png")
    
    solutions = Solver(p).solve(max_solutions=4)
    for i,s in enumerate(solutions):
        print(f"Solution {i}: {s.solution_string()}")
        Visualizer.create(s).save(f"ex3_solved_{i}.png")
    
def ex4():
    
    print(f"\n-- Example 4: Visualize a known solution to a 3x3 triangle puzzle")
    p = Puzzle.from_strings("A-Ryk,B-yRr,C-KyY,D-ryK,E-rrK,F-KrK,G-kKr,H-YRr,I-rYk")
    Visualizer.create(p).save("ex4.png")
    
    p = Puzzle.from_strings("A-Ryk,B-yRr,C-KyY,D-ryK,E-rrK,F-KrK,G-kKr,H-YRr,I-rYk", "D0,H0,C1,I0,G0,E2,B2,A0,F0")
    Visualizer.create(p).save("ex4_solved.png")
    
def ex5():
    
    p = Puzzle.from_strings("A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241")
    print(f"\n-- Example 5: Solve a 6 pieces hexagonal puzzle")
    print("Puzzle:", p.puzzle_string())
    Visualizer.create(p).save("ex5.png")
    
    s = Solver(p).solve(max_solutions=1)[0]
    print(f"Solution: {s.solution_string()}")
    Visualizer.create(s).save("ex5_solved.png")
    
def ex6():
    
    print(f"\n-- Example 6: Visualize the animated solving of a hex puzzle")
    p = Puzzle.from_strings("A-321654,B-425316,C-456123,D-436521,E-316245,F-514623,G-653241")
    print("Puzzle:", p.puzzle_string())
    s = Visualizer.create(p).create_search_animation("ex6.gif")[0]
    print(f"Solution: {s.solution_string()}")
    
if __name__=="__main__":
    ex1()
    ex2()
    ex3()
    ex4()
    ex5()
    ex6()
