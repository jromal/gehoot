import os
from PIL import Image, ImageOps

# Global variables
MAX_RECORDS = 0
COLOR = (192, 192, 192)
BORDER = (10, 10, 10, 10)


if __name__ == "__main__":
    _, _, filenames = next(os.walk("output/"))

    for idx, file in enumerate(filenames):
        img = Image.open(f"output/{file}")
        BORDER = (10, 10, 10, 10)
        new_img = ImageOps.expand(img, border=BORDER, fill=COLOR)
        new_img.save(f"border/{file}")
        if MAX_RECORDS and idx > MAX_RECORDS:
            break
