import pygame
import sys
import math
import random
from pygame.locals import *

# --- KONFIGURASI ---
FOTO_CEWEK = "mylove.jpg"  # ganti path foto
MUSIK = "happy_birthday.mp3"   # ganti path musik
LEBAR, TINGGI = 1000, 650
FPS = 60

pygame.init()
layar = pygame.display.set_mode((LEBAR, TINGGI))
pygame.display.set_caption("Happy 19th Birthday ❤️")
clock = pygame.time.Clock()

# --- MUSIK ---
try:
    pygame.mixer.music.load(MUSIK)
    pygame.mixer.music.play(-1)
except:
    print("⚠ Musik tidak ditemukan, lanjut tanpa musik.")

# --- FOTO CEWEK ---
foto = pygame.image.load(FOTO_CEWEK)
foto = pygame.transform.scale(foto, (250, 320))

# --- KUE ---
def gambar_kue(surface, center_x, center_y, waktu):
    # Badan kue
    pygame.draw.rect(surface, (255, 182, 193), (center_x - 100, center_y, 200, 120))
    pygame.draw.rect(surface, (255, 160, 180), (center_x - 100, center_y + 40, 200, 80))
    # Icing
    pygame.draw.ellipse(surface, (255, 240, 245), (center_x - 100, center_y - 20, 200, 40))
    # Lilin
    for i in range(3):
        lx = center_x - 60 + i * 60
        pygame.draw.rect(surface, (255, 255, 255), (lx, center_y - 50, 10, 30))
        warna_api = (255, 200 + int(55 * math.sin(waktu)), 0)
        pygame.draw.ellipse(surface, warna_api, (lx - 5, center_y - 70, 20, 20))
        pygame.draw.ellipse(surface, (255, 255, 150), (lx - 8, center_y - 73, 26, 26), 2)

# --- TEKS ---
def gambar_teks(surface, teks, ukuran, warna, shadow_color, x, y):
    font = pygame.font.SysFont("Segoe Script", ukuran, bold=True)
    # Shadow
    shadow = font.render(teks, True, shadow_color)
    surface.blit(shadow, (x+2, y+2))
    # Teks utama
    text_surface = font.render(teks, True, warna)
    surface.blit(text_surface, (x, y))

# --- HATI ---
class Hati:
    def __init__(self):
        self.x = random.randint(0, LEBAR)
        self.y = random.randint(TINGGI, TINGGI + 300)
        self.size = random.randint(15, 25)
        self.speed = random.uniform(1, 3)
        self.color = (255, random.randint(100, 200), random.randint(100, 200))
    def update(self):
        self.y -= self.speed
        if self.y < -self.size:
            self.__init__()
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x - self.size // 3, self.y), self.size // 2)
        pygame.draw.circle(surface, self.color, (self.x + self.size // 3, self.y), self.size // 2)
        points = [(self.x - self.size, self.y), (self.x + self.size, self.y), (self.x, self.y + self.size)]
        pygame.draw.polygon(surface, self.color, points)

# --- BINTANG ---
class Bintang:
    def __init__(self):
        self.x = random.randint(0, LEBAR)
        self.y = random.randint(0, TINGGI)
        self.size = random.randint(1, 3)
        self.speed = random.uniform(0.5, 1.5)
        self.brightness = random.randint(100, 255)
    def update(self):
        self.y += self.speed
        if self.y > TINGGI:
            self.__init__()
        self.brightness = 150 + int(105 * math.sin(pygame.time.get_ticks()/200))
    def draw(self, surface):
        pygame.draw.circle(surface, (self.brightness, self.brightness, self.brightness), (self.x, self.y), self.size)

# --- CONFETTI ---
class Confetti:
    def __init__(self):
        self.x = random.randint(0, LEBAR)
        self.y = random.randint(-200, -10)
        self.size = random.randint(5, 10)
        self.color = [random.randint(50, 255) for _ in range(3)]
        self.speed = random.uniform(1, 4)
    def update(self):
        self.y += self.speed
        if self.y > TINGGI:
            self.__init__()
    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.x, self.y, self.size, self.size))

# --- OBJEK LATAR ---
hati_list = [Hati() for _ in range(20)]
bintang_list = [Bintang() for _ in range(35)]
confetti_list = [Confetti() for _ in range(30)]

# --- UCAPAN ---
judul = "Happy 19th Birthday, Sayang ❤️"
pesan = "Semoga semua impianmu tercapai & bahagiamu tak pernah pudar."
penutup = "I love you, today and always 💖"

# --- LOOP ---
waktu = 0
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    layar.fill((255, 228, 225))

    # Animasi latar
    for bintang in bintang_list:
        bintang.update(); bintang.draw(layar)
    for hati in hati_list:
        hati.update(); hati.draw(layar)
    for conf in confetti_list:
        conf.update(); conf.draw(layar)

    # Foto
    layar.blit(foto, (LEBAR - 300, 150))

    # Kue
    gambar_kue(layar, 250, 320, waktu)

    # Teks ucapan (diam)
    gambar_teks(layar, judul, 40, (139, 0, 139), (255, 182, 193), 100, 50)
    gambar_teks(layar, pesan, 26, (128, 0, 64), (255, 182, 193), 100, 100)
    gambar_teks(layar, penutup, 26, (178, 34, 34), (255, 182, 193), 100, 140)

    pygame.display.flip()
    waktu += 0.1
    clock.tick(FPS)
