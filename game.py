import random as r
from itertools import product

class Game:
    def __init__(self,rows=4, columns=4, score=0, board=[]):
        self.score = score
        self.rows = rows
        self.columns = columns
        self.board = [[0]*columns for _ in range(rows)]
        self.board_log = []
        if not board:
            self.add_block()
            self.add_block()
        else:
            self.board = board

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
        prev_board = [i[:] for i in self.board]

        self.move_left("l", True)
        cond_l = prev_board == self.board
        self.board = [i[:] for i in prev_board]
        self.move_up("u", True)
        cond_u = prev_board == self.board
        self.board = [i[:] for i in prev_board]
        self.move_right("r", True)
        cond_r = prev_board == self.board
        self.board = [i[:] for i in prev_board]
        self.move_down("d", True)
        cond_d = prev_board == self.board
        self.board = [i[:] for i in prev_board]

        return cond_l, cond_r, cond_u, cond_d

    def move_left(self, dir, chk=False):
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
                    if not chk: self.score += row[last-1]
                    last -= 1
                    merged = True
                else: 
                    merged = False
                last += 1
        if dir == "l" and not chk: self.board_log += ["l"]
        return not prev_board == self.board

    # Use move_left, by rotating the board
    def move_right(self, dir, chk=False):
        self.board = [i[::-1] for i in self.board]
        moved = self.move_left(dir, chk)
        self.board = [i[::-1] for i in self.board]
        if dir == "r" and not chk: self.board_log += ["r"]
        return moved

    def move_up(self, dir, chk=False):
        self.board = [list(col) for col in zip(*self.board)]
        moved = self.move_left(dir, chk)
        self.board = [list(col) for col in zip(*self.board)]
        if dir == "u" and not chk: self.board_log += ["u"]
        return moved

    # Use reverse of move_up
    def move_down(self, dir, chk=False):
        self.board = self.board[::-1]
        moved = self.move_up(dir, chk)
        self.board = self.board[::-1]
        if dir == "d" and not chk: self.board_log += ["d"]
        return moved

    def get_input_tui(self, overwrite=True):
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

    screen = pygame.display.set_mode((500, 600))
    pygame.display.set_caption("The 2048 Game")
    pygame.font.init()
    n_font = pygame.font.Font(None, 42)
    scr_font = pygame.font.Font(None, 60)
    clock = pygame.time.Clock()
    TILE_COLORS = {
        0: (189, 172, 151),
        2: (238, 228, 218),
        4: (237, 224, 200),
        8: (242, 177, 121),
        16: (245, 149, 99),
        32: (246, 124, 95),
        64: (246, 94, 59),
        128: (237, 207, 114),
        256: (237, 204, 97),
        512: (237, 200, 80),
        1024: (237, 197, 63),
        2048: (237, 194, 46)}

    block_pos = [i[::-1] for i in product(list(range(98, 408, 103)), list(range(48, 358, 103)))]
    screen.fill((250, 248, 240))
    play_area = [(pygame.Rect(40, 90, 420, 420), (156, 139, 124))]
    bg_objects = play_area

    n = Game()
    running = True
    while (4-sum(n.check_game_over())) and running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                moved = False
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    moved = n.move_left("l")
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    moved = n.move_right("r")
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    moved = n.move_up("u")
                if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    moved = n.move_down("d")
                if moved: n.add_block()                            
                                                
        screen.fill((246, 243, 232))
        for obj in bg_objects:
            pygame.draw.rect(screen, obj[1], obj[0])

        for y in range(n.rows):
            for x in range(n.columns):
                pygame.draw.rect(screen, TILE_COLORS[n.board[y][x]], (*block_pos[4*y+x], 95, 95))
                if n.board[y][x]:
                    txt = n_font.render(str(n.board[y][x]), True, (0,0,0))
                    txt_frame = txt.get_rect(center=(block_pos[4*y+x][0]+47, block_pos[4*y+x][1]+47))
                    screen.blit(txt, txt_frame)

        txt = scr_font.render(str(f"Score: {n.score}"), True, (0,0,0))
        txt_frame = txt.get_rect(center=(250, 50))
        screen.blit(txt, txt_frame)

        pygame.display.flip()
        clock.tick(60)
    print()
    n.print_board()
    pygame.quit()

if __name__=="__main__":
    ui_choice = input("TUI or GUI: ")

    if ui_choice == "TUI":
        n = Game()
        print("\nw -> up | a -> left | s -> down | d right")
        while (4-sum(n.check_game_over())):
            n.print_board()
            n.get_input_tui()
        print()
        print(*n.board, sep="\n")
        print("Your score was ", n.score, "!!", sep="")

    elif ui_choice == "GUI":
        display_gui()
    