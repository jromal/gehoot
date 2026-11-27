import os
from PIL import Image, ImageOps

# Global variables
MAX_RECORDS = 0
COLOR = (192, 192, 192)
BORDER_WIDTH = 10
RECT_SIZE = (300, 20)


if __name__ == "__main__":
    _, _, filenames = next(os.walk("border/"))

    for idx, file in enumerate(filenames):
        img = Image.open(f"border/{file}").convert("RGB")
        pos_x = int((img.size[0] - RECT_SIZE[0]) / 2)
        pos_y = int(img.size[1] - RECT_SIZE[1] - BORDER_WIDTH)
        rect_pos = (pos_x, pos_y)
        rect = Image.new("RGB", RECT_SIZE, (255, 255, 255))
        img.paste(rect, rect_pos)
        name, extension = file.split(".")
        file = f"{name}.png"
        img.save(f"border/{file}")
        if MAX_RECORDS and idx > MAX_RECORDS:
            break
