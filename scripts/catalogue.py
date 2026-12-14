import os
import json
import subprocess
from datetime import date

IMAGE_FOLDER = "images"
OUTPUT_FILE = "data/images.json"

CATEGORIES = {
    "cricket": "Cricket",
    "fitness": "Fitness & Gym",
    "technology": "Technology",
    "vehicles": "Vehicles",
    "sports": "Other Sports",
    "architecture": "Architecture",
    "animals": "Animals",
    "machinery": "Machinery",
    "vintage": "Vintage Objects",
    "miscellaneous": "Miscellaneous"
}

IMAGE_EXTENSIONS = (
    ".jpg", ".jpeg", ".png",
    ".webp", ".gif"
)


def get_date_added(filepath):

    try:
        result = subprocess.check_output(
            ["git", "log", "-1", "--format=%cs", "--", filepath],
            text=True
        ).strip()

        if result:
            return result

    except Exception:
        pass

    return date.today().isoformat()


def generate_catalogue():

    catalogue = []

    for category, category_name in CATEGORIES.items():

        folder = os.path.join(IMAGE_FOLDER, category)

        if not os.path.isdir(folder):
            continue

        for filename in os.listdir(folder):

            if not filename.lower().endswith(IMAGE_EXTENSIONS):
                continue

            filepath = os.path.join(folder, filename)

            title = os.path.splitext(filename)[0]

            title = title.replace("-", " ").replace("_", " ").title()

            entry = {
                "name": title,
                "category": category,
                "categoryName": category_name,
                "description": "",
                "image": filepath,
                "dateAdded": get_date_added(filepath)
            }

            catalogue.append(entry)

    catalogue.sort(
        key=lambda item: item["dateAdded"],
        reverse=True
    )

    os.makedirs("data", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            catalogue,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Catalogue generated: {len(catalogue)} images")


if __name__ == "__main__":
    generate_catalogue()
