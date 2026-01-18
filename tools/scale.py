from PIL import Image

for i in range(3):
    INPUT_FILE = f'asset/rps_sprites/paper_{i}.png'
    OUTPUT_FILE = INPUT_FILE

    SCALE = 2  # во сколько раз увеличить

    img = Image.open(INPUT_FILE)

    # Масштабируем БЕЗ сглаживания
    scaled = img.resize(
        (img.width * SCALE, img.height * SCALE),
        Image.NEAREST
    )

    scaled.save(OUTPUT_FILE)

    print("Готово! Картинка увеличена без мыла.")
