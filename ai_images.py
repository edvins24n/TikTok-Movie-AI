
import requests
import os

OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "TikTokMovieAI/1.0"
}

def search_image(query, filename):
    url = "https://commons.wikimedia.org/w/api.php"

    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrnamespace": 6,
        "gsrlimit": 30,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata",
        "iiurlwidth": 1080,
        "format": "json"
    }

    response = requests.get(
        url, params=params, headers=HEADERS, timeout=30
    )
    response.raise_for_status()

    pages = response.json().get("query", {}).get("pages", {})

    for page in pages.values():
        info = page.get("imageinfo", [{}])[0]
        metadata = info.get("extmetadata", {})

        license_name = metadata.get(
            "LicenseShortName", {}
        ).get("value", "").lower()

        allowed = [
            "cc0",
            "public domain",
            "cc by",
            "cc by-sa"
        ]

        if not any(item in license_name for item in allowed):
            continue

        image_url = info.get("thumburl", info.get("url"))

        if not image_url:
            continue

        image = requests.get(
            image_url, headers=HEADERS, timeout=30
        )
        image.raise_for_status()

        if not image.headers.get("Content-Type", "").startswith("image/"):
            continue

        path = os.path.join(OUTPUT_DIR, filename)

        with open(path, "wb") as file:
            file.write(image.content)

        print("Image:", path)
        print("License:", license_name)
        print("Source:", info.get("descriptionurl"))
        print("Author:", metadata.get("Artist", {}).get("value", "Unknown"))

        return path

    raise RuntimeError(
        f"No suitable licensed image found for: {query}"
    )

if __name__ == "__main__":
    search_image("forest", "scene1.jpg")
    search_image("abandoned house", "scene2.jpg")
