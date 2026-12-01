import random as r
from itertools import product

class Game:
    def __init__(self,rows=4, columns=4):
        self.rows = rows
        self.columns = columns
        self.board = [[0]*columns for _ in range(rows)]
        self.board_log = []
        self.add_block()
        self.add_block()

    def print_board(self):
        max_len = len(str(max(n for row in self.board for n in row)))
        for row in self.board:
            for num in row:
                print(f"{num:<{max_len}}", end=" ")
            print()
    
    def add_block(self):
        empty = [square for square in product(range(self.rows),range(self.columns)) if not self.board[square[0]][square[1]]]
        chosen = r.choice(empty)
        number = r.choice([2]*9 +[4])
        self.board[chosen[0]][chosen[1]] = int(number)
        self.board_log += [(chosen, number)]

    def check_game_over(self):
        prod = 1
        for row in self.board: 
            for n in row: prod *= n
        return prod!=0

    def move_left(self,dir):
        prev_board = [i[:] for i in self.board]
        for row in self.board:
            if not any(row): 
                continue

            last, merged = 0, False
            for i in range(self.columns):
                if row[i] == 0: 
                    continue
                row[last] = row[i]
                if i != last: row[i] = 0

                if last > 0 and row[last] == row[last-1] and not merged:
                    row[last-1] *= 2
                    row[last] = 0
                    last -= 1
                    merged = True
                else: 
                    merged = False
                last += 1
        if dir == "l": self.board_log += ["l"]
        return not prev_board == self.board

    # Use move_left, by rotating the board
    def move_right(self, dir):
        self.board = [i[::-1] for i in self.board]
        moved = self.move_left(dir)
        self.board = [i[::-1] for i in self.board]
        if dir == "r": self.board_log += ["r"]
        return moved

    def move_up(self, dir):
        self.board = [list(col) for col in zip(*self.board)]
        moved = self.move_left(dir)
        self.board = [list(col) for col in zip(*self.board)]
        if dir == "u": self.board_log += ["u"]
        return moved

    # Use reverse of move_up
    def move_down(self, dir):
        self.board = self.board[::-1]
        moved = self.move_up(dir)
        self.board = self.board[::-1]
        if dir == "d": self.board_log += ["d"]
        return moved

    def get_input(self, overwrite=True):
        x = input("\033[K")
        if overwrite: print(f"\033[{n.rows+2}A")
        if x in ["le", "a"]:
            moved = n.move_left("l")
        if x in ["ri", "d"]:
            moved = n.move_right("r")
        if x in ["up", "w"]:
            moved = n.move_up("u")
        if x in ["do", "s"]:
            moved = n.move_down("d")

        if x in ["le", "ri", "up", "do", "w", "a", "s", "d"] and moved: n.add_block()

def display_gui():
    import pygame
    n = Game()

    screen = pygame.display.set_mode((500, 600))
    clock = pygame.time.Clock()

    bg_objects =[(pygame.Rect(40, 90, 420, 420), (160, 144, 129)), (pygame.Rect(48, 98, 95, 95), (160, 0, 129)), (pygame.Rect(151, 99, 95, 95), (160, 0, 129)), (pygame.Rect(254, 98, 95, 95), (160, 0, 129)), (pygame.Rect(357, 99, 95, 95), (160, 0, 129))]
    running = True
    while (not n.check_game_over()) and running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        screen.fill((246, 243, 232))
        for obj in bg_objects:
            pygame.draw.rect(screen, obj[1], obj[0])

        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

if __name__=="__main__":
    ui_choice = input("TUI or GUI: ")

    if ui_choice == "TUI":
        n = Game()
        print()
        while not n.check_game_over():
            n.print_board()
            n.get_input()
        print(*n.game, sep="\n")

    elif ui_choice == "GUI":
        display_gui()
    