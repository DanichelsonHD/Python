import random

class Square:
    def __init__(self, x, y, board, is_bomb=False, has_flag=False):
        self.x = x
        self.y = y
        self.is_bomb = is_bomb
        self.has_flag = has_flag
        self.revealed = False
        self.bomb_counter = 0
        self.flag_counter = 0
        self.board = board

    def toggle_flag(self):
        self.has_flag = not self.has_flag
        
        if self.has_flag: self.board.flag_count += 1 
        else: self.board.flag_count -= 1
        
        self.board.check_win()

    def get_neighbors(self):
        neighbors = []
        for y_modifier in range(-1, 2):
            for x_modifier in range(-1, 2):
                if y_modifier == 0 and x_modifier == 0:
                    continue

                next_x = self.x + x_modifier
                next_y = self.y + y_modifier

                if 0 <= next_y < self.board.height and 0 <= next_x < self.board.width:
                    neighbors.append(self.board.get_square(next_x, next_y))
        return neighbors

    def verify_squares(self):
        self.bomb_counter = 0
        self.flag_counter = 0
        for square in self.get_neighbors():
            if square.is_bomb:
                self.bomb_counter += 1
            if square.has_flag:
                self.flag_counter += 1

    def flags_are_correct(self):
        for square in self.get_neighbors():
            if square.has_flag and not square.is_bomb:
                return False
        return True

    def reveal_others(self, visited=None):
        if visited is None:
            visited = set()

        position = (self.x, self.y)
        if position in visited:
            return

        visited.add(position)
        self.revealed = True

        if self.bomb_counter != self.flag_counter or self.has_flag:
            return

        for square in self.get_neighbors():
            if square.has_flag or square.revealed:
                continue

            square.revealed = True
            if square.bomb_counter == 0:
                square.reveal_others(visited)

    def chord(self):
        if not self.revealed or self.has_flag:
            return False

        if self.bomb_counter != self.flag_counter:
            return False

        if not self.flags_are_correct():
            self.board.won = False
            return False

        hit_bomb = False
        for square in self.get_neighbors():
            if square.has_flag or square.revealed:
                continue

            if square.is_bomb:
                square.revealed = True
                hit_bomb = True
                continue

            if square.bomb_counter == 0:
                square.reveal_others()
            else:
                square.revealed = True
        
        self.board.check_win()
        
        return hit_bomb


class Board:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.squares = []
        self.won = None
        self.bomb_count = 0
        self.flag_count = 0
        self.timer_start = False
        self.timer = 0

        for y in range(height):
            row = []
            for x in range(width):
                row.append(Square(x, y, self))
            self.squares.append(row)
        
        self.randomize_bombs()
    
    def place_bomb(self, x, y):
        self.get_square(x, y).is_bomb = True
    
    def place_bombs(self, positions):
        for x, y in positions:
            self.place_bomb(x, y)
    
    def get_square(self, x, y): return self.squares[y][x]
    
    def randomize_bombs(self, min_ratio = 0.125, max_ratio = 0.20):
        total_squares = self.height * self.width
        ratio = random.uniform(min_ratio, max_ratio)
        self.bomb_count = max(1, round(total_squares * ratio))
        
        positions = random.sample([(x, y) for y in range(self.height) for x in range(self.width)], self.bomb_count)
        self.place_bombs(positions)

    def refresh_counts(self):
        for row in self.squares:
            for square in row:
                square.verify_squares()
    
    def check_win(self):
        if self.won != None:
            return self.won

        hidden_count = 0
        for row in self.squares:
            for square in row:
                if not square.revealed:
                    hidden_count += 1

        if hidden_count == self.bomb_count:
            self.won = True
            for row in self.squares:
                for square in row:
                    if square.is_bomb and not square.has_flag:
                        square.has_flag = True

        return self.won