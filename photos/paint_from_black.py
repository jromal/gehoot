import os
from PIL import Image, ImageOps

# Global variables
MAX_RECORDS = 0
COLOR = (12, 87, 105)
BG_COLOR = (255, 255, 255)
OPT = 2

if __name__ == "__main__":
    _, _, filenames = next(os.walk("input/"))

    for idx, file in enumerate(filenames):
        img = Image.open(f"input/{file}")
        pixels = img.load()
        for i in range(img.size[0]):  # for every pixel:
            if OPT == 1:
                for j in range(img.size[1]):
                    if (
                        pixels[i, j][0] < 128
                        and pixels[i, j][1] < 128
                        and pixels[i, j][2] < 128
                    ):
                        pixels[i, j] = COLOR
                    else:
                        pixels[i, j] = BG_COLOR
            elif OPT == 2:
                for j in range(img.size[1]):
                    if (
                        (pixels[i, j][0] < 128 and pixels[i, j][1] < 128)
                        or (pixels[i, j][0] < 128 and pixels[i, j][2] < 128)
                        or (pixels[i, j][1] < 128 and pixels[i, j][2] < 128)
                    ):
                        pixels[i, j] = COLOR
                    else:
                        pixels[i, j] = BG_COLOR
        if OPT == 1:
            img.save(f"output/{file}")
        else:
            img.save(f"output/{OPT}_{file}")
        if MAX_RECORDS and idx > MAX_RECORDS:
            break
