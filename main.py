import pygame
from pytmx import load_pygame
from random import randint

SCREEN_WIDTH, SCREEN_HEIGHT = 1280, 720

class Player(pygame.sprite.Sprite):
    def __init__(self, *groups, collide_group):
        super().__init__(*groups)
        self.image = pygame.surface.Surface((50,50))
        self.rect = self.image.get_frect()
        self.image.fill("blue")
        self.rect.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        self.direction = pygame.Vector2()
        self.speed = 300
        self.collidegroup = collide_group
        self.offsett = pygame.Vector2(100, 0)
        

    def collide(self, axis):
        for i in self.collidegroup:
            if i.rect.colliderect(self.rect):
                if axis == "x":
                    if self.direction.x > 0:
                        self.rect.right = i.rect.left
                    if self.direction.x < 0:
                        self.rect.left = i.rect.right
                if axis == "y":
                    if self.direction.y > 0:
                        self.rect.bottom = i.rect.top
                    if self.direction.y < 0:
                        self.rect.top = i.rect.bottom

    def input(self, dt):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.rect.centerx += self.direction.x * self.speed * dt
        self.collide("x")
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
        self.rect.centery += self.direction.y * self.speed * dt
        self.collide("y")
        self.direction = self.direction.normalize() if self.direction else self.direction
                                                       
    def camera():
        pass
        
    
    def update(self, screen, dt):
        screen.blit(self.image, (self.rect.centerx, self.rect.centery))
        self.input(dt)
        

class CollisionObjects(pygame.sprite.Sprite):
    def __init__(self, *groups):
        super().__init__(*groups)
        self.image = pygame.surface.Surface((50, 50))
        self.rect = self.image.get_rect()
        self.rect.center = (randint(0,SCREEN_WIDTH), randint(0,SCREEN_HEIGHT))
        self.image.fill("red")

    def update(self, screen, _):
        screen.blit(self.image, self.rect.center)


class Main():

    running = True

    def __init__(self):
        
        pygame.init()
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        clock = pygame.time.Clock()

        self.all_sprites_group = pygame.sprite.Group()
        self.collied_group = pygame.sprite.Group()

        player = Player((self.all_sprites_group), collide_group=self.collied_group)

        for i in range(6):
            CollisionObjects((self.all_sprites_group, self.collied_group))

        while Main.running:
            dt = clock.tick() / 1000
            print(clock.get_fps())

            for events in pygame.event.get():
                if events.type == pygame.QUIT:
                    Main.running = False
                    break

            screen.fill("black")

            self.all_sprites_group.update(screen, dt)
            pygame.display.update()

        pygame.quit()

if __name__ == "__main__":
    Main()