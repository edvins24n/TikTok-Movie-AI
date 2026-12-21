
import requests
import os

OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def search_image(query, filename):
    url = "https://commons.wikimedia.org/w/api.php"

    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f'filetype:bitmap {query}',
        "gsrnamespace": 6,
        "gsrlimit": 5,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 1080,
        "format": "json"
    }

    headers = {
        "User-Agent": "TikTokMovieAI/1.0"
    }

    response = requests.get(
        url, params=params, headers=headers, timeout=30
    )
    response.raise_for_status()

    pages = response.json().get("query", {}).get("pages", {})

    for page in pages.values():
        info = page.get("imageinfo", [{}])[0]
        metadata = info.get("extmetadata", {})

        license_name = metadata.get(
            "LicenseShortName", {}
        ).get("value", "")

        if not license_name:
            continue

        image_url = info.get("thumburl", info.get("url"))

        image = requests.get(
            image_url, headers=headers, timeout=30
        )
        image.raise_for_status()

        path = os.path.join(OUTPUT_DIR, filename)

        with open(path, "wb") as file:
            file.write(image.content)

        print("Image saved:", path)
        print("License:", license_name)
        print("Source:", info.get("descriptionurl"))
        print("Author:", metadata.get(
            "Artist", {}
        ).get("value", "Unknown"))

        return path

    raise RuntimeError("No suitable licensed image found")

if __name__ == "__main__":
    search_image("cinematic mysterious forest", "scene1.jpg")
    search_image("abandoned old house", "scene2.jpg")
