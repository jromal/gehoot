import os
from PIL import Image, ImageOps

# Global variables
MAX_RECORDS = 0
COLOR = (255, 255, 255)
SIZE = (325, 280)


if __name__ == "__main__":
    _, _, filenames = next(os.walk("input/"))

    for idx, file in enumerate(filenames):
        img = Image.open(f"input/{file}")
        pos_x = int((SIZE[0] - img.size[0]) / 2)
        pos_y = int((SIZE[1] - img.size[1]) / 2)
        new_img = Image.new("RGB", SIZE, COLOR)
        new_img.paste(img, (pos_x, pos_y))
        new_img.save(f"output/{file}")
        if MAX_RECORDS and idx > MAX_RECORDS:
            break
