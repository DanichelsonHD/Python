from pathlib import Path
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
CELL_SIZE = 32
GAP = int(CELL_SIZE * 0.8)

SMILEY_HEIGHT = int(CELL_SIZE * 1.5)
SMILEY_TOP = int(CELL_SIZE * 1.2)

BASE_DIR = Path(__file__).resolve().parent

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_icon(pygame.image.load(str(BASE_DIR / str("src/won.ico"))).convert_alpha())
pygame.display.set_caption("Minesweeper")

clock = pygame.time.Clock()

def load_image(image):
    location = str("src/" + image + ".png")
    return pygame.image.load(str(BASE_DIR / location)).convert_alpha()

corner_ul = load_image("up_left_corner")
corner_ur = load_image("up_right_corner")
corner_bl = load_image("bottom_left_corner")
corner_br = load_image("bottom_right_corner")
t_left = load_image("t_left")
t_right = load_image("t_right")

tile_h = load_image("horizontal_tile")
tile_v = load_image("vertical_tile")

mine_img = load_image("mine")
square_img = load_image("square")
flag_img = load_image("flag")
timer_img = load_image("timer")

BEGINNER = {
    "width": WIDTH/5*1.5,
    "height": WIDTH/5*1.5,
    "image": load_image("beginner"),
} 
INTERMEDIATE = {
    "width": WIDTH/5*1.5,
    "height": WIDTH/5*1.5,
    "image": load_image("intermediate")
} 
EXPERT = {
    "width": WIDTH/5*2.8,
    "height": WIDTH/5*1.5,
    "image": load_image("expert")
} 

