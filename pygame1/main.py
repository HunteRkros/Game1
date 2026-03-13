import pygame


pygame.init()



width = 1900
height = 1150
FPS = 25
py = height // 2
sy = 0
ay = 0

# создание окна
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Game')
icon = pygame.image.load('picture/gameicon.png')
pygame.display.set_icon(icon)

clock = pygame.time.Clock()



player = pygame.Rect(width // 3,py,50,50)
player1 = pygame.image.load('picture/player.png')


bgs = pygame.image.load('backgrounds/bg1.png')
bgs1 = pygame.image.load('backgrounds/bg2.png')

niz_tube = pygame.image.load('picture/niz_tube.png')
vverx_tube = pygame.image.load('picture/vverx_tube.png')


state = 'start'
timer = 0

pipes = [0]

running = True
while running:
    pygame.display.update()

    press = pygame.mouse.get_pressed()
    keys = pygame.key.get_pressed()
    click = press[0] or keys[pygame.K_SPACE]

    for pipe in pipes:
        pipe = pygame.Rect(width // 3, py, 50, 50)



    if timer > 0:
        timer -= 1

    if state == 'start':
        if click and timer == 0:
            state = 'play'
        py += (height // 2 - py) * 0.1
        player.y = py
    elif state == 'play':
        if click:
            ay = -5
        else:
            ay = 0
        py += sy
        sy = (sy + ay + 1) * 0.98
        player.y = py



        if len(pipes) == 0:
            pipes.append(pygame.Rect(width-100, 0, 50, 200))
            pipes.append(pygame.Rect(width - 100, 640, 50, 200))

        if player.top < 0 or player.bottom > height:
            state = 'fall'
    elif state == 'fall':
        sy, ay = 0,0
        state = 'start'
        timer = 60
    else:
        pass





    window.blit(bgs, (0, 0))
    window.blit(bgs1, (0, 0))
    window.blit(player1, player)





    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            running = False



    clock.tick(FPS)
