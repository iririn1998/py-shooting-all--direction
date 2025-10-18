import pygame
import os

# このファイルのディレクトリを基準にしたパスを作成
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Image:
	img_background = pygame.image.load(os.path.join(BASE_DIR, "images/Background.png"))
	img_player     = pygame.image.load(os.path.join(BASE_DIR, "images/Player.png"))
	img_target     = pygame.image.load(os.path.join(BASE_DIR, "images/Target.png"))
	img_bullet     = pygame.image.load(os.path.join(BASE_DIR, "images/Bullet.png"))
	img_enemies    = [pygame.image.load(os.path.join(BASE_DIR, "images/Enemy1.png")), pygame.image.load(os.path.join(BASE_DIR, "images/Enemy2.png")), pygame.image.load(os.path.join(BASE_DIR, "images/Enemy3.png")), pygame.image.load(os.path.join(BASE_DIR, "images/Enemy4.png"))]
	img_bar        = [pygame.image.load(os.path.join(BASE_DIR, "images/HPbar.png")), pygame.image.load(os.path.join(BASE_DIR, "images/HPbar-fill.png"))]

class Font:
	filename = os.path.join(BASE_DIR, "fonts/HeadlinerNo.45 DEMO.ttf")
	
	@staticmethod
	def set_text(str, color, font):
		return font.render(str, True, color)
	
	@staticmethod
	def set_font(size):
		return pygame.font.Font(Font.filename, size)
