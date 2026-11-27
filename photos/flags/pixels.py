import os
import json
import extcolors
from PIL import Image
from math import dist

# Global variables
MAX_RECORDS = 0

if __name__ == "__main__":
    _, _, filenames = next(os.walk("32x24"))

    filenames2 = filenames.copy()
    countries = []
    dict_countries = {}
    max_dist = dist((0, 0, 0), (255, 255, 255))
    for idx1, file1 in enumerate(filenames):
        country1, _ = os.path.splitext(file1)
        img1 = Image.open(f"32x24/{file1}")
        img1 = img1.convert("RGB")
        country = [country1]
        dict_country = {}
        for idx2, file2 in enumerate(filenames2):
            country2, _ = os.path.splitext(file2)
            img2 = Image.open(f"32x24/{file2}")
            img2 = img2.convert("RGB")
            similar = 0
            for x in range(32):
                for y in range(24):
                    pixel1 = img1.getpixel((x, y))
                    pixel2 = img2.getpixel((x, y))
                    inv_wgt = 32 * 24 * max_dist
                    sim_dist = max_dist - dist(pixel1, pixel2)
                    similar += 100 * sim_dist / inv_wgt
            similar = round(similar, 3)
            country_diff = [(country2, similar)]
            dict_country[country2] = similar
            country.extend(country_diff)
            if MAX_RECORDS and idx2 > MAX_RECORDS:
                break
        dict_countries[country1] = dict_country
        countries.append(country)
        if MAX_RECORDS and idx1 > MAX_RECORDS:
            break

    with open(f"pixels_list.txt", "w") as f:
        for line in countries:
            f.write(str(line) + "\n")

    with open(f"pixels_json.txt", "w") as f:
        json.dump(dict_countries, f, indent=None)
