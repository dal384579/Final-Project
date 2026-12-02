import pygame

import random



pygame.init()



#font of game
Font_Color = (255, 253, 208) #cream
Font = pygame.font.Font(None, 50)



#dimensions
Size = 4
Gap_Size = 10
Tile_Size = 100
Margin = 20
Screen = Size * Tile_Size + (Size +1) * Gap_Size + 2 * Margin
Screen_Height = Screen
Screen_Width = Screen



#color for tiles and bg
Fullscreen_bg = (30, 30, 46)
Bg_Color = (255, 253, 208) #cream
Blank_Space_Tile = (255, 255, 255) #white
Tile_Colors = {
    0:(Blank_Space_Tile),
    2:(0, 166, 255),
    4:(0, 111, 255),
    8:(0, 67, 255),
    16:(0, 30, 255),
    32:(0, 3, 255),
    64:(8, 0, 255),
    128:(16, 0, 255),
    256:(22, 0, 255),
    512:(26, 0, 255),
    1024:(29, 0, 255),
    2048:(31, 0, 255)
    }


    
#drawing tiles and board
def draw_tile(screen, value, x, y):
    color = Tile_Colors.get(value, (60, 58, 50))
    Tile_Shape = pygame.Rect(x, y, Tile_Size, Tile_Size)
    pygame.draw.rect(screen, color, Tile_Shape)
    if value != 0:
        text = Font.render(str(value), False, Font_Color)
        text_shape = text.get_rect(center = (x + Tile_Size / 2, 
                                             y + Tile_Size /2))
        screen.blit(text, text_shape)

def draw_board(screen, board):
    screen.fill(Bg_Color)
    for row in range(Size):
        for col in range(Size):
            value = board[row][col]
            x = Margin + Gap_Size + col * (Tile_Size + Gap_Size)
            y = Margin + Gap_Size + row * (Tile_Size + Gap_Size)
            draw_tile(screen, value, x, y)



#generating new tiles
def new_tile(board):
    Blank_Space = [(row, col) for row in range(Size) 
        for col in range(Size) if board[row][col] == 0]
    if Blank_Space:
        row, col = random.choice(Blank_Space)
        board[row][col] = 2 if random.random() < 0.9 else 4
    


#tile movements!
def row_left(row):
    new_row = [i
               for i in row 
               if i != 0]
    new_row += [0] * (Size - len(new_row))
    for i in range(Size - 1):
        if new_row[i] == new_row[i + 1] and new_row[i] != 0:
            new_row[i] *= 2
            new_row[i +1] = 0
    new_row = [i
               for i in new_row
               if i != 0]
    new_row += [0] * (Size - len(new_row))
    return new_row


def move_left(board):
    new_board = []
    for row in board:
        new_board.append(row_left(row))
    return new_board


def move_right(board):
    new_board = []
    for row in board:
        new_board.append(row_left(row[::-1])[::-1])
    return new_board


def move_down(board):
    new_board = list(zip(*board))
    new_board = move_right(new_board)
    return [list(row)
            for row in zip(*new_board)]


def move_up(board):
    new_board = list(zip(*board))
    new_board = move_left(new_board)
    return [list(row)
            for row in zip(*new_board)]



def player_win(board):
    for row in board:
        if 2048 in row:
            return True
    return False

def avaliable_moves(board):
    for row in range(Size):
        if 0 in board[row]:
            return True
        for col in range(Size - 1):
            if board[row][col] == board[row][col + 1]:
                return True
    for col in range(Size):
        for row in range(Size - 1):
            if board[row][col] == board[row + 1][col]:
                return True
    return False



def main():
    #game_screen = pygame.display.set_mode((Screen_Width, Screen_Height))
    #pygame.display.set_caption("2048")
    full_screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    full_width, full_height = full_screen.get_size()
    clock = pygame.time.Clock()

    board_surface = pygame.Surface((Screen, Screen))
    board_hori = (full_width - Screen) // 2
    board_vert = (full_height - Screen) // 2

    board = [[0] * Size for _ in range(Size)]
    new_tile(board)
    new_tile(board)

    running = True
    won = False
    lose = False

    while running:
        for event in pygame.event.get():
            #old_board = [row[:] for row in board]
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if not won and not lose:
                    if event.key == pygame.K_LEFT:
                        board = move_left(board)
                    elif event.key == pygame.K_RIGHT:
                        board = move_right(board)
                    elif event.key == pygame.K_UP:
                        board = move_up(board)
                    elif event.key == pygame.K_DOWN:
                        board = move_down(board)
                    
                        #if board != old_board:
                        new_tile(board)
                        won = player_win(board)
                        lose = not avaliable_moves(board)

        full_screen.fill(Fullscreen_bg)
        
        draw_board(board_surface, board)

        if won:
            text = Font.render("Congrats! You Win!", False, (255,0,0))
            text_rect = text.get_rect(center=
                                      (Screen_Width // 2, 
                                       Screen_Height // 2))
            board_surface.blit(text, text_rect)
        elif lose:
            text = Font.render("Try Again!", False, (255,0,0))
            text_rect = text.get_rect(center=
                                      (Screen_Width // 2, 
                                       Screen_Height // 2))
            board_surface.blit(text, text_rect)

            full_screen.blit(board_surface, (board_hori, board_vert))

        pygame.display.flip()
        clock.tick(30)

    pygame.quit()








if __name__ == "__main__":
    main()