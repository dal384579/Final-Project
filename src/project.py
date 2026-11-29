import pygame


pygame.init()


#dimensions
Size = 4
Gap_Size = 100
Tile_Size = 10
Margin = 20
Screen = Size * Tile_Size + (Size +1) * Gap_Size + 2 * Margin
Screen_Height = Screen
Screen_Width = Screen

#color for tiles and bg
Bg_Color = (255, 253, 208) #cream
Blank_Space_Tile = (255, 255, 255) #white
Tile_Colors = {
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

#font of game
Font = (255, 253, 208) #cream
Font_Color = pygame.font.SysFont('Cooper Black', 40)
    
def draw_tile(screen, value, x, y):
    color = Tile_Colors.get(value, (60, 58, 50))
    Tile_Shape = pygame.Rect(x, y, Tile_Size, Tile_Size)
    pygame.draw.rect(screen, color, Tile_Shape)

def draw_board(screen, board):
    screen.fill(Bg_Color)
    for row in range(Size):
        for col in range(Size):
            value = board[row][col]
            x = Margin + Gap_Size + col * (Tile_Size + Gap_Size)
            y = Margin + Gap_Size + row * (Tile_Size + Gap_Size)
            draw_tile(screen, value, x, y)

    #make grid
    #for statement to define row
    #for statement to define col
    #grid with margins between tiles!!
    

    


def main:




if __name__ == "__main__":
    main()