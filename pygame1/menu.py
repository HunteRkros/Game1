import pygame



class ImageButton:
    def __init__(self, x, y, w, h, text, image_path, hower_image_path=None, sound_path=None):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text = text

        self.image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(self.image, (w, h))

        self.hover_image = self.image
        if hower_image_path:
            self.hover_image = pygame.image.load(hower_image_path)
            self.hover_image = pygame.transform.scale(self.hover_image, (w, h))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.sound = None
        if sound_path:
            self.sound = pygame.mixer.Sound(sound_path)
        self.is_hovered = False

    def draw(self, creen):
        current_image = self.image if self.is_hovered else self.image
        screen.blit(current_image, self.rect)

        font = pygame.font.Font(None, 36)
        text_surface = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)


