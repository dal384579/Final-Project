import pygame


pygame.init()

class Board:

    #dimensions
    Size = 4
    Gap_Size = 100
    Tile_Size = 10
    Screen = Size * Tile_Size + (Size +1) * Gap_Size + 2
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

    def draw_tile(screen, value):
        color = Tile_Colors.get(value, (60, 58, 50))
        #set tile shape to be a square using deminsions
        #draw tile specific to its number!!
    def draw_board(screen):
        #screen.fill(Bg_color)
        #make grid
            #for statement to define row
            #for statement to define col
            #grid with margins between tiles!!


def main:




if __name__ == "__main__":
    main()