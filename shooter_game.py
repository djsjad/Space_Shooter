#Создай собственный Шутер!

from pygame import *
from random import randint
from time import time as timer

win_width = 700
win_height = 500

lost = 0
score = 0
hp = 3

rel_time = 0
num_fire = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y,  player_width, player_height,player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (player_width, player_height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullets.add(Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -15))

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y <=0:
            self.kill()

window = display.set_mode((win_width, win_height))
back = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))

player = Player('rocket.png', 5, win_height - 100, 80, 100, 10)

font.init()
font1 = font.SysFont('Arial', 36)





mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire = mixer.Sound('fire.ogg')

clock = time.Clock()

monsters = sprite.Group()
for i in range(5):
    monsters.add(Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(2, 4)))

bullets = sprite.Group()

asteroids = sprite.Group()
for a in range(2):
    asteroids.add(Enemy('asteroid.png', randint(80, win_height - 80), -40, 80, 50, randint(1, 3)))

finish = False
game = True
while game:
    

    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire = num_fire + 1
                    fire.play()
                    player.fire()
                if num_fire >= 5 and rel_time == False:
                    last_time = timer()
                    rel_time = True

            



    if not finish:
        window.blit(back, (0, 0))
        player.update()
        player.reset()

        monsters.draw(window)
        monsters.update()

        bullets.update()
        bullets.draw(window)

        asteroids.update()
        asteroids.draw(window)

        sprites_list = sprite.groupcollide(monsters, bullets, True, True)

        for s in sprites_list:
            score += 1
            monsters.add(Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(3, 4)))
            
        if score >= 10:
            win = font1.render('YOU WIN!', True, (0, 255, 0))
            finish = True
            window.blit(win, (350, 250))

        if lost >= 10 or hp == 0:
            finish = True
            losse = font1.render('YOU LOSE!', True, (255, 0, 0))
            window.blit(losse, (200, 250)) 
        
        if sprite.spritecollide(player, monsters, True) or sprite.spritecollide(player, asteroids, True):
            hp -= 1

        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font1.render('Перезарядка...', 1, (150, 0, 0))
                window.blit(reload, (260, 460))
            else:
                num_fire = 0
                rel_time = False        

        text_hp = font1.render('Жизни:' + str(hp), 1, (225, 225, 225))
        text_lose = font1.render('Пропущенные:' + str(lost), 1, (225, 225, 225))
        text_score = font1.render('Подбитые:' + str(score), 1, (225, 225, 225))
        window.blit(text_lose, (10, 20))
        window.blit(text_score, (10, 50))
        window.blit(text_hp, (10, 80))


        clock.tick(40)
        display.update()
display.update()