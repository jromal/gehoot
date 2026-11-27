import os
import json
import cv2

# Global variables
MAX_RECORDS = 10


if __name__ == "__main__":
    _, _, filenames = next(os.walk("images"))

    filenames2 = filenames.copy()
    countries = []
    dict_countries = {}
    for idx1, file1 in enumerate(filenames):
        country1, _ = os.path.splitext(file1)
        img1 = cv2.imread(f"images/{file1}", 1)
        # img_grey1 = cv2.imread(f'images/{file1}', 01)
        country = [country1]
        dict_country = {}
        for idx2, file2 in enumerate(filenames2):
            country2, _ = os.path.splitext(file2)
            img2 = cv2.imread(f"images/{file2}", 1)
            # img_grey2 = cv2.imread(f'images/{file2}', 0)
            res = cv2.matchTemplate(img1, img2, cv2.TM_CCOEFF_NORMED)
            # res_grey = cv2.matchTemplate(img_grey1, img_grey2, cv2.TM_CCOEFF_NORMED)
            similarity = res[0][0]
            # similarity = ( res[0][0] + res_grey[0][0] ) * 0.5
            similar = abs(round(100 * similarity, 3))
            country_diff = [(country2, similar)]
            dict_country[country2] = similar
            country.extend(country_diff)
            if MAX_RECORDS and idx2 > MAX_RECORDS:
                break
        dict_countries[country1] = dict_country
        countries.append(country)
        if MAX_RECORDS and idx1 > MAX_RECORDS:
            break

    with open(f"similarity_list.txt", "w") as f:
        for line in countries:
            f.write(str(line) + "\n")

    with open(f"similarity_json.txt", "w") as f:
        json.dump(dict_countries, f, indent=None)
