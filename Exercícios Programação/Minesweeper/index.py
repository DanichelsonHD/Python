from canvas import Canvas, pygame, screen, clock, CELL_SIZE, GAP, SMILEY_TOP, SMILEY_HEIGHT, BEGINNER, INTERMEDIATE, EXPERT
import objects

board: objects.Board
canvas = Canvas()

beginner_x = 9
beginner_y = 9

intermediate_x = 16
intermediate_y = 16

expert_x = 30
expert_y = 16


def game_initialize(difficulty):
    match (difficulty):
        case "intermediate":
            return objects.Board(intermediate_x, intermediate_y)
        case "expert":
            return objects.Board(expert_x, expert_y)
        case _:
            return objects.Board(beginner_x, beginner_y)


def update_board(board, on_game):
    screen.fill((30, 30, 30))
    canvas.draw_board(board, screen, on_game)
    pygame.display.flip()


def difficulty_selector():
    selecting = True
    selected_difficulty = "beginner"
    screen = pygame.display.set_mode((800, 600))
    
    BEGINNER["left"] = screen.get_width()/2 - BEGINNER["width"]*7/6
    BEGINNER["top"] = screen.get_height()/2 - BEGINNER["height"]*1.05
    
    INTERMEDIATE["left"] = screen.get_width()/2 + INTERMEDIATE["width"]/6
    INTERMEDIATE["top"] = screen.get_height()/2 - INTERMEDIATE["height"]*1.05
        
    EXPERT["left"] = screen.get_width()/2 - EXPERT["width"]/2
    EXPERT["top"] = screen.get_height()/2 + EXPERT["height"]*0.05
    
    while selecting:
        canvas.draw_menu()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_1, pygame.K_KP1): return "beginner"
                if event.key in (pygame.K_2, pygame.K_KP2): return "intermediate"
                if event.key in (pygame.K_3, pygame.K_KP3): return "expert"
                
            if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = pygame.mouse.get_pos()
            
                    if mx >= BEGINNER["left"] and mx <= BEGINNER["left"] + BEGINNER["width"]:
                        if my >= BEGINNER["top"] and my <= BEGINNER["top"] + BEGINNER["height"]:
                            return "beginner"
                    
                    if mx >= INTERMEDIATE["left"] and mx <= INTERMEDIATE["left"] + INTERMEDIATE["width"]:
                        if my >= INTERMEDIATE["top"] and my <= INTERMEDIATE["top"] + INTERMEDIATE["height"]:
                            return "intermediate"
                    
                    if mx >= EXPERT["left"] and mx <= EXPERT["left"] + EXPERT["width"]:
                        if my >= EXPERT["top"] and my <= EXPERT["top"] + EXPERT["height"]:
                            return "expert"
                        
        
    return selected_difficulty


def handle_game_inputs(event, board):
    if event.type == pygame.QUIT:
        return False
    
    if event.type == pygame.MOUSEBUTTONDOWN:
        mx, my = pygame.mouse.get_pos()
        square = canvas.get_square_at(board, mx, my)

        SMILEY_LEFT = screen.get_width()/2 - SMILEY_HEIGHT/2

        if mx >= SMILEY_LEFT and mx <= SMILEY_LEFT + SMILEY_HEIGHT:
            if my >= SMILEY_TOP and my <= SMILEY_TOP + SMILEY_HEIGHT:
                return "RESTART"
        
        if square is None:
            return True

        if board.won is None:
            board.timer_start = True
            
            if event.button == 3:
                if not square.revealed:
                    square.toggle_flag()
                    board.refresh_counts()

            elif event.button == 1:
                if square.has_flag:
                    return True

                if square.revealed:
                    if square.chord():
                        board.won = False
                    board.refresh_counts()
                    return True

                square.revealed = True

                if square.is_bomb:
                    board.won = False
                elif square.bomb_counter == 0:
                    square.reveal_others()
            
            board.check_win()

    return True


def new_game(difficulty):
    on_game = True

    board = game_initialize(difficulty)
    board.refresh_counts()
    board.won = None
    board.timer = 0

    canvas.WON = "neutral"
    canvas.resize(board.width, board.height)
    update_board(board, on_game)

    while on_game:
        
        for event in pygame.event.get():
            user_wants_to_stay = handle_game_inputs(event, board)

            if user_wants_to_stay == "RESTART":
                return True
            if not user_wants_to_stay:
                return False

        match (board.won):
            case True:
                update_board(board, on_game)
                canvas.won()
                board.timer_start = False
            case False:
                update_board(board, on_game)
                board.timer_start = False
                canvas.lost()
            case _:
                update_board(board, on_game)
                
        if board.timer_start: board.timer += 0.017
        
        clock.tick(60)

    return True


def main():
    running = True

    while running:
        difficulty = difficulty_selector()
        if difficulty == None:
            break
        running = new_game(difficulty)

    pygame.quit()


if __name__ == "__main__":
    main()