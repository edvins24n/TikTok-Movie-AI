
import requests
import os
import re
import html

OUTPUT_DIR = "images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "TikTokMovieAI/1.0 (video project)"
}

def clean(value):
    return re.sub(r"<[^>]+>", "", html.unescape(value or ""))

def search_image(query, filename):
    api = "https://commons.wikimedia.org/w/api.php"

    # Search for image files
    params = {
        "action": "query",
        "list": "search",
        "srsearch": f"{query} filetype:bitmap",
        "srnamespace": 6,
        "srlimit": 30,
        "format": "json"
    }

    response = requests.get(
        api, params=params, headers=HEADERS, timeout=30
    )
    response.raise_for_status()

    results = response.json().get("query", {}).get("search", [])

    for result in results:
        title = result["title"]

        details = requests.get(
            api,
            params={
                "action": "query",
                "titles": title,
                "prop": "imageinfo",
                "iiprop": "url|extmetadata",
                "iiurlwidth": 1080,
                "format": "json"
            },
            headers=HEADERS,
            timeout=30
        )
        details.raise_for_status()

        pages = details.json().get("query", {}).get("pages", {})

        for page in pages.values():
            infos = page.get("imageinfo", [])
            if not infos:
                continue

            info = infos[0]
            metadata = info.get("extmetadata", {})

            license_name = clean(
                metadata.get("LicenseShortName", {}).get("value", "")
            ).lower()

            allowed = [
                "cc0",
                "public domain",
                "cc by",
                "cc by-sa"
            ]

            if not any(item in license_name for item in allowed):
                continue

            image_url = info.get("thumburl") or info.get("url")
            if not image_url:
                continue

            image = requests.get(
                image_url, headers=HEADERS, timeout=30
            )
            image.raise_for_status()

            if not image.headers.get(
                "Content-Type", ""
            ).startswith("image/"):
                continue

            path = os.path.join(OUTPUT_DIR, filename)

            with open(path, "wb") as file:
                file.write(image.content)

            print("IMAGE:", path)
            print("LICENSE:", license_name)
            print("AUTHOR:", clean(
                metadata.get("Artist", {}).get("value", "Unknown")
            ))
            print("SOURCE:", info.get("descriptionurl"))

            return path

    raise RuntimeError(
        f"No licensed image found for '{query}'. "
        f"Search returned {len(results)} candidates."
    )

if __name__ == "__main__":
    search_image("forest", "scene1.jpg")
    search_image("abandoned house", "scene2.jpg")
