import pygame as pg
import random
import math

# Инициализация Pygame
pg.init()
pg.mixer.init()

# Константы
WIDTH = 800
HEIGHT = 600
FPS = 60

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)


class Player(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Создаем красивый корабль
        self.image = pg.Surface((50, 40), pg.SRCALPHA)
        # Рисуем треугольный корабль
        points = [(25, 0), (45, 35), (25, 30), (5, 35)]
        pg.draw.polygon(self.image, BLUE, points)
        pg.draw.polygon(self.image, WHITE, points, 2)
        # Огонь из двигателя
        self.engine_fire = pg.Surface((10, 15), pg.SRCALPHA)
        pg.draw.polygon(self.engine_fire, RED, [(5, 0), (0, 15), (10, 15)])

        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 50
        self.speed = 5
        self.shoot_delay = 300
        self.last_shot = 0
        self.engine_timer = 0

    def update(self):
        keys = pg.key.get_pressed()
        # Движение
        if keys[pg.K_LEFT] or keys[pg.K_a]:
            self.rect.x -= self.speed
        if keys[pg.K_RIGHT] or keys[pg.K_d]:
            self.rect.x += self.speed
        if keys[pg.K_UP] or keys[pg.K_w]:
            self.rect.y -= self.speed
        if keys[pg.K_DOWN] or keys[pg.K_s]:
            self.rect.y += self.speed

        # Границы
        self.rect.x = max(0, min(self.rect.x, WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, HEIGHT - self.rect.height))

    def shoot(self):
        now = pg.time.get_ticks()
        if now - self.last_shot > self.shoot_delay:
            self.last_shot = now
            return Laser(self.rect.centerx, self.rect.top)
        return None

    def draw_engine(self, screen):
        # Анимация двигателя
        self.engine_timer += 1
        if self.engine_timer % 10 < 5:
            screen.blit(self.engine_fire, (self.rect.centerx - 5, self.rect.bottom - 10))


class Laser(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pg.Surface((5, 15))
        pg.draw.rect(self.image, RED, (0, 0, 5, 15))
        pg.draw.rect(self.image, YELLOW, (0, 0, 5, 15), 2)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -8

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()


class Meteorite(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # Разные размеры метеоритов
        size = random.randint(20, 50)
        self.image = pg.Surface((size, size), pg.SRCALPHA)
        # Рисуем неровный круг
        color = random.choice([BROWN, (100, 50, 20), (120, 60, 30)])
        pg.draw.circle(self.image, color, (size // 2, size // 2), size // 2)
        # Добавляем кратеры
        for _ in range(random.randint(3, 6)):
            crater_x = random.randint(size // 4, 3 * size // 4)
            crater_y = random.randint(size // 4, 3 * size // 4)
            pg.draw.circle(self.image, (50, 30, 10), (crater_x, crater_y), size // 8)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(-HEIGHT, -50)
        self.speed_y = random.randint(2, 6)
        self.speed_x = random.randint(-2, 2)

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        if self.rect.top > HEIGHT or self.rect.right < 0 or self.rect.left > WIDTH:
            self.kill()


class SpaceMouse(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pg.Surface((35, 25), pg.SRCALPHA)
        # Рисуем мышку
        # Тело
        pg.draw.ellipse(self.image, GRAY, (0, 0, 30, 20))
        # Уши
        pg.draw.circle(self.image, GRAY, (5, -5), 8)
        pg.draw.circle(self.image, GRAY, (25, -5), 8)
        pg.draw.circle(self.image, (100, 100, 100), (5, -5), 5)
        pg.draw.circle(self.image, (100, 100, 100), (25, -5), 5)
        # Глаза
        pg.draw.circle(self.image, BLACK, (8, 8), 3)
        pg.draw.circle(self.image, BLACK, (22, 8), 3)
        pg.draw.circle(self.image, WHITE, (7, 7), 1)
        pg.draw.circle(self.image, WHITE, (21, 7), 1)
        # Нос
        pg.draw.circle(self.image, RED, (15, 12), 2)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(50, 300)
        self.speed_x = random.choice([-2, 2])

    def update(self):
        self.rect.x += self.speed_x
        if self.rect.left < 0 or self.rect.right > WIDTH:
            self.speed_x *= -1


class Explosion(pg.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.images = []
        for size in range(10, 30, 5):
            img = pg.Surface((size * 2, size * 2), pg.SRCALPHA)
            pg.draw.circle(img, YELLOW, (size, size), size)
            pg.draw.circle(img, RED, (size, size), size - 3)
            self.images.append(img)
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.animation_speed = 3
        self.counter = 0

    def update(self):
        self.counter += 1
        if self.counter >= self.animation_speed:
            self.counter = 0
            self.index += 1
            if self.index >= len(self.images):
                self.kill()
            else:
                self.image = self.images[self.index]


class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.speed = random.randint(1, 3)

    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = 0
            self.x = random.randint(0, WIDTH)

    def draw(self, screen):
        pg.draw.circle(screen, WHITE, (self.x, self.y), 1)


class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pg.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.font = pg.font.Font(None, 36)

    def draw(self, screen):
        mouse_pos = pg.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            pg.draw.rect(screen, self.hover_color, self.rect)
            pg.draw.rect(screen, WHITE, self.rect, 3)
        else:
            pg.draw.rect(screen, self.color, self.rect)
            pg.draw.rect(screen, WHITE, self.rect, 2)

        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        pg.display.set_caption("Космические коты")
        self.clock = pg.time.Clock()
        self.running = True
        self.mode = "menu"  # menu, start_scene, meteorites, alien_scene, moon, final_scene
        self.dialogue_index = 0
        self.dialogue_active = True
        self.score = 0
        self.lives = 3

        # Создаем группы спрайтов
        self.all_sprites = pg.sprite.Group()
        self.meteorites = pg.sprite.Group()
        self.mice = pg.sprite.Group()
        self.lasers = pg.sprite.Group()
        self.explosions = pg.sprite.Group()

        # Создаем игрока
        self.player = Player()
        self.all_sprites.add(self.player)

        # Создаем звезды
        self.stars = [Star() for _ in range(100)]

        # Тексты диалогов
        self.start_text = [
            "МЯУ-МЯУ! ВНИМАНИЕ, ЭКИПАЖ!",
            "",
            "Мы засекли сигнал с планеты Мур.",
            "Наши друзья, инопланетные коты,",
            "нуждаются в помощи.",
            "Космические мыши хотят съесть их луну,",
            "потому что она похожа на сыр!",
            "",
            "Как долго наш народ страдал от мышей,",
            "теперь и муряне в беде...",
            "Мы должны помочь им!",
            "",
            "Капитан Василий, готовьте звездолёт!",
            "Штурман, проверьте системы!",
            "Поехали!"
        ]

        self.alien_text = [
            "МЯУ! СПАСИТЕ! МЫ ЕЛЕ ДЕРЖИМСЯ!",
            "",
            "Эти ужасные мыши уже начали",
            "грызть нашу луну!",
            "Скоро куски луны начнут падать",
            "на нашу планету!",
            "",
            "Пожалуйста, помогите нам!",
            "Мы не можем справиться сами!",
            "МЯЯЯЯУ!"
        ]

        self.final_text = [
            "УРА! ВЫ СПАСЛИ НАШУ ПЛАНЕТУ!",
            "",
            "Огромное вам спасибо,",
            "друзья с планеты Мяу!",
            "Как вас называть? Мяуанцы? Мяуриане?",
            "",
            "В любом случае, теперь",
            "наша планета спасена!",
            "Мы хотим отблагодарить вас!",
            "",
            "Капитан Василий и его штурман",
            "получают орден SKYSMART!",
            "",
            "А также несколько бутылок",
            "нашей лучшей валерьянки!",
            "",
            "МЯУ-МЯУ! ДО НОВЫХ ВСТРЕЧ!"
        ]

        # Кнопки меню
        self.start_button = Button(WIDTH // 2 - 100, HEIGHT // 2 - 50, 200, 50,
                                   "Начать игру", BLUE, (0, 100, 200))
        self.quit_button = Button(WIDTH // 2 - 100, HEIGHT // 2 + 20, 200, 50,
                                  "Выход", RED, (200, 0, 0))

    def draw_text(self, text, x, y, color=WHITE, size=36, center=True):
        font = pg.font.Font(None, size)
        text_surf = font.render(text, True, color)
        text_rect = text_surf.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        self.screen.blit(text_surf, text_rect)

    def draw_dialogue(self, text_lines):
        # Полупрозрачный фон
        dialogue_box = pg.Surface((700, 180), pg.SRCALPHA)
        dialogue_box.fill((0, 0, 0, 200))
        self.screen.blit(dialogue_box, (50, HEIGHT - 200))

        # Рамка
        pg.draw.rect(self.screen, WHITE, (50, HEIGHT - 200, 700, 180), 3)

        # Текст
        if self.dialogue_index < len(text_lines):
            current_text = text_lines[self.dialogue_index]
            self.draw_text(current_text, WIDTH // 2, HEIGHT - 120, WHITE, 32)

            # Подсказка для продолжения
            if self.dialogue_index < len(text_lines) - 1:
                self.draw_text("Нажмите SPACE для продолжения...",
                               WIDTH - 200, HEIGHT - 30, GRAY, 20)

    def spawn_meteorite(self):
        meteor = Meteorite()
        self.meteorites.add(meteor)
        self.all_sprites.add(meteor)

    def spawn_mouse(self):
        mouse = SpaceMouse()
        self.mice.add(mouse)
        self.all_sprites.add(mouse)

    def handle_events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
            elif event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    self.running = False
                elif event.key == pg.K_SPACE:
                    if self.mode == "menu":
                        pass
                    elif self.mode in ["start_scene", "alien_scene", "final_scene"]:
                        if self.dialogue_active:
                            if self.mode == "start_scene":
                                if self.dialogue_index < len(self.start_text) - 1:
                                    self.dialogue_index += 1
                                else:
                                    self.dialogue_active = False
                                    self.mode = "meteorites"
                                    self.dialogue_index = 0
                            elif self.mode == "alien_scene":
                                if self.dialogue_index < len(self.alien_text) - 1:
                                    self.dialogue_index += 1
                                else:
                                    self.dialogue_active = False
                                    self.mode = "moon"
                                    self.dialogue_index = 0
                                    # Создаем мышей
                                    for _ in range(8):
                                        self.spawn_mouse()
                            elif self.mode == "final_scene":
                                if self.dialogue_index < len(self.final_text) - 1:
                                    self.dialogue_index += 1
                                else:
                                    self.running = False
                    elif self.mode in ["meteorites", "moon"]:
                        laser = self.player.shoot()
                        if laser:
                            self.lasers.add(laser)
                            self.all_sprites.add(laser)

            elif event.type == pg.MOUSEBUTTONDOWN and self.mode == "menu":
                if self.start_button.is_clicked(event.pos):
                    self.mode = "start_scene"
                    self.dialogue_active = True
                    self.dialogue_index = 0
                elif self.quit_button.is_clicked(event.pos):
                    self.running = False

    def update(self):
        if self.mode == "meteorites":
            # Спавн метеоритов
            if random.randint(1, 40) == 1:
                self.spawn_meteorite()

            # Обновление всех спрайтов
            self.all_sprites.update()

            # Проверка столкновений лазеров с метеоритами
            hits = pg.sprite.groupcollide(self.lasers, self.meteorites, True, True)
            for hit in hits:
                self.score += 10
                explosion = Explosion(hit.rect.centerx, hit.rect.centery)
                self.explosions.add(explosion)
                self.all_sprites.add(explosion)

            # Проверка столкновений игрока с метеоритами
            hits = pg.sprite.spritecollide(self.player, self.meteorites, True)
            if hits:
                self.lives -= 1
                explosion = Explosion(self.player.rect.centerx, self.player.rect.centery)
                self.explosions.add(explosion)
                self.all_sprites.add(explosion)
                if self.lives <= 0:
                    self.mode = "final_scene"
                    self.dialogue_active = True
                    self.dialogue_index = 0

            # Проверка победы
            if self.score >= 200:
                self.mode = "alien_scene"
                self.dialogue_active = True
                self.dialogue_index = 0

        elif self.mode == "moon":
            # Спавн мышей
            if random.randint(1, 100) == 1 and len(self.mice) < 12:
                self.spawn_mouse()

            # Обновление
            self.all_sprites.update()

            # Проверка столкновений лазеров с мышами
            hits = pg.sprite.groupcollide(self.lasers, self.mice, True, True)
            for hit in hits:
                self.score += 20
                explosion = Explosion(hit.rect.centerx, hit.rect.centery)
                self.explosions.add(explosion)
                self.all_sprites.add(explosion)

            # Проверка столкновений игрока с мышами
            hits = pg.sprite.spritecollide(self.player, self.mice, False)
            if hits:
                self.lives -= 1
                if self.lives <= 0:
                    self.mode = "final_scene"
                    self.dialogue_active = True
                    self.dialogue_index = 0

            # Проверка победы
            if len(self.mice) == 0:
                self.mode = "final_scene"
                self.dialogue_active = True
                self.dialogue_index = 0

        elif self.mode == "start_scene" and not self.dialogue_active:
            self.mode = "meteorites"

        # Обновление звезд
        for star in self.stars:
            star.update()

    def draw(self):
        # Фон
        self.screen.fill(BLACK)

        # Звезды
        for star in self.stars:
            star.draw(self.screen)

        if self.mode == "menu":
            # Заголовок
            self.draw_text("КОСМИЧЕСКИЕ КОТЫ", WIDTH // 2, HEIGHT // 2 - 150, YELLOW, 64)
            self.draw_text("Космическое приключение", WIDTH // 2, HEIGHT // 2 - 90, WHITE, 28)

            # Кнопки
            self.start_button.draw(self.screen)
            self.quit_button.draw(self.screen)

            # Управление
            self.draw_text("Управление:", 50, HEIGHT - 120, GRAY, 24, False)
            self.draw_text("Стрелки/WASD - движение", 50, HEIGHT - 90, GRAY, 20, False)
            self.draw_text("SPACE - стрельба / продолжить", 50, HEIGHT - 65, GRAY, 20, False)
            self.draw_text("ESC - выход", 50, HEIGHT - 40, GRAY, 20, False)

        elif self.mode == "start_scene" and self.dialogue_active:
            self.draw_dialogue(self.start_text)
            self.draw_text("Планета Мяу", WIDTH // 2, 50, YELLOW, 48)

        elif self.mode == "meteorites":
            # Отрисовка игры
            self.all_sprites.draw(self.screen)
            self.player.draw_engine(self.screen)

            # UI
            self.draw_text(f"Счет: {self.score}", 10, 10, WHITE, 24, False)
            self.draw_text(f"Жизни: {self.lives}", 10, 40, RED, 24, False)
            self.draw_text("Метеоритное поле", WIDTH // 2, 20, YELLOW, 32)
            self.draw_text("Уничтожьте 20 метеоритов!", WIDTH // 2, 55, WHITE, 20)

        elif self.mode == "alien_scene" and self.dialogue_active:
            self.draw_dialogue(self.alien_text)
            self.draw_text("Планета Мур", WIDTH // 2, 50, YELLOW, 48)

        elif self.mode == "moon":
            self.all_sprites.draw(self.screen)
            self.player.draw_engine(self.screen)

            # Рисуем луну
            moon_x = WIDTH - 100
            moon_y = 100
            pg.draw.circle(self.screen, YELLOW, (moon_x, moon_y), 40)
            pg.draw.circle(self.screen, (200, 200, 100), (moon_x, moon_y), 40, 2)
            # Кратеры на луне
            pg.draw.circle(self.screen, (150, 150, 50), (moon_x - 15, moon_y - 10), 8)
            pg.draw.circle(self.screen, (150, 150, 50), (moon_x + 10, moon_y + 5), 10)

            # UI
            self.draw_text(f"Счет: {self.score}", 10, 10, WHITE, 24, False)
            self.draw_text(f"Жизни: {self.lives}", 10, 40, RED, 24, False)
            self.draw_text(f"Мышей осталось: {len(self.mice)}", 10, 70, WHITE, 24, False)
            self.draw_text("Защитите луну!", WIDTH // 2, 20, YELLOW, 32)

        elif self.mode == "final_scene" and self.dialogue_active:
            self.draw_dialogue(self.final_text)

        pg.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        pg.quit()


# Запуск игры
if __name__ == "__main__":
    game = Game()
    game.run()
