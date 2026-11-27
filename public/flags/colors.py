import os
import json
import extcolors
from PIL import Image
from math import dist

# Global variables
MAX_RECORDS = 0
TOLERANCE = 32


def color_nearer(col, col_list):
    min = dist((0, 0, 0), (255, 255, 255))
    min_idx = None
    for idx, col2 in enumerate(col_list):
        new_dist = dist(col, col2)
        if new_dist < min:
            min = new_dist
            min_idx = idx
    return min_idx


if __name__ == "__main__":
    _, _, filenames = next(os.walk("images"))

    flag_colors = []
    for idx, file in enumerate(filenames):
        img = Image.open(f"images/{file}")
        country, _ = os.path.splitext(file)
        colors, pixel_count = extcolors.extract_from_image(img, tolerance=TOLERANCE)
        colors_pct = [(x[0], x[1] / pixel_count) for x in colors]
        flag_colors.append([country, colors_pct])
        if MAX_RECORDS and idx > MAX_RECORDS:
            break

    flag_colors2 = flag_colors.copy()
    countries = []
    dict_countries = {}
    max_dist = dist((0, 0, 0), (255, 255, 255))
    for flag1 in flag_colors:
        country = [flag1[0]]
        dict_country = {}
        for flag2 in flag_colors2:
            similar = 0
            for color in flag1[1]:
                idx = color_nearer(color[0], [x[0] for x in flag2[1]])
                wgt1 = color[1]
                wgt2 = flag2[1][idx][1]
                wgt = min(color[1], flag2[1][idx][1])
                sim_dist = max_dist - dist(color[0], flag2[1][idx][0])
                similar += 100 * sim_dist * wgt / max_dist
            similar = round(similar, 3)
            country_diff = [(flag2[0], similar)]
            dict_country[flag2[0]] = similar
            country.extend(country_diff)
        dict_countries[flag1[0]] = dict_country
        countries.append(country)

    with open(f"colors_list.txt", "w") as f:
        for line in countries:
            f.write(str(line) + "\n")

    with open(f"colors_json.txt", "w") as f:
        json.dump(dict_countries, f, indent=None)
