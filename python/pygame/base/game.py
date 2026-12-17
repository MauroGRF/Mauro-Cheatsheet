# Importacion de modulos
import pygame

FPS = 30

# Inicializando el modulo
pygame.init()

# La definicion de la pantalla
window = pygame.display.set_mode((win_x, win_y))
window.fill((0, 245, 221))

# Clase Area
class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None, outline_color=None):
        self.rect = pygame.Rect(x, y, width, height) 
        self.fill_color = color

    def color(self, new_color):
        """Determina el color de fondo del Area dibujadi
            Args:
            - new_color : string || Color(red, green, blue) -> El color de fondo a aplicarse
        """
        self.fill_color = new_color

    def fill(self):
        pygame.draw.rect(window, self.fill_color, self.rect)
        
    def outline(self, frame_color, thickness):
        pygame.draw.rect(window, frame_color, self.rect, thickness)  

class TextArea(Area):
    def set_text(self, text, new_color):
        font_area = pygame.font.Font(None, 24).render(text, True, new_color)
        window.blit(font_area, (self.rect.centerx - (len(text) * 2), self.rect.centery))  

class GameSprite(Area):
    def __init__(self, filename, x=0, y=0, width=10, height=10, color=None):
        super().__init__(x, y, width, height, color)
        self.image = pygame.transform.scale(pygame.image.load(filename), (width, height))
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# Bucle del juego
run = True
clock = pygame.time.Clock()

while run:
    window.fill((0, 245, 221))
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
