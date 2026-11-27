import os
import json
import base64


# Global variables
MAX_RECORDS = 0


if __name__ == "__main__":
    _, _, filenames = next(os.walk("border"))

    countries = []
    dict_countries = {}
    for idx, file in enumerate(filenames):
        country, _ = os.path.splitext(file)
        with open(f"border/{file}", "rb") as img_file:
            img_string = base64.b64encode(img_file.read())
            b64_string = img_string.decode("utf-8")
        countries.append([country.upper(), b64_string])
        # countries.append([country, img_string])
        dict_countries[country.upper()] = b64_string
        if MAX_RECORDS and idx > MAX_RECORDS:
            break

    pass

    with open(f"base64_list.txt", "w") as f:
        for line in countries:
            f.write(str(line) + "\n")

    with open(f"base64_json.txt", "w") as f:
        json.dump(dict_countries, f, indent=None)
