import random as r
from itertools import product

class Game:
    def __init__(self,rows=4, columns=4):
        self.rows = rows
        self.columns = columns
        self.board = [[0]*columns for _ in range(rows)]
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
        self.board[chosen[0]][chosen[1]] = r.choice([2]*9 +[4])

    def check_game_over(self):
        prod = 1
        for row in self.board: 
            for n in row: prod *= n
        return prod!=0

    def move_left(self):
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
        return not prev_board == self.board

    # Use move_left, by rotating the board
    def move_right(self):
        self.board = [i[::-1] for i in self.board]
        moved = self.move_left()
        self.board = [i[::-1] for i in self.board]
        return moved

    def move_up(self):
        self.board = [list(col) for col in zip(*self.board)]
        moved = self.move_left()
        self.board = [list(col) for col in zip(*self.board)]
        return moved

    # Use reverse of move_up
    def move_down(self):
        self.board = self.board[::-1]
        moved = self.move_up()
        self.board = self.board[::-1]
        return moved

    def get_input(self):
        x = input("\033[K")
        print(f"\033[{n.rows+2}A")
        if x in ["le", "a"]:
            moved = n.move_left()
        if x in ["ri", "d"]:
            moved = n.move_right()
        if x in ["up", "w"]:
            moved = n.move_up()
        if x in ["do", "s"]:
            moved = n.move_down()

        if x in ["l", "r", "u", "d", "w", "a", "s", "d"] and moved: n.add_block()

if __name__=="__main__":
    n = Game()
    print()
    while not n.check_game_over():
        n.print_board()
        n.get_input()
        
    print(*n.game, sep="\n")
    