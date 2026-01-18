from PIL import Image
import os

SPRITE_SIZE = 32
INPUT_FILE = "asset/rps_sprites/paper_sheet.png"
OUTPUT_DIR = "asset/rps_sprites"

os.makedirs(OUTPUT_DIR, exist_ok=True)

image = Image.open(INPUT_FILE)
width, height = image.size

sprite_id = 0

for y in range(0, height, SPRITE_SIZE):
    for x in range(0, width, SPRITE_SIZE):

        # Проверяем, чтобы не выйти за границы
        if x + SPRITE_SIZE <= width and y + SPRITE_SIZE <= height:
            sprite = image.crop(
                (x, y, x + SPRITE_SIZE, y + SPRITE_SIZE)
            )

            sprite.save(
                f"{OUTPUT_DIR}/paper_{sprite_id}.png"
            )
            sprite_id += 1

print(f"Готово! Нарезано спрайтов: {sprite_id}")
