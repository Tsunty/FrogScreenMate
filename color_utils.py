from PyQt5.QtGui import QImage, QColor, QPixmap


def get_pixmap(self, path: str) -> QPixmap:
    key = (path, self.hue_shift)

    if key not in self.pixmap_cache:
        original = QPixmap(path)
        self.pixmap_cache[key] = recolor_hsv(original, self.hue_shift, self.sat_mul)

    return self.pixmap_cache[key]

def recolor_hsv(pixmap, hue_shift=0, sat_mul=1.0, val_mul=1.0):
    img = pixmap.toImage().convertToFormat(QImage.Format_ARGB32)

    for y in range(img.height()):
        for x in range(img.width()):
            c = QColor(img.pixel(x, y))
            a = c.alpha()

            if a == 0:
                continue

            h, s, v, _ = c.getHsv()

            # Если пиксель почти серый, то пропускаем (чтобы не было грязи)
            if s < 10:
                continue

            # Hue: 0..359
            h = (h + hue_shift) % 360

            # Saturation: умножаем
            s = int(s * sat_mul)
            s = max(0, min(255, s))

            # Value: умножаем
            v = int(v * val_mul)
            v = max(0, min(255, v))

            c.setHsv(h, s, v, a)
            img.setPixelColor(x, y, c)

    return QPixmap.fromImage(img)