class Canvas:
    def __init__(self):
        self.WON = "neutral"
    
    def get_square_rect(self, square):
        return pygame.Rect(
            square.x * CELL_SIZE + GAP,
            square.y * CELL_SIZE + (GAP * 5),
            CELL_SIZE,
            CELL_SIZE,
        )

    def paste_on_square(self, screen, square):
        rect = self.get_square_rect(square)

        self.draw_image(square_img, rect)

        if square.has_flag and not square.revealed:
            self.draw_image(flag_img, rect)

        if square.revealed and not square.has_flag:
            if square.is_bomb:
                self.draw_image(mine_img, rect)
            else:
                self.draw_image(load_image(str(square.bomb_counter)), rect)
    
    def draw_square(self, image, x, y):
        self.draw_image(image, pygame.Rect(x, y, CELL_SIZE, CELL_SIZE))
    
    def draw_image(self, image, square):
        return screen.blit(pygame.transform.scale(image, (square.width, square.height)), square)

    def get_numbers(self, number):
            number = max(-99, min(999, int(number)))
            
            number_string = f"{number:03d}"
            ones = f"t{number_string[2]}"
            tens = f"t{number_string[1]}"
            hundreds = f"t{number_string[0]}"
            
            return load_image(ones), load_image(tens), load_image(hundreds)
    
    def draw_number(self, image, width):
        numbers_top_gap = int(CELL_SIZE * 1.34)
        numbers_width = int(CELL_SIZE * 0.65)
        numbers_height = int(CELL_SIZE * 1.25)
                
        self.draw_image(image, pygame.Rect(width, numbers_top_gap, numbers_width, numbers_height))

    def draw_border(self, screen, board):
        frame_left = GAP - CELL_SIZE
        frame_top = (GAP * 5) - CELL_SIZE
        frame_width = (board.width * CELL_SIZE) + (2 * CELL_SIZE)
        frame_height = (board.height * CELL_SIZE) + (2 * CELL_SIZE)


        frame_header = pygame.Rect(frame_left, 0, frame_width, frame_top)
        
        pygame.draw.rect(screen, "#444C54", frame_header)
        self.draw_square(corner_ul, frame_header.left, 0)
        self.draw_square(corner_ur, frame_header.right - CELL_SIZE, 0)
        
        for x in range(frame_header.left + CELL_SIZE, frame_header.right - CELL_SIZE, CELL_SIZE):
            self.draw_square(tile_h, x, frame_header.top)
        
        for y in range(frame_header.top + CELL_SIZE, frame_header.bottom, CELL_SIZE):
            self.draw_square(tile_v, frame_header.left, y)
            self.draw_square(tile_v, frame_header.right - CELL_SIZE, y)
                    


        frame_body = pygame.Rect(frame_left, frame_top, frame_width, frame_height)

        self.draw_square(t_left, frame_body.left, frame_body.top)
        self.draw_square(t_right, frame_body.right - CELL_SIZE, frame_body.top)
        self.draw_square(corner_bl, frame_body.left, frame_body.bottom - CELL_SIZE)
        self.draw_square(corner_br, frame_body.right - CELL_SIZE, frame_body.bottom - CELL_SIZE)

        for x in range(frame_body.left + CELL_SIZE, frame_body.right - CELL_SIZE, CELL_SIZE):
            self.draw_square(tile_h, x, frame_body.top)
            self.draw_square(tile_h, x, frame_body.bottom - CELL_SIZE)

        for y in range(frame_body.top + CELL_SIZE, frame_body.bottom - CELL_SIZE, CELL_SIZE):
            self.draw_square(tile_v, frame_body.left, y)
            self.draw_square(tile_v, frame_body.right - CELL_SIZE, y)

    def draw_info(self, screen, board):
        remaining_mines = board.bomb_count - board.flag_count
        
        timer_ones, timer_tens, timer_hundreds = self.get_numbers(int(board.timer))
        mine_ones, mine_tens, mine_hundreds = self.get_numbers(remaining_mines)
        
        numbers_width = int(CELL_SIZE * 0.65)
        
        timer_top_gap = int(CELL_SIZE * 1.2)
        timer_width = int(CELL_SIZE * 2.25)
        timer_height = int(CELL_SIZE * 1.5)
        
        self.draw_image(timer_img, pygame.Rect(CELL_SIZE, timer_top_gap, timer_width, timer_height))
        
        self.draw_number(mine_ones, CELL_SIZE + numbers_width*2.4)
        self.draw_number(mine_tens, CELL_SIZE + numbers_width*1.3)
        self.draw_number(mine_hundreds, CELL_SIZE + numbers_width*0.2)
        
        
        self.draw_image(timer_img, pygame.Rect((WIDTH - CELL_SIZE) - timer_width, timer_top_gap, timer_width, timer_height))
        
        self.draw_number(timer_ones, (WIDTH - CELL_SIZE) - timer_width + numbers_width*2.4)
        self.draw_number(timer_tens, (WIDTH - CELL_SIZE) - timer_width + numbers_width*1.3)
        self.draw_number(timer_hundreds, (WIDTH - CELL_SIZE) - timer_width + numbers_width*0.2)
        
        self.draw_image(load_image(self.WON), pygame.Rect(WIDTH/2 - SMILEY_HEIGHT/2, SMILEY_TOP, SMILEY_HEIGHT, SMILEY_HEIGHT))
        
        return

    def draw_board(self, board, screen, running):
        self.draw_border(screen, board)
        self.draw_info(screen, board)
        for row in board.squares:
            for square in row:
                if not running:
                    square.verify_squares()
                self.paste_on_square(screen, square)

    def get_square_at(self, board, x, y):
        for row in board.squares:
            for square in row:
                if self.get_square_rect(square).collidepoint(x, y):
                    return square
        return None
    
    def resize(self, width, height):
        global WIDTH, HEIGHT, screen
        WIDTH = int((width + 1.6) * CELL_SIZE)
        HEIGHT = int((height + 4.8) * CELL_SIZE)
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
    
    def won(self): self.WON = "won"
    
    def lost(self): self.WON = "lost"
    
    def draw_menu(self):
        WIDTH, HEIGHT = 800, 600
        pygame.draw.rect(screen, "#444C54", pygame.Rect(0, 0, WIDTH, HEIGHT))
        
        frame = pygame.Rect(0, 0, screen.get_width(), screen.get_height())
        
        for x in range(frame.left + CELL_SIZE, frame.right - CELL_SIZE, CELL_SIZE):
                    self.draw_square(tile_h, x, frame.top)
                    self.draw_square(tile_h, x, frame.bottom - CELL_SIZE)
                
        for y in range(frame.top + CELL_SIZE, frame.bottom - CELL_SIZE, CELL_SIZE):
            self.draw_square(tile_v, frame.left, y)
            self.draw_square(tile_v, frame.right - CELL_SIZE, y)
        
        self.draw_square(corner_ul, frame.left, frame.top)
        self.draw_square(corner_ur, frame.right - CELL_SIZE, frame.left)
        self.draw_square(corner_bl, frame.left, frame.bottom - CELL_SIZE)
        self.draw_square(corner_br, frame.right - CELL_SIZE, frame.bottom - CELL_SIZE)
            
        
        
        self.draw_image(BEGINNER["image"], pygame.Rect(WIDTH/2 - BEGINNER["width"]*7/6, 
            HEIGHT/2 - BEGINNER["height"]*1.05, BEGINNER["width"], BEGINNER["height"]))
        
        self.draw_image(INTERMEDIATE["image"], pygame.Rect(WIDTH/2 + INTERMEDIATE["width"]/6, 
            HEIGHT/2 - INTERMEDIATE["height"]*1.05, INTERMEDIATE["width"], INTERMEDIATE["height"]))
        
        self.draw_image(EXPERT["image"], pygame.Rect(WIDTH/2 - EXPERT["width"]/2, 
            HEIGHT/2 + EXPERT["height"]*0.05, EXPERT["width"], EXPERT["height"]))
        
        pygame.display.flip()